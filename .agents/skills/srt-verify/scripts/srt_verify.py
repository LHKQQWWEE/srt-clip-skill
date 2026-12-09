#!/usr/bin/env python3
"""Deterministic parser and fail-closed validator for the SRT Verify skill."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


NUMBERED_TXT = re.compile(r"^\s*(\d+)\s+([0-9]+(?:\.[0-9]+)?)\s+(.+?)\s*$")
SRT_BLOCK = re.compile(
    r"^\s*(\d+)\s*\r?\n"
    r"\s*(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3})\s*-->\s*"
    r"(\d{1,2}:\d{2}:\d{2}[,.]\d{1,3})[^\r\n]*\r?\n"
    r"(.*?)\s*$",
    re.DOTALL,
)


@dataclass(frozen=True)
class Cue:
    id: str
    text: str
    duration: float | None
    order: int


def _time_seconds(value: str) -> float:
    hours, minutes, second_ms = value.replace(",", ".").split(":")
    seconds = float(second_ms)
    return int(hours) * 3600 + int(minutes) * 60 + seconds


def parse_transcript(text: str) -> list[Cue]:
    """Parse standard SRT or numbered TXT lines: ``ID DURATION TEXT``."""
    if "-->" in text:
        records: list[Cue] = []
        blocks = re.split(r"\r?\n\s*\r?\n", text.strip())
        for block in blocks:
            if not block.strip():
                continue
            match = SRT_BLOCK.match(block)
            if not match:
                raise ValueError(f"Malformed SRT block near: {block[:100]!r}")
            cue_id, start, end, cue_text = match.groups()
            records.append(
                Cue(cue_id, cue_text.strip(), _time_seconds(end) - _time_seconds(start), len(records))
            )
    else:
        records = []
        for line_number, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            match = NUMBERED_TXT.match(line)
            if match:
                cue_id, duration, cue_text = match.groups()
                records.append(Cue(cue_id, cue_text, float(duration), len(records)))
            elif line.strip() == "【字幕列表】" and not records:
                continue
            else:
                raise ValueError(f"Malformed numbered TXT line {line_number}: {line[:100]!r}")

    if not records:
        raise ValueError("No numbered TXT or SRT subtitle cues were found")
    ids = [cue.id for cue in records]
    if len(ids) != len(set(ids)):
        raise ValueError("Duplicate subtitle IDs in source file")
    return records


def normalize_text(value: str) -> str:
    """NFKC normalize, case-fold, and remove whitespace and punctuation only."""
    normalized = unicodedata.normalize("NFKC", value).casefold()
    return "".join(
        char
        for char in normalized
        if not char.isspace() and not unicodedata.category(char).startswith(("P", "Z"))
    )


def _levenshtein(left: str, right: str) -> int:
    if len(left) < len(right):
        left, right = right, left
    previous = list(range(len(right) + 1))
    for row, left_char in enumerate(left, 1):
        current = [row]
        for column, right_char in enumerate(right, 1):
            current.append(
                min(
                    current[-1] + 1,
                    previous[column] + 1,
                    previous[column - 1] + (left_char != right_char),
                )
            )
        previous = current
    return previous[-1]


def similarity(left: str, right: str) -> float:
    """Return normalized character edit similarity; this is not accuracy."""
    a, b = normalize_text(left), normalize_text(right)
    if not a and not b:
        return 100.0
    if not a or not b:
        return 0.0
    return round((1.0 - _levenshtein(a, b) / max(len(a), len(b))) * 100.0, 2)


def _ids(values: Any) -> list[str]:
    if not isinstance(values, list):
        return []
    return [str(value) for value in values]


def _match_status(segment: dict[str, Any], chosen_ids: list[str]) -> str:
    status = str(segment.get("match_status", "")).strip()
    if status:
        return status

    legacy_flags = ("unique", "semantic_confirmed", "source_range_confirmed")
    if not any(flag in segment for flag in legacy_flags):
        return ""
    if any(segment.get(flag) is False for flag in legacy_flags):
        return "likely" if chosen_ids else "unresolved"
    return "confirmed"


def validate_match(cues: list[Cue], target_text: str, mapping: dict[str, Any]) -> dict[str, Any]:
    """Check mapping structure and report confirmed, likely, and unresolved segments."""
    cue_by_id = {cue.id: cue for cue in cues}
    order_by_id = {cue.id: cue.order for cue in cues}
    segments = mapping.get("segments", [])
    if not isinstance(segments, list):
        segments = []

    blockers: list[str] = []
    blocking_segments: list[dict[str, Any]] = []
    selected_in_order: list[str] = []
    seen_ids: set[str] = set()
    diagnostics: list[dict[str, Any]] = []
    review_segments: list[dict[str, Any]] = []
    unresolved_segments: list[dict[str, Any]] = []
    warnings: list[str] = []
    mapped_target = "".join(
        str(segment.get("target_text", "")) for segment in segments if isinstance(segment, dict)
    )

    if not segments:
        blockers.append("No target segments were supplied")
    if any(not isinstance(segment, dict) for segment in segments):
        blockers.append("Every target segment must be a JSON object")
    target_copy_segmentation_complete = normalize_text(mapped_target) == normalize_text(target_text)
    if not target_copy_segmentation_complete:
        blockers.append("Target coverage is incomplete or target order differs from the supplied copy")

    title_topics_valid = True
    title_topic_warnings: list[str] = []
    title_topics = mapping.get("title_topics")
    if not isinstance(title_topics, dict):
        title_topics_valid = False
        title_topic_warnings.append("A title_topics object with one title and five topics is required")
    else:
        raw_title = title_topics.get("title")
        title = raw_title.strip() if isinstance(raw_title, str) else ""
        topics = title_topics.get("topics")
        if not title or "\n" in title or "\r" in title:
            title_topics_valid = False
            title_topic_warnings.append("The title must be one nonempty line")
        if not isinstance(topics, list) or len(topics) != 5:
            title_topics_valid = False
            title_topic_warnings.append("Exactly five topics are required")
        elif any(
            not isinstance(topic, str)
            or not topic.strip().startswith("#")
            or len(topic.strip()) == 1
            or any(char.isspace() for char in topic.strip())
            for topic in topics
        ):
            title_topics_valid = False
            title_topic_warnings.append("Each topic must be one nonempty hashtag without spaces")
    warnings.extend(f"Title/topics: {message}" for message in title_topic_warnings)

    for number, segment in enumerate(segments, 1):
        if not isinstance(segment, dict):
            continue
        label = str(segment.get("id", number))
        target = str(segment.get("target_text", ""))
        chosen_ids = _ids(segment.get("source_ids"))
        status = _match_status(segment, chosen_ids)
        match_basis = str(segment.get("match_basis", "")).strip()
        evidence = str(segment.get("match_evidence", "")).strip()
        review_note = str(segment.get("review_note", "")).strip()
        difference_note = str(segment.get("difference_note", "")).strip()
        segment_blockers: list[str] = []

        if not target:
            segment_blockers.append("Target segment is empty")
        if status not in {"confirmed", "likely", "unresolved"}:
            segment_blockers.append("match_status must be confirmed, likely, or unresolved")

        raw_candidates = segment.get("candidate_ranges", [])
        candidates: list[list[str]] = []
        candidate_texts: list[dict[str, Any]] = []
        if not isinstance(raw_candidates, list):
            segment_blockers.append("candidate_ranges must be a list")
        else:
            for candidate_number, raw_candidate in enumerate(raw_candidates, 1):
                if not isinstance(raw_candidate, list):
                    segment_blockers.append(f"Candidate range {candidate_number} is not a list of source IDs")
                    continue
                candidate = _ids(raw_candidate)
                candidates.append(candidate)
                candidate_problems = _range_problems(candidate, cue_by_id, order_by_id)
                segment_blockers.extend(
                    f"Candidate range {candidate_number}: {problem}" for problem in candidate_problems
                )
                resolved = [cue_by_id[cue_id].text for cue_id in candidate if cue_id in cue_by_id]
                candidate_texts.append({"source_ids": candidate, "text": "".join(resolved)})

        source_text = ""
        unknown_ids = [cue_id for cue_id in chosen_ids if cue_id not in cue_by_id]
        if status == "unresolved":
            if chosen_ids:
                segment_blockers.append("An unresolved segment cannot also select source_ids")
        else:
            if not chosen_ids:
                segment_blockers.append("A confirmed or likely segment must select a source range")
            if unknown_ids:
                segment_blockers.append("Source IDs are missing from the source file: " + ",".join(unknown_ids))
            else:
                segment_blockers.extend(_range_problems(chosen_ids, cue_by_id, order_by_id))
                source_text = "".join(cue_by_id[cue_id].text for cue_id in chosen_ids)
            if not candidates:
                segment_blockers.append("A selected source range must be recorded as a candidate")
            elif chosen_ids not in candidates:
                segment_blockers.append("Selected source range is not among the recorded candidates")

        if match_basis not in {"text_and_context", "context", "audio_confirmed", "user_confirmed", "unresolved"}:
            segment_blockers.append("Match basis must identify text/context, context, audio, user confirmation, or unresolved search")
        if not evidence:
            segment_blockers.append("Record the context that supports the match or explains why it remains unresolved")

        raw_context_ids = segment.get("context_ids", [])
        if not isinstance(raw_context_ids, list):
            segment_blockers.append("Context IDs must be recorded as a list")
            context_ids = []
        else:
            context_ids = _ids(raw_context_ids)
        unknown_context_ids = [cue_id for cue_id in context_ids if cue_id not in cue_by_id]
        if unknown_context_ids:
            segment_blockers.append("Context IDs are missing from the source file: " + ",".join(unknown_context_ids))
        if set(context_ids).intersection(chosen_ids):
            segment_blockers.append("Context IDs must point to surrounding cues outside the selected range")
        if (
            status != "unresolved"
            and match_basis in {"text_and_context", "context"}
            and not context_ids
            and len(chosen_ids) < len(cues)
        ):
            segment_blockers.append("A text/context match must cite at least one surrounding source cue")
        if status != "unresolved" and context_ids and not unknown_context_ids and not unknown_ids and chosen_ids and not _range_problems(
            chosen_ids, cue_by_id, order_by_id
        ):
            selected_positions = [order_by_id[cue_id] for cue_id in chosen_ids]
            context_positions = sorted({order_by_id[cue_id] for cue_id in context_ids})
            before = [position for position in context_positions if position < selected_positions[0]]
            after = [position for position in context_positions if position > selected_positions[-1]]
            if before and before != list(range(before[0], selected_positions[0])):
                segment_blockers.append("Context cues before the selected range must be a continuous neighboring run")
            if after and after != list(range(selected_positions[-1] + 1, after[-1] + 1)):
                segment_blockers.append("Context cues after the selected range must be a continuous neighboring run")
        if match_basis == "user_confirmed":
            if not str(segment.get("user_confirmation", "")).strip():
                segment_blockers.append("The user’s specific source confirmation must be recorded")
            if _ids(segment.get("user_confirmation_source_ids")) != chosen_ids:
                segment_blockers.append("User-confirmed source IDs must exactly match the selected range")

        legacy_uncertainty = any(
            segment.get(flag) is False
            for flag in ("unique", "semantic_confirmed", "source_range_confirmed")
        )
        if status == "confirmed" and legacy_uncertainty:
            status = "likely"
            review_note = review_note or "旧映射存在未确认项，当前编号作为最可能候选，建议听原音复核。"
        if status == "likely":
            review_note = review_note or "当前编号为最可能候选，建议听原音确认。"
            review_segments.append(
                {
                    "id": label,
                    "target_text": target,
                    "source_ids": chosen_ids,
                    "review_note": review_note,
                    "source_candidates": candidate_texts,
                }
            )
        elif status == "unresolved":
            unresolved_segments.append(
                {
                    "id": label,
                    "target_text": target,
                    "match_evidence": evidence,
                    "review_note": review_note,
                    "source_candidates": candidate_texts,
                }
            )

        repeated = [cue_id for cue_id in chosen_ids if cue_id in seen_ids]
        if repeated:
            segment_blockers.append("Source cue IDs are reused across target segments: " + ",".join(repeated))
        seen_ids.update(chosen_ids)
        if status != "unresolved":
            selected_in_order.extend(chosen_ids)

        candidate_scores = [similarity(target, item["text"]) for item in candidate_texts]
        score = similarity(target, source_text) if source_text else max(candidate_scores, default=0.0)
        if source_text and normalize_text(target) != normalize_text(source_text) and not difference_note:
            warnings.append(f"Segment {label}: record the ASR or wording difference for {','.join(chosen_ids)}")

        diagnostics.append(
            {
                "id": label,
                "match_status": status,
                "similarity": score,
                "similarity_use": "candidate search only; never an automatic pass or blocker",
                "match_basis": match_basis,
                "match_evidence": evidence,
                "context_ids": context_ids,
                "difference_note": difference_note,
                "review_note": review_note,
            }
        )
        if segment_blockers:
            blockers.extend(f"Segment {label}: {reason}" for reason in segment_blockers)
            blocking_segments.append(
                {
                    "target_text": target,
                    "reasons": segment_blockers,
                    "similarity": score,
                    "match_evidence": evidence,
                    "source_candidates": candidate_texts,
                }
            )

    result: dict[str, Any] = {
        "ok": not blockers,
        "target_copy_segmentation_complete": target_copy_segmentation_complete,
        "match_complete": not unresolved_segments,
        "title_topics_valid": title_topics_valid,
        "similarity_is_accuracy": False,
        "segment_diagnostics": diagnostics,
        "blockers": blockers,
        "warnings": warnings,
        "review_segments": review_segments,
        "unresolved_segments": unresolved_segments,
    }
    if blockers:
        result["blocking_segments"] = blocking_segments
        return result

    selected_cues = [cue_by_id[cue_id] for cue_id in selected_in_order]
    durations = [cue.duration for cue in selected_cues]
    matched_segment_count = sum(
        1 for item in diagnostics if item["match_status"] != "unresolved"
    )
    result.update(
        {
            "target_coverage_percent": 100.0,
            "matched_segment_count": matched_segment_count,
            "difference_notes": [
                str(segment.get("difference_note", ""))
                for segment in segments
                if isinstance(segment, dict) and str(segment.get("difference_note", "")).strip()
            ],
        }
    )
    if selected_cues:
        result.update(
            {
                "sequence_numbers": ",".join(selected_in_order),
                "cue_count": len(selected_in_order),
                "duration_seconds": round(sum(durations), 3) if all(value is not None for value in durations) else None,
                "duration_available": all(value is not None for value in durations),
                "duration_scope": "selected confirmed and likely cue IDs only",
            }
        )
    return result


def _range_problems(ids: list[str], cue_by_id: dict[str, Cue], order_by_id: dict[str, int]) -> list[str]:
    if not ids:
        return ["Source range is empty"]
    unknown_ids = [cue_id for cue_id in ids if cue_id not in cue_by_id]
    if unknown_ids:
        return ["Source IDs are missing from the source file: " + ",".join(unknown_ids)]
    positions = [order_by_id[cue_id] for cue_id in ids]
    if positions != sorted(positions):
        return ["Source cue IDs inside this range are out of source order"]
    if positions != list(range(positions[0], positions[-1] + 1)):
        return ["Source cue range is not continuous"]
    return []


def _read_text(path: str) -> str:
    return Path(path).read_text(encoding="utf-8-sig")


def _json_out(value: Any) -> None:
    print(json.dumps(value, ensure_ascii=False, indent=2))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Parse numbered TXT/SRT and validate a subtitle mapping with match statuses")
    subparsers = parser.add_subparsers(dest="command", required=True)
    inspect_parser = subparsers.add_parser("inspect", help="parse and summarize a numbered TXT or SRT")
    inspect_parser.add_argument("source")
    inspect_parser.add_argument("--from-id")
    inspect_parser.add_argument("--to-id")
    check_parser = subparsers.add_parser("validate", help="validate mapping mechanics and report uncertain matches")
    check_parser.add_argument("source")
    check_parser.add_argument("target")
    check_parser.add_argument("mapping")

    args = parser.parse_args(argv)
    try:
        cues = parse_transcript(_read_text(args.source))
        if args.command == "inspect":
            chosen = cues
            if args.from_id or args.to_id:
                start = next((i for i, cue in enumerate(cues) if cue.id == str(args.from_id)), 0)
                end = next((i for i, cue in enumerate(cues) if cue.id == str(args.to_id)), len(cues) - 1)
                chosen = cues[start : end + 1]
            durations = [cue.duration for cue in cues]
            _json_out(
                {
                    "cue_count": len(cues),
                    "duration_seconds": round(sum(durations), 3) if all(x is not None for x in durations) else None,
                    "duration_available": all(x is not None for x in durations),
                    "cues": [asdict(cue) for cue in chosen],
                }
            )
            return 0

        target = _read_text(args.target)
        mapping = json.loads(_read_text(args.mapping))
        result = validate_match(cues, target, mapping)
        _json_out(result)
        return 0 if result["ok"] else 2
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        _json_out({"ok": False, "error": str(exc)})
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
