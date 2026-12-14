from __future__ import annotations

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EDITORIAL = (ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
HIGHLIGHTS = (ROOT / "references/highlight-selection.md").read_text(encoding="utf-8")
FINAL = (ROOT / "references/final-check.md").read_text(encoding="utf-8")
CLIP = (ROOT / "references/clip-selection-policy.md").read_text(encoding="utf-8")
PROMOTION = (ROOT / "references/promotion-policy.md").read_text(encoding="utf-8")
CASES = (ROOT / "tests/board-internal-expression-cases.md").read_text(encoding="utf-8")
GOLD = (ROOT / "tests/repetition-semantic-cases.md").read_text(encoding="utf-8")


class BoardInternalExpressionPolicyTests(unittest.TestCase):
    def test_internal_momentum_is_integrated_into_existing_board_composition(self) -> None:
        self.assertIn("同一动态判断也作用于每个板块内部", EDITORIAL)
        self.assertIn("自然承接前后板块", EDITORIAL)
        self.assertIn("不是固定结构、必填项、顺序或分类模板", EDITORIAL)

    def test_internal_momentum_does_not_require_every_cue_to_be_emotional(self) -> None:
        self.assertIn("不要求每条字幕同时具备情绪价值和购买价值", EDITORIAL)
        self.assertIn("即使情绪平淡", EDITORIAL)

    def test_full_expression_combinations_compete_only_after_coverage_check(self) -> None:
        self.assertIn("完整的原话组合或语义单元", EDITORIAL)
        self.assertIn("购买价值及必要支持等价完整", EDITORIAL)
        self.assertIn("必要证据、适用条件、限制、因果关系和语义承接", HIGHLIGHTS)

    def test_shared_conclusion_does_not_erase_independent_information(self) -> None:
        self.assertIn("不因多个片段支持同一结论，就把各自的独立信息、证据或体验判作重复", EDITORIAL)
        self.assertIn("不同购买理由", HIGHLIGHTS)

    def test_selection_is_qualitative_without_shortest_or_scoring_rule(self) -> None:
        self.assertIn("不采用固定权重、评分公式、字幕数量、字数或时长排序", EDITORIAL)
        self.assertIn("较短组合不必然优于较长组合", HIGHLIGHTS)
        self.assertNotIn("信息密度评分", EDITORIAL + HIGHLIGHTS)

    def test_minimum_sufficient_is_not_all_process_or_minimum_cue_count(self) -> None:
        for text in (EDITORIAL, HIGHLIGHTS):
            self.assertIn("完整表达一个购买理由不等于保留主播讲解该理由的全部过程", text)
        self.assertIn("不追求最少字幕、最短时长", HIGHLIGHTS)

    def test_flat_necessary_facts_and_long_independent_stories_are_protected(self) -> None:
        self.assertIn("承担独立有效卖点、必要证据、事实说明、适配条件、限制、顾虑回应或必要承接", EDITORIAL)
        self.assertIn("较长故事、体验、解释、情绪表达或证据若有独立价值仍可保留", EDITORIAL)
        self.assertIn("平淡但不可替代的事实、条件、限制、证据和顾虑回应必须保留", HIGHLIGHTS)

    def test_risk_context_does_not_create_defensive_deletion_or_claim_exception(self) -> None:
        self.assertIn("不因负面词语或风险提示自动删除", EDITORIAL)
        self.assertIn("不得包装真实缺陷", EDITORIAL)
        self.assertIn("不得掩盖真实缺陷", HIGHLIGHTS)
        self.assertIn("global-rules.md", EDITORIAL + HIGHLIGHTS)

    def test_existing_duration_and_promotion_authorities_remain_unchanged(self) -> None:
        self.assertIn("100 秒是可接受参考而非硬上限", HIGHLIGHTS)
        self.assertIn("全片统一按 1.5 倍速", HIGHLIGHTS)
        self.assertIn("promotion-policy.md", FINAL)
        self.assertIn("促单仍按 `references/promotion-policy.md`", FINAL)
        self.assertIn("是两个不同层面的判断", HIGHLIGHTS)

    def test_same_single_final_check_covers_internal_expression_and_context(self) -> None:
        self.assertIn("同一购买理由的原话组合是否完整自然", FINAL)
        self.assertIn("没有进一步压缩空间而判失败", FINAL)
        self.assertEqual(FINAL.count("13. **全片与板块内部观看动力、表达效率**"), 1)

    def test_customer_conditions_and_source_sentence_integrity_are_preserved(self) -> None:
        self.assertIn("不同顾客问答", CASES)
        self.assertIn("原始序号、原话、单条时长及播放顺序一致", CASES)
        self.assertIn("不改写、不补词、不截取句内片段", HIGHLIGHTS)

    def test_existing_pants_golden_case_keeps_all_three_cues(self) -> None:
        self.assertTrue("裤 499–502" in GOLD and "保留 499、501–502，删除 500" in GOLD, "existing pants golden expectation changed")

    def test_cases_cover_all_requested_semantic_boundaries(self) -> None:
        self.assertGreaterEqual(CASES.count("\n"), 25)
        for phrase in ("样衣与大货边界", "风险词语与正式边界", "长文本后段独有信息", "无音画和用户数据", "多开头独立成片"):
            self.assertIn(phrase, CASES)


if __name__ == "__main__":
    unittest.main()

