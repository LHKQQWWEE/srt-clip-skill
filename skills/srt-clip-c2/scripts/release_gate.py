#!/usr/bin/env python3
"""Development-only semantic, packaging, mirror, and version release gates."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
import unicodedata
import zipfile
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parents[1]
PLUGIN_ROOT = next(parent for parent in SKILL_ROOT.parents if (parent / "VERSION").is_file())
EXPECTED_CORE = "0.4.7"
EXPECTED_SKILL = "0.4.92"
ACTIVE_SURFACES = (
    "SKILL.md", "README.md", "START-HERE.md", "ENVIRONMENT.md", "agents/openai.yaml",
    "references/ai-first-constitution.md", "references/runtime-contract.md", "references/content-admission-policy.md",
    "references/clip-selection-policy.md", "references/editorial-policy.md", "references/promotion-policy.md",
    "references/final-check.md", "references/global-rules.md", "references/long-context-mode.md",
    "references/highlight-selection.md", "references/product-knowledge-registry.md",
    "references/update-protocol.md", "tests/quality-rubric.md", "tests/test_duration_purchase_information_policy.py",
    "references/runtime-current.md", "references/execution-summary.json",
    "references/runtime-manifest.json", "scripts/selection.schema.json", "scripts/README.md",
    "scripts/prohibited_term_guard.py", "scripts/srt_tools.py",
    "tests/prohibited-term-regression-cases.md", "tests/test_duplicate_expression_policy.py",
    "tests/content-admission-regression-cases.json", "tests/product-attribution-regression-cases.json",
    "tests/content-product-linkage-cases.json", "tests/test_content_admission_policy.py",
    "tests/test_product_attribution_context.py", "tests/test_content_product_linkage.py",
    "tests/emotion-driven-promotion-cases.md", "tests/test_emotion_driven_promotion_policy.py",
    "tests/test_absolute_term_policy.py", "tests/test_dynamic_blocks_and_duration.py",
    "tests/test_selection_structure.py", "tests/test_opening_momentum_policy.py",
    "tests/opening-momentum-regression-cases.md", "tests/real-opening-hook-regression.md", "tests/test_opening_candidate_quantity.py",
    "tests/test_dynamic_hook_policy.py", "tests/test_user_specified_opening_mode.py",
    "tests/user-specified-opening-mode-regression-cases.md", "C2-Universal-Portable.md",
)
PLUGIN_SURFACES = ("README.md", "START-HERE.md", "CHANGELOG.md", "plugin.json", ".codex-plugin/plugin.json")

_MULTI_HOOK_SHARE = re.compile(
    r"(?:多方案|多开头|不同方案|多个方案|多条成片).{0,70}(?:共享|共用|沿用|复用).{0,35}(?:最佳|同一|开头|钩子)"
    r"|(?:最佳|同一).{0,20}(?:开头|钩子).{0,45}(?:共享|共用|沿用).{0,25}(?:多方案|多个方案|多条成片)",
    re.IGNORECASE,
)
_CANDIDATE_CAP = re.compile(
    r"(?:候选|开头).{0,20}(?:最多|至多|上限).{0,12}(?:识别|筛选|展示|显示|输出).{0,14}(?:三个|3\s*个|三项|3\s*项)"
    r"|(?:候选|开头).{0,20}(?:识别|筛选|展示|显示|输出).{0,14}(?:最多|至多|上限).{0,12}(?:三个|3\s*个|三项|3\s*项)"
    r"|(?:最多|至多|上限).{0,12}(?:识别|筛选|展示|显示|输出).{0,14}(?:三个|3\s*个|三项|3\s*项)",
    re.IGNORECASE,
)
_AUTO_OPENING_SELECTION = re.compile(
    r"(?:AI|人工智能|系统|模型|默认|默认规则)?[^。！？；;!?]{0,12}(?:自动|自行)(?:筛选|选择|选中)(?:[^。！？；;!?]{0,12})(?:开头|候选)"
    r"|(?:defaultto|automaticallyselects?)(?:two|2)(?:openings?|hooks?)",
    re.IGNORECASE,
)
_FAILED_OPENING_HIDDEN = re.compile(
    r"(?:未通过|不通过|未全部通过|未全通过)的(?:开头)?候选.{0,12}(?:直接)?(?:淘汰|隐藏|排除|不展示)"
    r"|(?:只|仅)(?:展示|保留|识别|输出)(?:三问)?(?:全部通过|全通过|3/3)(?:的)?(?:开头)?候选"
    r"|(?:只|仅)(?:展示|保留|输出)(?:三问)?(?:3/3|全部通过|全通过)候选",
    re.IGNORECASE,
)
_ALL_CANDIDATES_DISPLAYED = re.compile(
    r"(?:完整展示所有有开头(?:使用)?价值的候选|展示所有有开头(?:使用)?价值的候选|完整展示全部候选|必须展示全部候选)",
    re.IGNORECASE,
)
_MECHANICAL_BOARD_VALUE_ORDER = re.compile(
    r"(?:按|依|依据)(?:各?板块|内容板块|购买价值|卖点价值).{0,18}(?:由高到低|从高到低|高低机械|高低顺序|排序|排序放置)"
    r"|价值最高的板块.{0,18}(?:固定|必须|一律|优先放).{0,12}(?:开头后|前面|最前)",
    re.IGNORECASE,
)
_FIXED_BLOCK_ORDER = re.compile(
    r"(?:内容结构|板块顺序|成交结构).{0,35}(?:固定|统一|必须按|一律按|始终按).{0,30}(?:模板|顺序|结构)",
    re.IGNORECASE,
)
_DURATION_CAP = re.compile(
    r"(?:超过|大于|高于|达到|满)\s*(?:120\s*秒|两分钟|二分钟|2\s*分钟)(?:后|之后)?"
    r"[^。！？；;!?]{0,24}(?:才|允许|可以|可|删|截|压缩|裁剪)",
    re.IGNORECASE,
)
_RETIRED_DURATION_SPEED = re.compile(
    r"(?:1(?:\.0+)?倍速|1\.0+倍|1\.0+x|source(?:playback)?speed(?:of)?1(?:\.0+)?\b)"
    r"|1\.2(?:倍速|倍|x)(?:只|仅|专)用?(?:于|作)?(?:开头|钩子)"
    r"|(?:只|仅|专)有?(?:开头|钩子)[^。！？；;!?]{0,18}(?:按|使用|采用|以)1\.2(?:倍速|倍)"
    r"|1\.2x[^。！？；;!?]{0,40}(?:only|solely)(?:to|for)[^。！？；;!?]{0,12}(?:opening|hook)"
    r"|(?:only|solely)(?:the)?(?:opening|hook)[^。！？；;!?]{0,25}1\.2x"
    r"|opening(?:-hook)?(?:'s)?1\.2xreferenceisseparatefromwhole-cut"
    r"|full_clip_playback_speed[\"']\s*,\s*1(?:\.0+)?\s*\)"
    r"|1\.2(?:倍速|倍|x)",
    re.IGNORECASE,
)

_CLOSING_ACTIVITY_EXCEPTION = re.compile(
    r"(?:福利|优惠|活动).{0,12}(?:仍在|正处于|有效期内|活动期|期间).{0,28}"
    r"(?:可以|可|允许|能够).{0,15}(?:留在|放在|保留|置于).{0,8}(?:最后|结尾)"
    r"|活动(?:有效期|期内).{0,25}(?:可以|可|允许).{0,12}(?:保留|放在|留在|置于).{0,5}(?:最后|结尾)",
    re.IGNORECASE,
)
_VERSION_MENTION = re.compile(r"\b(?:Skill|Plugin)(?:\s*/\s*Plugin)?\s*(?:版本\s*)?`?(\d+\.\d+\.\d+)`?", re.IGNORECASE)
_DIRECT_NEGATION = re.compile(
    r"(?:不(?!得|应|许|要|能|可)|不得|禁止|不应|不许|不要|避免|不能|不可|不允许|不可以)"
    r"(?:规定|设置|限制|采用|让|把|将|再|按|使用|提出|输出|展示|保留|核验|发布|写入|写)?[^。！？；;!?]{0,14}$"
)


def normalized_sha256(data: bytes) -> str:
    return hashlib.sha256(data.replace(b"\r\n", b"\n").replace(b"\r", b"\n")).hexdigest()


def _negated_action(clause: str, label: str) -> bool:
    if label == "automatic_opening_selection":
        action = re.search(r"(?:自动|自行)(?:筛选|选择|选中)", clause)
    elif label == "hide_failed_opening_candidate":
        action = re.search(r"(?:淘汰|隐藏|排除|不展示)", clause)
    else:
        return False
    if not action:
        return False
    prefix = clause[:action.start()]
    return bool(re.search(r"(?:不得|不应|不许|不要|不能|不可|不允许|不可以|禁止|避免)[^。！？；;!?]{0,14}$", prefix))


def semantic_conflicts(text: str) -> list[tuple[int, str, str]]:
    """Return positive claims that revive a retired selection or structure rule."""
    conflicts = []
    for line_number, line in enumerate(text.splitlines(), 1):
        for clause in re.split(r"(?<=[。！？；;!?])", line):
            if not clause.strip():
                continue
            compact = re.sub(r"\s+", "", unicodedata.normalize("NFKC", clause))
            if _RETIRED_DURATION_SPEED.search(compact):
                conflicts.append((line_number, "retired_duration_speed", clause.strip()))
            candidates = (
                ("hook_reuse", _MULTI_HOOK_SHARE),
                ("candidate_display_cap", _CANDIDATE_CAP),
                ("automatic_opening_selection", _AUTO_OPENING_SELECTION),
                ("hide_failed_opening_candidate", _FAILED_OPENING_HIDDEN),
                ("display_all_opening_candidates", _ALL_CANDIDATES_DISPLAYED),
                ("mechanical_board_value_order", _MECHANICAL_BOARD_VALUE_ORDER),
                ("fixed_block_order", _FIXED_BLOCK_ORDER),
                ("duration_cap", _DURATION_CAP),
                ("closing_activity_exception", _CLOSING_ACTIVITY_EXCEPTION),
            )
            for label, pattern in candidates:
                match = pattern.search(clause)
                if match and not (_DIRECT_NEGATION.search(clause[: match.start()]) or _negated_action(clause, label)):
                    conflicts.append((line_number, label, clause.strip()))
            for match in _VERSION_MENTION.finditer(clause):
                version = tuple(int(part) for part in match.group(1).split("."))
                expected = tuple(int(part) for part in EXPECTED_SKILL.split("."))
                if version < expected and not _DIRECT_NEGATION.search(clause[: match.start()]):
                    conflicts.append((line_number, "stale_version", clause.strip()))
    return conflicts


def current_changelog_entry(text: str) -> str:
    """Keep semantic checks on the active release note, not historical entries."""
    headings = list(re.finditer(r"(?m)^##\s+", text))
    return text[: headings[1].start()] if len(headings) > 1 else text


def tracked_files(root: Path) -> dict[str, bytes]:
    return {
        path.relative_to(root).as_posix(): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix not in {".pyc", ".pyo"}
    }


def assert_current_test_contract() -> None:
    tests = SKILL_ROOT / "tests"
    required = {
        "test_opening_momentum_policy.py": (
            "test_all_regression_scenarios_and_frozen_runtime_boundary",
            "test_only_current_three_questions_are_authoritative_and_ordered",
            "test_front_two_seconds_is_based_on_actual_planned_playback",
            "test_context_independence_connection_words_and_visual_pending",
            "test_product_interest_is_distinct_from_source_attribution",
            "test_minimum_sufficient_core_hook_and_real_continuation",
        ),
        "test_opening_candidate_quantity.py": (
            "test_A_full_potential_inventory_then_choice_value_filtering",
            "test_B_failed_candidate_with_independent_choice_value_remains_visible",
            "test_C_no_full_pass_still_recommends_one_honestly_without_quota_filling",
            "test_D_uncertain_transcription_stays_original_and_pending_never_passes",
            "test_E_user_choice_of_one_two_or_three_controls_cut_count_without_auto_selection",
            "test_F_display_is_compact_complete_source_mapped_and_uses_full_candidate_duration",
        ),
        "test_confirmed_workflow.py": ("test_mixed_dynamic_cues_remain_atomic_for_source_and_timing_verification", "test_04_text_only_context_tracks_event_lifecycle", "test_immutable_cue_records_bind_id_text_and_exact_duration", "test_any_text_or_final_sequence_mismatch_fails"),
        "test_duplicate_expression_policy.py": ("test_differently_worded_generic_praise_competes_for_one_best_line", "test_useful_information_can_continue_past_90_seconds_without_hard_cut"),
        "test_absolute_term_policy.py": ("test_confirmed_product_claims_are_blocked_as_full_cues", "test_first_and_best_ordinary_language_is_allowed", "test_unconfirmed_asr_lookalikes_do_not_become_hits"),
        "test_commerce_advisory_policy.py": ("test_current_platform_research_is_not_blocked_by_the_srt_tool_boundary", "test_advice_distinguishes_evidence_and_gives_actionable_measurement", "test_plugin_launcher_scopes_tools_and_shows_the_90_second_review"),
        "test_real_opening_hook_regression.py": (
            "test_four_real_materials_and_all_required_case_anchors_are_present",
            "test_target_product_interest_and_fit_limit_are_explicit",
        ),
        "test_release_gate.py": (
            "test_unrelated_negation_does_not_hide_a_retired_candidate_cap",
            "test_detects_retired_duration_and_closing_activity_rules_in_plain_chinese",
            "test_blocks_automatic_opening_selection_and_failed_candidate_hiding",
            "test_allows_user_owned_choice_and_value_filtered_display",
            "test_detects_unconditional_full_candidate_display",
            "test_inactive_historical_material_does_not_block_current_runtime",
            "test_detects_retired_whole_clip_speed_and_hook_only_variants",
            "test_semantic_scan_excludes_gitignored_superpowers_work_notes",
        ),
        "test_dynamic_blocks_and_duration.py": (
            "test_duration_policy_has_target_tolerance_and_review_without_old_threshold",
            "test_content_boards_are_open_and_dynamically_ordered_as_units",
            "test_promotion_uses_contextual_minimum_complete_set_and_keeps_ad_boundaries",
            "test_schema_records_open_boards_promotion_and_per_plan_duration_review",
        ),
        "test_duration_purchase_information_policy.py": (
            "test_duration_uses_installed_90_second_target_without_new_fixed_tiers",
            "test_purchase_information_competition_preserves_distinct_value",
            "test_omitted_independent_candidates_keep_a_traceable_reason",
            "test_promotion_keeps_the_existing_ad_boundary_and_delivery_format",
        ),
        "test_purchase_prompt_neutrality.py": (
            "test_classification_uses_full_context_and_function_not_keywords",
            "test_units_preserve_context_customers_skus_and_conditions",
            "test_candidates_compete_without_dropping_independent_value",
            "test_close_checks_required_cases_and_source_truth",
            "test_promotion_has_no_fixed_category_count_or_duration_cap",
        ),
        "test_emotion_driven_promotion_policy.py": (
            "test_promotion_authority_connects_to_the_current_full_clip",
            "test_information_granularity_preserves_independent_conditions",
            "test_complete_combinations_compete_without_forced_shortening",
            "test_first_phase_body_orchestration_and_whole_clip_duration_are_frozen",
        ),
        "test_content_admission_policy.py": (
            "test_semantic_function_not_keyword_blacklist_controls_admission",
            "test_final_cut_stands_alone_for_first_time_viewer",
            "test_expected_scenarios_cover_operation_false_positive_and_context_recovery",
        ),
        "test_product_attribution_context.py": (
            "test_contextual_attribution_order_is_explicit",
            "test_product_number_alone_cannot_establish_identity",
            "test_matching_support_and_same_product_variants_are_not_split",
            "test_pronouns_and_product_switches_use_adjacent_context",
        ),
        "test_content_product_linkage.py": (
            "test_admission_and_product_attribution_remain_separate",
            "test_operations_stay_excluded_even_when_product_is_known",
            "test_final_check_uses_only_the_completed_cut_context",
            "test_pairing_is_kept_whole_when_viewer_can_understand_both_items",
        ),
        "test_srt_tools.py": ("test_full_clip_duration_uses_fixed_speed_and_reviews_exactly_above_100_seconds",),
        "test_selection_structure.py": (
            "test_promotion_cue_cannot_support_or_rank_as_a_selling_point",
            "test_promotion_block_must_be_last",
            "test_selected_cues_cannot_cross_and_reenter_a_board",
            "test_dynamic_price_offer_gift_benefit_countdown_and_scarcity_are_rejected_in_cta",
            "test_verified_current_sku_list_price_is_allowed_in_body",
            "test_absolute_product_claims_remain_blocked_inside_promotion",
            "test_duration_over_100_seconds_requires_a_review_without_forcing_omission",
        ),
    }
    for relative, phrases in required.items():
        path = tests / relative
        if not path.is_file():
            raise ValueError(f"required current regression test missing: {relative}")
        content = path.read_text(encoding="utf-8")
        for phrase in phrases:
            if phrase not in content:
                raise ValueError(f"required regression assertion missing: {phrase!r} in {relative}")
    stale_tokens = (
        "tests/history/", "release-acceptance-0.4.37", "dynamic-hook-regression-0.4.30",
        "opening-selection-regression-0.4.40", "run_historical_material_acceptance.py",
    )
    for path in tests.rglob("*"):
        if path.is_file() and path.suffix in {".py", ".md", ".json"}:
            text = path.read_text(encoding="utf-8")
            if any(token in text for token in stale_tokens):
                raise ValueError(f"test references a retired historical artifact: {path.relative_to(SKILL_ROOT)}")
    opener_test = (tests / "test_opening_candidate_quantity.py").read_text(encoding="utf-8")
    for phrase in ("def render_candidates", "def render_clips", "等待用户明确选择开头", "全部有效卖点"):
        if phrase not in opener_test:
            raise ValueError(f"opening regression assertions missing: {phrase}")


def assert_no_historical_package_files() -> None:
    """Keep inactive history intact, but never include it in the active runtime graph."""
    manifest_path = SKILL_ROOT / "references/runtime-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    active_paths = ["SKILL.md", manifest.get("runtime_file", "")]
    active_paths.extend(manifest.get("source_files", []))
    active_paths.extend(manifest.get("summary_files", []))
    active_paths.extend(manifest.get("optional_summary_files", []))
    for raw in active_paths:
        relative = str(raw).replace("\\", "/")
        lowered = relative.casefold()
        if any(part in lowered.split("/") for part in ("history", "historical", "archive", "acceptance")) or lowered.startswith("docs/superpowers/plans/"):
            raise ValueError(f"inactive historical material is referenced by the active runtime: {relative}")
    changelog = PLUGIN_ROOT / "CHANGELOG.md"
    if changelog.is_file():
        headings = re.findall(r"(?m)^## Skill / Plugin (\d+\.\d+\.\d+)", changelog.read_text(encoding="utf-8"))
        if headings and headings[0] != EXPECTED_SKILL:
            raise ValueError("the first changelog entry is not the current release")
    active_sources = [SKILL_ROOT / str(item) for item in active_paths if item and not any(char in str(item) for char in "*?[")]
    stale_markers = ("0.4." + "43", "0.4." + "44", "old-" + "dictionary", "第三" + "阶段")
    for path in active_sources:
        if path.is_file() and path.suffix.lower() in {".md", ".json"}:
            content = path.read_text(encoding="utf-8")
            for marker in stale_markers:
                if marker in content:
                    raise ValueError(f"stale rule/version marker remains in active source: {path.relative_to(PLUGIN_ROOT)}")


def assert_versions_and_generated_files() -> None:
    plugin = json.loads((PLUGIN_ROOT / "plugin.json").read_text(encoding="utf-8"))
    companion = json.loads((PLUGIN_ROOT / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
    manifest_path = SKILL_ROOT / "references/runtime-manifest.json"
    summary_path = SKILL_ROOT / "references/execution-summary.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    core = (PLUGIN_ROOT / "VERSION").read_text(encoding="utf-8").strip()
    skill = (SKILL_ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if core != EXPECTED_CORE or manifest.get("core_version") != core:
        raise ValueError("Core version and runtime manifest disagree")
    if skill != EXPECTED_SKILL or plugin.get("version") != skill:
        raise ValueError("Skill/plugin versions disagree with the release target")
    if manifest.get("skill_version") != skill or summary.get("skill_version") != skill:
        raise ValueError("Runtime manifest or execution summary has a stale Skill version")
    if summary.get("core_version") != core:
        raise ValueError("Execution summary has a stale Core version")
    openai = plugin.get("extensions", {}).get("com.openai", {})
    interface = openai.get("interface", {})
    companion_interface = companion.get("interface", {})
    if interface.get("defaultPrompt") != companion_interface.get("defaultPrompt"):
        raise ValueError("Plugin entry prompts disagree")
    if openai.get("displayName") != companion.get("displayName") or openai.get("longDescription") != companion.get("longDescription"):
        raise ValueError("Plugin companion presentation metadata disagrees")

    build_check = subprocess.run([sys.executable, str(SKILL_ROOT / "scripts/build_runtime.py"), "--check"], capture_output=True, text=True)
    if build_check.returncode:
        raise ValueError("compiled runtime/manifest check failed: " + (build_check.stdout + build_check.stderr).strip())
    summary_check = subprocess.run([
        sys.executable, str(SKILL_ROOT / "scripts/execution_summary.py"), "validate",
        "--skill-root", str(SKILL_ROOT), "--summary", str(summary_path),
    ], capture_output=True, text=True)
    if summary_check.returncode:
        raise ValueError("execution summary validation failed: " + (summary_check.stdout + summary_check.stderr).strip())

    import importlib.util
    spec = importlib.util.spec_from_file_location("c2_build_portable", SKILL_ROOT / "scripts/build_portable.py")
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    portable_path = SKILL_ROOT / "C2-Universal-Portable.md"
    if portable_path.read_text(encoding="utf-8") != module.build():
        raise ValueError("portable runtime is not generated from current sources")


def assert_prohibited_term_contract() -> None:
    sys.path.insert(0, str(SKILL_ROOT / "scripts"))
    import prohibited_term_guard as guard

    entries = guard.load_term_registry()
    by_term = {entry.term: entry for entry in entries}
    direct = {entry.term for entry in entries if entry.match_class == "direct"}
    material_terms = {"羊毛", "兔毛", "貂", "羊皮", "皮草", "羊绒", "特殊动物绒"}
    if not material_terms <= direct:
        raise ValueError("the existing material direct terms are missing")
    material_entries = [entry for entry in entries if entry.term in material_terms]
    if len(material_entries) != len(material_terms) or any("材质" not in entry.category for entry in material_entries):
        raise ValueError("the material switch must route exactly the registered material categories")
    off_report = guard.build_report([guard.Cue("m1", "2.1%绵羊毛混纺")], entries)
    on_report = guard.build_report([guard.Cue("m1", "2.1%绵羊毛混纺")], entries, material_compliance_gate=True)
    if off_report["excluded_full_cue_ids"] or on_report["excluded_full_cue_ids"] != ["m1"]:
        raise ValueError("material gate default OFF or explicit ON behavior failed")
    field_rules = (SKILL_ROOT / "references/global-rules.md").read_text(encoding="utf-8")
    if "标题与话题禁用“羽绒”" not in field_rules or "正文原话及商品识别不因此删除" not in field_rules or "羽绒服”**" in field_rules:
        raise ValueError("the title/topic-only 羽绒 rule is missing or retains the superseded term")
    absolute = {"国家级", "最高级", "顶级", "首选", "绝无仅有", "史无前例", "第一", "最好", "全网最好"}
    if not absolute <= by_term.keys() or any(by_term[term].match_class != "contextual" for term in absolute):
        raise ValueError("absolute-term registry is incomplete or classified inconsistently")
    if by_term["不起球"].allowed_exceptions != ("不易起球",):
        raise ValueError("the confirmed pilling-expression protection changed")
    if by_term["最好"].confirmed_equivalents != ("全网没有比这件更好的",):
        raise ValueError("the confirmed best-equivalent registration changed")
    if by_term["首选"].allowed_exceptions:
        raise ValueError("首选 must not have a product-promotion whitelist")

    cues = [
        guard.Cue("1", "销量第一"),
        guard.Cue("2", "第一步先看版型"),
        guard.Cue("3", "这件是我的首选"),
        guard.Cue("4", "最好明天发货"),
        guard.Cue("5", "这件不易起球"),
        guard.Cue("6", "这件国家计级活动款"),
    ]
    report = guard.build_report(cues, entries)
    if report["contextual_block_ids"] != ["1", "3"] or report["contextual_allow_ids"] != ["2", "4"]:
        raise ValueError("contextual product claims or ordinary language failed the release sample")
    if report["excluded_full_cue_ids"] != ["1", "3"] or any(item["auto_blocked"] for item in report["asr_suspicions"]):
        raise ValueError("cue-scope or unconfirmed-ASR behavior changed")


def assert_release_conflict_residuals() -> None:
    rules = (SKILL_ROOT / "references/global-rules.md").read_text(encoding="utf-8")
    editorial = (SKILL_ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
    final_check = (SKILL_ROOT / "references/final-check.md").read_text(encoding="utf-8")
    if "不得设“我的首选”“首选搭配”等商品宣传白名单" not in rules:
        raise ValueError("the dictionary must explicitly prevent 首选 promo whitelists")
    if "商品语境中的“我的首选”“首选搭配”不得作为白名单" not in final_check:
        raise ValueError("final check does not enforce the 首选 rule")
    if "客观事实证明不解除拦截" not in final_check:
        raise ValueError("final check must not create a proof-based exemption")
    if "混合字幕按完整字幕句选取" not in editorial or "不得从字幕句内截取子句" not in editorial:
        raise ValueError("mixed subtitle rules must preserve complete cue text and timing")


def semantic_surface_paths() -> list[Path]:
    text_suffixes = {".md", ".json", ".yaml", ".yml", ".py", ".toml", ".txt"}
    # Ignore local, git-ignored Superpowers working notes; they are not release files.
    return [
        path for path in PLUGIN_ROOT.rglob("*")
        if path.is_file()
        and path.suffix.lower() in text_suffixes
        and "__pycache__" not in path.parts
        and ".git" not in path.parts
        and ".superpowers" not in path.parts
        and not ({component.casefold() for component in path.relative_to(PLUGIN_ROOT).parts} & {"archive", "history", "historical", "acceptance"})
        and not path.relative_to(PLUGIN_ROOT).as_posix().casefold().startswith("docs/superpowers/plans/")
        and path.name != "release_gate.py"
        # This regression file intentionally synthesizes retired phrases as adversarial inputs.
        and path.name != "test_release_gate.py"
    ]


def assert_semantic_surfaces() -> None:
    # The detector's own regexes describe retired variants as patterns, not as
    # operational rules. Its behavior is separately tested by encoded fixtures.
    paths = semantic_surface_paths()
    for path in paths:
        relative = path.relative_to(PLUGIN_ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        if path.name == "CHANGELOG.md":
            text = current_changelog_entry(text)
        if path.name == "selection.schema.json":
            speed = json.loads(text)["properties"]["full_clip_playback_speed"]
            if speed.get("const") != 1.5 or speed.get("default") != 1.5:
                raise ValueError(f"whole-cut speed schema mismatch in {relative}")
        if path.name == "execution-summary.json":
            text = json.loads(text).get("summary", "")
        elif path.name == "plugin.json":
            payload = json.loads(text)
            text = json.dumps(payload, ensure_ascii=False, indent=2)
        conflicts = semantic_conflicts(text)
        if conflicts:
            line, label, excerpt = conflicts[0]
            raise ValueError(f"semantic conflict {label} in {relative}:{line}: {excerpt}")

    for relative in ACTIVE_SURFACES:
        if not (SKILL_ROOT / relative).is_file():
            raise ValueError(f"active rule surface missing: {relative}")

    editorial = (SKILL_ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
    selection = (SKILL_ROOT / "references/clip-selection-policy.md").read_text(encoding="utf-8")
    final_check = (SKILL_ROOT / "references/final-check.md").read_text(encoding="utf-8")
    long_context = (SKILL_ROOT / "references/long-context-mode.md").read_text(encoding="utf-8")
    for text, phrase, source in (
        (editorial, "全量识别潜在钩子", "editorial-policy.md"),
        (editorial, "潜在钩子全量识别、三问审核、候选竞争和最终展示是不同环节", "editorial-policy.md"),
        (editorial, "具有购买价值不自动具有开头价值", "editorial-policy.md"),
        (editorial, "以下三问是唯一有效的开头质量审核标准", "editorial-policy.md"),
        (editorial, "最终只展示仍具备实际选择价值", "editorial-policy.md"),
        (editorial, "有独立选择价值的未通过或待核候选可以展示", "editorial-policy.md"),
        (editorial, "原始语境中的商品身份归属，与陌生观众从最终开头实际形成的观看兴趣分开判断", "editorial-policy.md"),
        (editorial, "不得用第 3 秒、第 5 秒或更晚的精彩内容倒推前 2 秒已有足够吸引力", "editorial-policy.md"),
        (editorial, "展示格式维持简洁列表", "editorial-policy.md"),
        (editorial, "自动回退至模式一候选流程", "editorial-policy.md"),
        (editorial, "序号不连续本身不构成异常", "editorial-policy.md"),
        (editorial, "两类候选进入同一个现有候选池", "editorial-policy.md"),
        (editorial, "回退候选展示时，先用一句话向用户说明指定表达的主要类型和观看意图", "editorial-policy.md"),
        (editorial, "简洁指出它对应了指定意图的哪一部分及与原表达的主要差异", "editorial-policy.md"),
        (editorial, "推荐理由要回应指定意图的匹配程度和候选不足", "editorial-policy.md"),
        (editorial, "方案标题直接标注一个主要开头类型", "editorial-policy.md"),
        (editorial, "不得循环回退", "editorial-policy.md"),
        (long_context, "唯一遵循 `references/editorial-policy.md`", "long-context-mode.md"),
        (selection, "每条从对应开头的完整连续语义单元开始", "clip-selection-policy.md"),
        (editorial, "不设固定公式、权重、评分、数量配额或最低候选数", "editorial-policy.md"),
        (selection, "不是必须找到或选择两个合格开头的配额", "clip-selection-policy.md"),
        (selection, "用户实际选择几个开头，分别生成几条独立完整成片", "clip-selection-policy.md"),
        (selection, "用户自主选择是未指定开头模式的交互关口", "clip-selection-policy.md"),
        (selection, "默认两条视频是产出目标", "clip-selection-policy.md"),
        (selection, "每条成片先完整覆盖信息池内全部有效卖点", "clip-selection-policy.md"),
        (selection, "整条视频连贯性优先，整块动态排列板块之间的顺序", "clip-selection-policy.md"),
        (selection, "保持观看动力与购买价值递进", "clip-selection-policy.md"),
        (selection, "不按板块价值高低机械排序", "clip-selection-policy.md"),
        (selection, "每条成片独立划分和编排内容板块", "clip-selection-policy.md"),
        (selection, "超过 90 秒时", "clip-selection-policy.md"),    ):
        if phrase not in text:
            raise ValueError(f"required active rule missing from {source}: {phrase}")
    if "原指定字幕、序号、句序原样保留为一项候选" in long_context:
        raise ValueError("retired long-context opening rule preserves an invalid specified combination")

    promotion = (SKILL_ROOT / "references/promotion-policy.md").read_text(encoding="utf-8")
    for phrase in (
        "按话术在完整上下文中实际帮助观众完成的任务分类",
        "不拼接不同顾客的问答，不混合不同商品或款式",
        "全量识别候选",
        "真正重复与仅主题相同",
        "最小完整组合",
        "促单专项终检",
        "不新增促单秒数上限、固定候选数量、固定类别数量",
    ):
        if phrase not in promotion:
            raise ValueError(f"required promotion rule missing: {phrase}")

    duration_surfaces = [(relative, SKILL_ROOT / relative) for relative in ACTIVE_SURFACES if not relative.startswith("tests/")]
    duration_surfaces.extend((relative, PLUGIN_ROOT / relative) for relative in PLUGIN_SURFACES)
    duration_surfaces.append(("docs/platform-adapter-interface.md", PLUGIN_ROOT / "docs/platform-adapter-interface.md"))
    for relative, path in duration_surfaces:
        if re.search(r"\b120\s*秒", path.read_text(encoding="utf-8")):
            raise ValueError(f"retired 120-second duration rule remains in {relative}")
    if "只有用户明确要求制作有效期明确的活动素材" in editorial or "且确认活动与发布时段仍有效，才对该任务例外" in editorial:
        raise ValueError("retired closing-promotion activity exception remains")


def assert_mirror() -> None:
    mirror = PLUGIN_ROOT / ".agents/skills/srt-clip-c2"
    if tracked_files(SKILL_ROOT) != tracked_files(mirror):
        raise ValueError("canonical Skill and .agents mirror differ")
    for relative in ("plugin.json", ".codex-plugin/plugin.json"):
        canonical = PLUGIN_ROOT / relative
        mirrored = PLUGIN_ROOT / ".agents" / relative
        if not canonical.is_file() or not mirrored.is_file() or canonical.read_bytes() != mirrored.read_bytes():
            raise ValueError(f"package metadata mirror is missing or differs: .agents/{relative}")


def assert_archive(archive: Path) -> None:
    with zipfile.ZipFile(archive) as zf:
        archived = {
            name.removeprefix("skills/srt-clip-c2/"): normalized_sha256(zf.read(name))
            for name in zf.namelist()
            if name.startswith("skills/srt-clip-c2/") and not name.endswith("/")
        }
    canonical = {name: normalized_sha256(data) for name, data in tracked_files(SKILL_ROOT).items()}
    if archived != canonical:
        missing = sorted(set(canonical) - set(archived))
        extra = sorted(set(archived) - set(canonical))
        changed = sorted(name for name in set(archived) & set(canonical) if archived[name] != canonical[name])
        raise ValueError(f"Skill ZIP content mismatch: missing={missing[:5]}, extra={extra[:5]}, changed={changed[:5]}")
    if any("history" in name.casefold() or name.lower().endswith(".zip") for name in archived):
        raise ValueError("Skill ZIP contains historical material or nested archives")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    checks = [
        ("semantic surfaces", assert_semantic_surfaces),
        ("historical cleanup", assert_no_historical_package_files),
        ("current tests", assert_current_test_contract),
        ("versions and generated files", assert_versions_and_generated_files),
        ("prohibited-term regression contract", assert_prohibited_term_contract),
        ("prohibited-term conflict cleanup", assert_release_conflict_residuals),
        ("canonical/mirror parity", assert_mirror),
    ]
    if args.archive:
        checks.append(("Skill ZIP", lambda: assert_archive(args.archive.resolve())))
    for label, check in checks:
        check()
        print(f"PASS {label}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

