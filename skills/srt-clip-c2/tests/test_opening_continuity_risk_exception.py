from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class OpeningContinuityRiskExceptionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.editorial = (ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
        cls.contract = (ROOT / "references/runtime-contract.md").read_text(encoding="utf-8")
        cls.entry = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.cases = (ROOT / "tests/opening-continuity-risk-regression-cases.md").read_text(encoding="utf-8")
        cls.rubric = (ROOT / "tests/quality-rubric.md").read_text(encoding="utf-8")

    def test_semantic_damage_triggers_fallback_but_sequence_gaps_alone_do_not(self):
        self.assertIn("字幕顺序或跳段导致语义断裂", self.editorial)
        self.assertIn("序号不连续本身不构成异常", self.editorial)
        self.assertIn("不用跨度或序号距离替代判断", self.editorial)
        self.assertIn("正常序号不连续", self.contract)
        self.assertIn("正常跳号却回退", self.rubric)

    def test_fallback_does_not_preserve_the_unusable_combo_as_a_candidate(self):
        self.assertIn("不作为候选重新引入", self.editorial)
        self.assertNotIn("指定序列完整原样保留为一项候选", self.rubric)
        self.assertIn("指定组合，不作为候选重新引入", self.editorial)

    def test_reuse_existing_candidate_flow_and_opening_quality_rules(self):
        for source in (self.editorial, self.contract):
            self.assertIn("三问", source)
            self.assertIn("类型", source)
            self.assertIn("用户自主选择", source)
        self.assertIn("三问", self.editorial)
        self.assertIn("序号", self.cases)


if __name__ == "__main__":
    unittest.main()
