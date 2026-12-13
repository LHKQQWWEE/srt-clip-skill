from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class OpeningMomentumPolicyTests(unittest.TestCase):
    def setUp(self):
        self.editorial = (ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
        self.contract = (ROOT / "references/runtime-contract.md").read_text(encoding="utf-8")
        self.final_check = (ROOT / "references/final-check.md").read_text(encoding="utf-8")
        self.cases = (ROOT / "tests/opening-momentum-regression-cases.md").read_text(encoding="utf-8")

    def test_only_current_three_questions_are_authoritative_and_ordered(self):
        questions = (
            "**凭什么停下来？**",
            "**凭什么继续看？**",
            "**开头能否独立成立，并自然开启整条种草视频？**",
        )
        positions = [self.editorial.index(q) for q in questions]
        self.assertEqual(positions, sorted(positions))
        self.assertTrue(all(self.editorial.count(q) == 1 for q in questions))
        self.assertIn("以下三问是唯一有效的开头质量审核标准", self.editorial)
        for retired in ("信息缺口是否清楚？", "悬念多久揭晓合适？", "遮住封面和标题后，能否独立留住观众？"):
            self.assertNotIn(retired, self.editorial + self.contract + self.final_check)

    def test_full_discovery_is_separate_from_choice_value_and_buying_value(self):
        self.assertIn("全量识别潜在钩子", self.editorial)
        self.assertIn("具有购买价值不自动具有开头价值", self.editorial)
        self.assertIn("潜在钩子全量识别、三问审核、候选竞争和最终展示是不同环节", self.editorial)
        self.assertIn("最终只展示仍具备实际选择价值", self.editorial)
        self.assertIn("有独立选择价值的未通过或待核候选可以展示", self.editorial)
        self.assertIn("不设固定公式、权重、评分、数量配额或最低候选数", self.editorial)

    def test_minimum_sufficient_core_hook_and_real_continuation(self):
        self.assertIn("核心钩子与后续承接", self.editorial)
        self.assertIn("一句完整原话已经建立真实观看兴趣时，可以单句成立", self.editorial)
        self.assertIn("没有固定句数、字幕条数、字数、秒数上限", self.editorial)
        self.assertIn("决定性来源、条件、限制或必要语义属于不可拆分的完整开头单元", self.editorial)
        self.assertIn("审核阶段只核最小必要承接，不提前编排完整成片", self.editorial)

    def test_front_two_seconds_is_based_on_actual_planned_playback(self):
        self.assertIn("前 2 秒和第一、第二句话的吸引力及其连续关系是停留判断的核心", self.editorial)
        self.assertIn("不得用第 3 秒、第 5 秒或更晚的精彩内容倒推前 2 秒已有足够吸引力", self.editorial)
        self.assertIn("前 5 秒及完整开头单元用于判断连续观看动力", self.editorial)
        self.assertIn("前 2 秒约对应原始累计 3 秒", self.editorial)
        self.assertIn("前 5 秒约对应原始累计 7.5 秒", self.editorial)
        self.assertIn("这些是观看动力参照，不是机械剪辑点、准入秒数或最长时长", self.editorial)
        self.assertIn("悬念只是可能方法，不是必要条件", self.editorial)

    def test_context_independence_connection_words_and_visual_pending(self):
        self.assertIn("不能把被剪掉的直播前文当作观众已知信息", self.editorial)
        self.assertIn("只用于发现可能的语境依赖，不设连接词禁词库", self.editorial)
        self.assertIn("若最小必要上下文无法用真实原话或实际可用画面自然补足，排除该开头", self.editorial)
        self.assertIn("决定性音画条件标为待核", self.editorial)
        self.assertIn("待核不是通过，也不是自动淘汰", self.editorial)

    def test_open_entry_angles_are_examples_not_a_closed_taxonomy(self):
        for phrase in (
            "故事回望",
            "身份认同",
            "上身/使用效果",
            "省时省力",
            "认知重构",
            "角度可重叠、可自拟",
            "不构成封闭分类",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.editorial)

    def test_candidate_title_shows_an_open_type_label(self):
        combined = self.editorial + self.contract + self.final_check
        for phrase in (
            "方案标题直接标注一个主要开头类型",
            "必要时加一个次要类型",
            "类型名称根据完整语义及主要观看动力开放判断",
            "类型不新增评分或第四问",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, combined)

    def test_three_questions_keep_their_distinct_boundaries(self):
        for phrase in (
            "自我代入只是可能的兴趣来源之一，不是通过条件",
            "不要求另起一个钩子或制造悬念",
            "不等于第一句话必须点名商品、讲完卖点或完成推销",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.editorial)

    def test_a_restricted_candidate_choice_does_not_become_a_long_term_preference(self):
        combined = self.editorial + self.contract + self.final_check
        self.assertIn("仅记录为本轮选择", combined)
        self.assertIn("不得据此推断长期喜好", combined)
        self.assertIn("缩窄后续全量搜索", combined)

    def test_current_policy_does_not_retain_a_one_off_change_note(self):
        self.assertNotIn("本次只更新开头模块", self.editorial)

    def test_product_interest_is_distinct_from_source_attribution(self):
        self.assertIn("原始语境中的商品身份归属，与陌生观众从最终开头实际形成的观看兴趣分开判断", self.editorial)
        self.assertIn("目标商品名称不必出现在开头", self.editorial)
        self.assertIn("#451–454", self.editorial)
        self.assertIn("#446–449", self.editorial)
        self.assertIn("不能自动判为裤子优秀钩子", self.editorial)
        self.assertIn("不得为缩短而删掉必要条件", self.editorial)

    def test_all_regression_scenarios_and_frozen_runtime_boundary(self):
        rows = [line for line in self.cases.splitlines() if line.startswith("| ") and line[2:4].isdigit()]
        self.assertEqual(len(rows), 39)
        for number in range(1, 40):
            self.assertIn(f"| {number:02d} |", self.cases)
        self.assertIn("不代表实际平台留存、观看时长或成交效果", self.cases)
        self.assertIn("不增加 Agent、语义轮次、日常工具或运行关口", self.editorial)

    def test_final_check_covers_display_decisions_and_no_later_hook_rescue(self):
        self.assertIn("全量识别潜在钩子", self.final_check)
        self.assertIn("只展示仍具备实际选择价值的候选", self.final_check)
        self.assertIn("前 2 秒实际吸引力", self.final_check)
        self.assertIn("前 5 秒的持续观看动力", self.final_check)
        self.assertIn("后段精彩内容反向证明前 2 秒", self.final_check)
        self.assertIn("不硬截", self.final_check)


if __name__ == "__main__":
    unittest.main()

