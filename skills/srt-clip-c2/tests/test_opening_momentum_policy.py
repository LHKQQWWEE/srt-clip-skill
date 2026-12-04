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

    def test_front_two_seconds_and_first_two_sentences_are_priority_without_gatekeeping(self):
        self.assertIn("前 2 秒实际观看吸引力是开头候选比较和推荐中的核心优先判断维度", self.editorial)
        self.assertIn("第一句话不必独立完成全部任务", self.editorial)
        self.assertIn("SRT 字幕行不等于完整自然语句", self.editorial)
        self.assertIn("不是独立候选准入门槛、硬性通过条件或硬剪辑点", self.editorial)
        self.assertIn("前 2 秒较弱、未全部通过三问或有待核事项，也必须展示", self.editorial)
        self.assertIn("不得仅凭后半段精彩来证明前 2 秒已有吸引力", self.editorial)

    def test_front_five_seconds_continuity_allows_non_suspense_and_fast_reveal(self):
        self.assertIn("前 5 秒及完整开头单元重点判断观众为什么继续看", self.editorial)
        self.assertIn("悬念、信息缺口、提问和反常识表达只是可能的吸引方式，不是所有优秀开头的必要条件", self.editorial)
        self.assertIn("直接交付答案或商品价值本身不构成开头质量失败", self.editorial)
        self.assertIn("悬念较快揭晓就判定失败", self.editorial)
        self.assertIn("悬念型、情绪型、反差型、审美型、体验型及其他开头公平竞争", self.editorial)

    def test_speed_reference_uses_final_sequence_and_never_claims_word_level_precision(self):
        self.assertIn("前 2 秒约对应原始素材累计 3 秒", self.editorial)
        self.assertIn("前 5 秒约对应原始素材累计 7.5 秒", self.editorial)
        self.assertIn("按最终顺序播放", self.editorial)
        self.assertIn("不得伪称已精确核验某句话在第 2 秒播放到哪个字", self.editorial)

    def test_viewer_emotion_is_not_inferred_from_seller_intensity(self):
        self.assertIn("不以主播说话激动、夸赞强烈、情绪高昂或感叹词数量直接推定观看价值", self.editorial)
        self.assertIn("平静、自然、具体且触发实际需求或购买兴趣的表达同样可能胜出", self.editorial)
        self.assertIn("不设置固定情绪曲线、高潮、反转或情绪强度", self.editorial)

    def test_all_eighteen_behavior_scenarios_are_covered_without_extra_workflow(self):
        rows = [line for line in self.cases.splitlines() if line.startswith("| ") and line[2:4].isdigit()]
        self.assertEqual(len(rows), 18)
        for number in range(1, 19):
            self.assertIn(f"| {number:02d} |", self.cases)
        self.assertIn("真实平台效果证明", self.cases)
        self.assertIn("不增加轮次、Agent、工具或运行关口", self.editorial)

    def test_final_check_checks_new_rules_without_creating_a_cut_point(self):
        self.assertIn("前 2 秒实际吸引力", self.final_check)
        self.assertIn("前 5 秒的持续观看动力", self.final_check)
        self.assertIn("不硬截", self.final_check)
        self.assertIn("悬念型或非悬念型设固定优先级", self.final_check)


if __name__ == "__main__":
    unittest.main()
