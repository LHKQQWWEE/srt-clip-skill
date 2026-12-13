from __future__ import annotations

import re
import unittest
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EDITORIAL = (ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
POLICY = (ROOT / "references/clip-selection-policy.md").read_text(encoding="utf-8")
CONTRACT = (ROOT / "references/runtime-contract.md").read_text(encoding="utf-8")
FINAL_CHECK = (ROOT / "references/final-check.md").read_text(encoding="utf-8")
QUALITY_RUBRIC = (ROOT / "tests/quality-rubric.md").read_text(encoding="utf-8")
SRT_TEXT = (ROOT / "tests/fixtures/runtime-replay.srt").read_text(encoding="utf-8")

QUESTION_LABELS = ("凭什么停下来？", "凭什么继续看？", "开头能否独立成立，并自然开启整条种草视频？")


def parse_fixture_srt(text: str) -> dict[str, dict[str, object]]:
    blocks = re.split(r"\n\s*\n", text.strip())
    cues: dict[str, dict[str, object]] = {}
    for block in blocks:
        lines = block.splitlines()
        if len(lines) < 3 or "-->" not in lines[1]:
            continue
        cue_id = lines[0].strip()
        start, end = (piece.strip() for piece in lines[1].split("-->"))
        cues[cue_id] = {"start": _seconds(start), "end": _seconds(end), "text": "\n".join(lines[2:])}
    return cues


def _seconds(timestamp: str) -> Decimal:
    match = re.fullmatch(r"(\d{2}):(\d{2}):(\d{2}),(\d{3})", timestamp)
    if not match:
        raise ValueError(timestamp)
    hour, minute, second, millis = (int(part) for part in match.groups())
    return Decimal(hour * 3600 + minute * 60 + second) + Decimal(millis) / 1000


SOURCE_CUES = parse_fixture_srt(SRT_TEXT)


def candidate(candidate_id: str, cue_ids: list[str], results: list[str], *, value: bool = True, choice_value: bool = True) -> dict[str, object]:
    return {
        "id": candidate_id,
        "title": f"方案 {candidate_id}",
        "cue_ids": cue_ids,
        "question_results": results,
        "opening_value": value,
        "choice_value": choice_value,
    }


def identify_potential_hooks(items: list[dict[str, object]]) -> list[dict[str, object]]:
    # Internal discovery is broad and independent of final presentation.
    return [item for item in items if item["opening_value"]]


def identify_candidates(items: list[dict[str, object]]) -> list[dict[str, object]]:
    # Display only choices that remain independently worth the user considering.
    return [item for item in identify_potential_hooks(items) if item["choice_value"]]


def status_line(item: dict[str, object], *, recommended_id: str) -> str:
    results = item["question_results"]
    passed = sum(result == "passed" for result in results)
    question_number = {1: "一", 2: "二", 3: "三"}
    failed = [f"问题{question_number[i]}未通过" for i, result in enumerate(results, 1) if result == "failed"]
    pending = [f"问题{question_number[i]}待核" for i, result in enumerate(results, 1) if result == "pending"]
    if pending:
        marks = [f"【三问：待核（{passed}/3通过）】", *(f"【{mark}】" for mark in pending), *(f"【{mark}】" for mark in failed)]
    else:
        marks = [f"【三问：{passed}/3通过】", *(f"【{mark}】" for mark in failed)]
    if item["id"] == recommended_id:
        marks.append("【AI推荐】")
    return " ".join(marks)


def duration_seconds(cue_ids: list[str]) -> Decimal:
    # For this fixture each candidate uses one contiguous source group; SRT spans include gaps.
    cues = [SOURCE_CUES[cue_id] for cue_id in cue_ids]
    return Decimal(cues[-1]["end"]) - Decimal(cues[0]["start"])


def format_seconds(value: Decimal) -> str:
    rounded = value.quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{rounded.normalize()}"


def render_candidates(items: list[dict[str, object]], recommended_id: str) -> list[str]:
    rendered = []
    for item in items:
        cues = [SOURCE_CUES[cue_id] for cue_id in item["cue_ids"]]
        source_ids = item["cue_ids"]
        source_span = f"#{source_ids[0]}–{source_ids[-1]}" if len(source_ids) > 1 else f"#{source_ids[0]}"
        estimated = duration_seconds(source_ids) / Decimal("1.5")
        lines = [f"{item['id']}｜{item['title']}", status_line(item, recommended_id=recommended_id)]
        lines.extend(str(cue["text"]) for cue in cues)
        lines.append(f"原始序号 {source_span} · 1.5倍速约{format_seconds(estimated)}秒")
        rendered.append("\n".join(lines))
    return rendered


def recommend_one(items: list[dict[str, object]], recommended_id: str | None) -> str | None:
    if not items:
        return None
    by_id = {item["id"]: item for item in items}
    if recommended_id not in by_id:
        raise ValueError("推荐必须来自已展示候选")
    full_pass = [item for item in items if item["question_results"] == ["passed"] * 3]
    if full_pass and by_id[recommended_id] not in full_pass:
        raise ValueError("存在 3/3 候选时推荐必须来自其中")
    return recommended_id


def render_clips(candidates: list[dict[str, object]], user_selected_ids: list[str] | None, bodies: dict[str, list[dict[str, object]]], required_points: set[str]) -> list[dict[str, object]]:
    if user_selected_ids is None:
        raise RuntimeError("等待用户明确选择开头")
    if not 1 <= len(user_selected_ids) <= 3:
        raise ValueError("用户最多选择三个开头")
    by_id = {item["id"]: item for item in candidates}
    clips = []
    for opener_id in user_selected_ids:
        opener = by_id[opener_id]
        body = bodies[opener_id]
        clips.append({
            "opening_id": opener_id,
            "opening_text": [SOURCE_CUES[cue_id]["text"] for cue_id in opener["cue_ids"]],
            "opening_review": list(opener["question_results"]),
            "cues": [*opener["cue_ids"], *[item["id"] for item in body]],
            "blocks": ["opening", *[item["block"] for item in body]],
        })
    for clip, opener_id in zip(clips, user_selected_ids):
        if clip["opening_id"] != opener_id:
            raise AssertionError("成片未从用户选择的对应开头开始")
        if clip["opening_review"] != by_id[opener_id]["question_results"]:
            raise AssertionError("用户选择未通过候选时审核状态被改写")
        if not required_points.issubset({point for item in bodies[opener_id] for point in item.get("points", set())}):
            raise AssertionError("单条成片未覆盖全部有效卖点")
    return clips


class OpeningCandidateQuantityTests(unittest.TestCase):
    def setUp(self):
        # Exact cue text and timings come from the bundled six-cue SRT regression fixture.
        self.candidates = [
            candidate("A", ["1", "2"], ["passed", "passed", "passed"]),
            candidate("B", ["3"], ["passed", "failed", "passed"]),
            candidate("C", ["5"], ["passed", "failed", "failed"], choice_value=False),
        ]

    def test_A_full_potential_inventory_then_choice_value_filtering(self):
        potential = identify_potential_hooks(self.candidates)
        visible = identify_candidates(potential)
        self.assertEqual([item["id"] for item in potential], ["A", "B", "C"])
        self.assertEqual([item["id"] for item in visible], ["A", "B"])
        self.assertEqual([sum(value == "passed" for value in item["question_results"]) for item in visible], [3, 2])
        self.assertIn("以下三问是唯一有效的开头质量审核标准", EDITORIAL)
        self.assertIn("三问状态本身不自动决定展示或淘汰", EDITORIAL)
        self.assertIn("仍具备实际选择价值", EDITORIAL)
        self.assertLess(EDITORIAL.index(QUESTION_LABELS[0]), EDITORIAL.index(QUESTION_LABELS[1]))
        self.assertLess(EDITORIAL.index(QUESTION_LABELS[1]), EDITORIAL.index(QUESTION_LABELS[2]))
        self.assertTrue(all(EDITORIAL.count(label) == 1 for label in QUESTION_LABELS))

    def test_B_failed_candidate_with_independent_choice_value_remains_visible(self):
        visible = identify_candidates(self.candidates)
        self.assertEqual(recommend_one(visible, "A"), "A")
        self.assertEqual([item["id"] for item in visible], ["A", "B"])
        self.assertIn("B", [item["id"] for item in visible])
        self.assertIn("默认两条视频是产出目标", POLICY)
        self.assertIn("候选不足两个、没有 3/3 候选或用户只选一个/三个时，不得凑数", POLICY)

    def test_C_no_full_pass_still_recommends_one_honestly_without_quota_filling(self):
        items = [candidate("B", ["3"], ["passed", "failed", "passed"]), candidate("C", ["5"], ["passed", "failed", "failed"])]
        self.assertEqual(recommend_one(items, "C"), "C")
        cards = render_candidates(items, "C")
        self.assertEqual(sum("【AI推荐】" in card for card in cards), 1)
        self.assertIn("【三问：1/3通过】 【问题二未通过】 【问题三未通过】", cards[1])
        self.assertNotIn("3/3通过", "\n".join(cards))

    def test_D_uncertain_transcription_stays_original_and_pending_never_passes(self):
        original_text = SOURCE_CUES["4"]["text"]
        uncertain = candidate("D", ["4"], ["passed", "pending", "failed"])
        card = render_candidates([uncertain], "D")[0]
        self.assertIn(original_text, card)
        self.assertIn("【三问：待核（1/3通过）】 【问题二待核】 【问题三未通过】", card)
        self.assertNotIn("问题二通过", card)
        self.assertEqual(SOURCE_CUES["4"]["text"], original_text)

    def test_E_user_choice_of_one_two_or_three_controls_cut_count_without_auto_selection(self):
        bodies = {item["id"]: [{"id": f"{item['id']}-body", "block": f"body-{item['id']}", "points": {"fit", "fabric"}}] for item in self.candidates}
        required = {"fit", "fabric"}
        with self.assertRaisesRegex(RuntimeError, "等待用户"):
            render_clips(self.candidates, None, bodies, required)
        for selection in (["A"], ["A", "B"], ["A", "B", "C"]):
            clips = render_clips(self.candidates, list(selection), bodies, required)
            self.assertEqual(len(clips), len(selection))
            self.assertEqual([clip["opening_id"] for clip in clips], selection)
        selected_unrecommended = render_clips(self.candidates, ["B"], bodies, required)
        self.assertEqual(selected_unrecommended[0]["opening_id"], "B")
        self.assertEqual(selected_unrecommended[0]["opening_review"], ["passed", "failed", "passed"])

    def test_F_display_is_compact_complete_source_mapped_and_uses_full_candidate_duration(self):
        cards = render_candidates(identify_candidates(self.candidates), "A")
        self.assertEqual(len(cards), 2)
        first = cards[0].splitlines()
        self.assertEqual(first[0], "A｜方案 A")
        self.assertEqual(first[1], "【三问：3/3通过】 【AI推荐】")
        self.assertEqual(first[2], SOURCE_CUES["1"]["text"])
        self.assertEqual(first[3], SOURCE_CUES["2"]["text"])
        self.assertEqual(first[4], "原始序号 #1–2 · 1.5倍速约1.3秒")
        self.assertEqual(sum(card.count("AI推荐") for card in cards), 1)
        self.assertFalse(any("审核表" in card or "问题一、问题二、问题三" in card for card in cards))
        self.assertNotIn("...", "\n".join(cards))
        self.assertIn(SOURCE_CUES["3"]["text"], "\n".join(cards))
        self.assertNotIn(SOURCE_CUES["5"]["text"], "\n".join(cards))
        self.assertIn("按 1.5 倍速估算的时长", EDITORIAL)

    def test_candidate_identification_is_uncapped_and_excludes_only_no_value_content(self):
        items = [candidate(str(i), ["3"], ["failed"] * 3, value=True) for i in range(12)]
        items += [candidate("weak", ["4"], ["passed"] * 3, value=True, choice_value=False)]
        items += [candidate("body", ["4"], ["passed"] * 3, value=False)]
        self.assertEqual(len(identify_potential_hooks(items)), 13)
        self.assertEqual(len(identify_candidates(items)), 12)
        self.assertNotIn("weak", [item["id"] for item in identify_candidates(items)])
        self.assertNotIn("body", [item["id"] for item in identify_potential_hooks(items)])

    def test_independent_complete_cuts_keep_full_coverage_and_opening_specific_order(self):
        openers = [candidate("A", ["1", "2"], ["passed"] * 3), candidate("B", ["3"], ["failed"] * 3)]
        bodies = {
            "A": [{"id": "A-fit", "block": "fit", "points": {"fit"}}, {"id": "A-fabric", "block": "fabric", "points": {"fabric"}}],
            "B": [{"id": "B-fabric", "block": "fabric", "points": {"fabric"}}, {"id": "B-fit", "block": "fit", "points": {"fit"}}],
        }
        clips = render_clips(openers, ["A", "B"], bodies, {"fit", "fabric"})
        self.assertEqual(clips[0]["blocks"], ["opening", "fit", "fabric"])
        self.assertEqual(clips[1]["blocks"], ["opening", "fabric", "fit"])
        self.assertEqual(clips[1]["opening_review"], ["failed"] * 3)
        self.assertIn("用户实际选择几个开头，分别生成几条独立完整成片", POLICY)

    def test_display_checkpoint_stops_before_full_cut_compilation(self):
        self.assertIn("模式一", CONTRACT)
        self.assertIn("等待用户明确选择1–3个开头", CONTRACT)
        self.assertIn("用户已指定开头时", CONTRACT)
        self.assertIn("用户选择前不得自动选中", CONTRACT)
        self.assertIn("正式成片", POLICY)
        self.assertIn("只推荐一个最佳开头", FINAL_CHECK)
        self.assertIn("默认两条目标不得用于自动选择", QUALITY_RUBRIC)


if __name__ == "__main__":
    unittest.main()

