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

    def test_repeated_source_jumps_raise_a_continuity_exception(self):
        for phrase in (
            "多处大跨度或逆序跳转",
            "应提醒用户可能出现画面或语境跳脱",
            "进入正常的开头候选环节",
            "指定开头的字幕序号和内部顺序必须原样保留",
            "其他候选必须来自从完整目标商品素材中独立定位的原片段",
            "不得重排指定开头来制造低跳段候选",
            "仅有文本时说明画面连续性尚未验证",
        ):
            self.assertIn(phrase, self.editorial, f"missing editorial rule: {phrase}")
        self.assertIn("源序号连续性", self.contract)
        self.assertIn("进入正常候选环节", self.entry, "compact entry must preserve the exception flow")
        self.assertIn("#81 → #66 → #159", self.cases)
        self.assertIn("将完整指定开头原样列为一项候选", self.cases)
        self.assertIn("独立搜索其他开头候选", self.cases)
        self.assertIn("推荐后等用户选择", self.cases)
        mny_case = self.cases.split("## MNY-02", 1)[0]
        self.assertIn("不得将 MNY-02 对照项冒充为 MNY-01 候选", mny_case)
        self.assertIn("禁止把 #81、#66、#159 改排", mny_case)
        self.assertIn("#66 → #81 → #159", mny_case)
        self.assertNotIn("#81 → #82 → #83", mny_case)

    def test_one_contiguous_user_specified_opening_stays_locked(self):
        for source in (self.editorial, self.contract):
            self.assertIn("单纯非连续编号本身不触发", source)
        self.assertIn("若未触发例外，指定内容直接锁定", self.contract)
        self.assertIn("does not cross an evident scene/product boundary", self.cases)


if __name__ == "__main__":
    unittest.main()
