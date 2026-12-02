from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POLICY = (ROOT / "references" / "clip-selection-policy.md").read_text(encoding="utf-8")
CONTRACT = (ROOT / "references" / "runtime-contract.md").read_text(encoding="utf-8")
FINAL_CHECK = (ROOT / "references" / "final-check.md").read_text(encoding="utf-8")
EDITORIAL = (ROOT / "references" / "editorial-policy.md").read_text(encoding="utf-8")
CONSTITUTION = (ROOT / "references" / "ai-first-constitution.md").read_text(encoding="utf-8")
PROMOTION = (ROOT / "references" / "promotion-policy.md").read_text(encoding="utf-8")
QUALITY_RUBRIC = (ROOT / "tests" / "quality-rubric.md").read_text(encoding="utf-8")

def collect_qualified_candidates(candidates):
    # The internal candidate pool is uncapped and remains subject to quality gates.
    return list(candidates)


def render_clips(selected_openers, bodies, required_points):
    """Build independent cuts from automatically selected qualified openings."""
    clips = []
    for opener in selected_openers:
        body = bodies[opener["id"]]
        clips.append({
            "opening_id": opener["id"],
            "opening_text": opener["开头原话"],
            "cues": [opener, *body],
            "blocks": ["opening", *[item["block"] for item in body]],
        })
    for clip, opener in zip(clips, selected_openers):
        if clip["cues"][0]["id"] != opener["id"] or clip["cues"][0]["开头原话"] != opener["开头原话"]:
            raise AssertionError("成片未从对应自动筛选开头开始")
        if not required_points.issubset({point for item in clip["cues"] for point in item.get("points", set())}):
            raise AssertionError("单条成片未覆盖全部有效卖点")
    return clips


def read_text(relative):
    return (ROOT / "references" / relative).read_text(encoding="utf-8")


class OpeningCandidateQuantityTests(unittest.TestCase):
    def test_policy_keeps_internal_candidate_search_uncapped_and_quality_gated(self):
        self.assertIn("识别全部真实、完整且彼此实质不同的开头候选", POLICY)
        self.assertIn("候选识别不设数量上限", POLICY)
        self.assertIn("彼此实质不同", POLICY)
        self.assertIn("同一开头的轻微改写或实质相同表达不得包装成多个候选", POLICY)
        self.assertIn("默认自动选择两条", POLICY)
        self.assertIn("只生成实际通过质量门槛的数量", POLICY)
        self.assertIn("不凑数", POLICY)
        self.assertIn("默认自动筛选两个", FINAL_CHECK)
        self.assertIn("默认自动选择两个", CONSTITUTION)
        self.assertIn("自动选择两条综合吸引力", EDITORIAL)

    def test_all_qualified_candidate_count_cases(self):
        for count in (0, 1, 3, 5, 10):
            with self.subTest(candidate_count=count):
                candidates = [
                    {
                        "id": index,
                        "方案名称": f"方案 {index + 1}",
                        "开头原话": f"合格且互不重复的原话 {index + 1}",
                        "原始 SRT 序号": str(index + 1),
                        "预估时长": "3 秒",
                        "quality_pass": True,
                    }
                    for index in range(count)
                ]
                qualified = [candidate for candidate in candidates if candidate["quality_pass"]]
                collected = collect_qualified_candidates(qualified)
                self.assertEqual(len(collected), count)
                self.assertEqual([item["id"] for item in collected], list(range(count)))

    def test_opening_selection_is_qualitative_and_prefers_an_alternate_entry_without_a_quota(self):
        self.assertIn("选择依赖整体语义判断，不使用固定权重或评分", POLICY)
        self.assertIn("第二条开头优先考虑不同的观看入口", EDITORIAL)
        self.assertIn("不强制选择不同类型", EDITORIAL)
        self.assertIn("不得为了形式差异放弃质量更高的候选", EDITORIAL)

    def test_roles_promotion_and_quality_rubric_follow_automatically_selected_openings(self):
        self.assertIn("依据每条自动筛选开头分别编排成片", CONTRACT)
        self.assertIn("当前成片对应的自动选定开头", PROMOTION)
        self.assertIn("每条实际生成成片均从对应自动选定开头开始", PROMOTION)
        self.assertIn("默认自动选择两个质量合格且各自可支撑独立完整成片的开头", QUALITY_RUBRIC)
        self.assertIn("候选不足时凑数、降低门槛", QUALITY_RUBRIC)
        self.assertIn("等待用户选开头", QUALITY_RUBRIC)
        self.assertIn("开头候选自动质量筛选与观看入口偏好", QUALITY_RUBRIC)
        self.assertNotIn("四字段候选选择流程", QUALITY_RUBRIC)
        self.assertIn("每个实际选定的开头分别生成一条独立完整成片", POLICY)
        self.assertIn("每个实际选定的开头分别生成一条独立完整成片", CONTRACT)
        retired_display_rule = "".join(chr(value) for value in [20505, 36873, 23383, 27573, 36229, 20986, 26041, 26696, 21517, 31216])
        retired_opening_cap = "".join(chr(value) for value in [29992, 25143, 19968, 27425, 36873, 25321, 36229, 36807, 19977, 20010])
        self.assertNotIn(retired_display_rule, QUALITY_RUBRIC)
        self.assertNotIn(retired_opening_cap, QUALITY_RUBRIC)

    def test_each_auto_selected_opening_starts_an_independent_cut_with_full_coverage(self):
        openers = [
            {"id": "A", "开头原话": "这件上身特别利落", "points": {"fit"}},
            {"id": "B", "开头原话": "这块面料很有垂感", "points": {"fabric"}},
        ]
        bodies = {
            "A": [
                {"id": "A2", "block": "fit-proof", "points": {"fit-proof"}},
                {"id": "A3", "block": "fabric", "points": {"fabric"}},
                {"id": "A4", "block": "fabric-proof", "points": {"fabric-proof"}},
            ],
            "B": [
                {"id": "B2", "block": "fabric-proof", "points": {"fabric-proof"}},
                {"id": "B3", "block": "fit", "points": {"fit"}},
                {"id": "B4", "block": "fit-proof", "points": {"fit-proof"}},
            ],
        }
        required = {"fit", "fit-proof", "fabric", "fabric-proof"}
        clips = render_clips(openers, bodies, required)
        self.assertEqual(len(clips), len(openers))
        for clip, opener in zip(clips, openers):
            self.assertEqual(clip["cues"][0]["id"], opener["id"])
            self.assertEqual(clip["cues"][0]["开头原话"], opener["开头原话"])
            self.assertEqual({point for cue in clip["cues"] for point in cue.get("points", set())}, required)
        self.assertNotEqual(clips[0]["blocks"], clips[1]["blocks"])

    def test_internal_opening_rules_and_open_hook_criteria_remain(self):
        self.assertIn("开放式观看动力优先级", EDITORIAL)
        self.assertIn("前 2 秒", EDITORIAL)
        self.assertIn("前 5 秒", EDITORIAL)
        self.assertIn("候选池纳入其中全部合格候选", EDITORIAL)

    def test_automatically_selects_two_complete_quality_passed_openings(self):
        self.assertIn("默认自动选择两条", POLICY, "default must select two openers automatically")
        self.assertIn("完整、独立成立", EDITORIAL, "openers must stand alone")
        self.assertIn("综合吸引力最强", EDITORIAL, "selection must prioritize overall attraction")
        self.assertIn("候选识别不设数量上限", POLICY, "candidate search must stay uncapped")
        self.assertIn("只有一个合格开头", POLICY, "one qualified opener must remain a valid result")
        self.assertIn("不得为了完成两条而凑数", POLICY, "do not lower quality to fill a second cut")
        self.assertNotIn("每个候选只显示四项", POLICY, "user-facing candidate display is retired")
        self.assertNotIn("等待用户从完整候选中选择", POLICY, "the opener-selection pause is retired")

    def test_distinct_viewing_entries_are_preferred_without_type_quota(self):
        self.assertIn("优先考虑不同的观看入口", EDITORIAL, "prefer two distinct viewing entrances")
        self.assertIn("不强制选择不同类型", EDITORIAL, "do not enforce opening types")
        self.assertIn("不得为了形式差异", EDITORIAL, "type diversity cannot lower quality")

    def test_whole_video_flow_precedes_mechanical_section_value_order(self):
        self.assertIn("整条视频连贯性优先", POLICY, "continuity must lead section ordering")
        self.assertIn("保持观看动力与购买价值递进", POLICY, "maintain viewing momentum and purchase progression")
        self.assertIn("不按板块价值高低机械排序", POLICY, "do not rank boards mechanically by value")
        self.assertIn("相邻板块", POLICY, "ordering must consider adjacent-board transitions")

    def test_each_selected_opening_starts_an_independent_complete_cut(self):
        self.assertIn("每个实际选定的开头分别生成一条独立完整成片", POLICY, "each actually selected opener must create a separate cut")
        self.assertIn("每条成片都必须从对应开头开始", POLICY, "each cut must start at its own opening")
        self.assertIn("不能只是替换开头", POLICY, "body selection must be independent")
        self.assertIn("独立覆盖全部有效卖点", POLICY, "each cut must cover all valid selling points")
        self.assertIn("促单仍置于最后", POLICY, "promotion must remain last")

    def test_opening_selection_keeps_one_ai_pass_and_one_final_review(self):
        constitution = read_text("ai-first-constitution.md")
        self.assertIn("同一 AI", constitution, "retain the single-AI boundary")
        self.assertIn("一次语义分析和一次终检", constitution, "retain one analysis and one final review")
        self.assertNotIn("开头选择是对话中" + "必要", constitution, "the opener is no longer a user decision gate")


if __name__ == "__main__":
    unittest.main()
