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
            "提示可能出现的画面或语境跳脱",
            "给出候选和明确建议",
            "原指定版本也保留为候选",
            "仅有文本时说明这是根据来源段落推断的风险",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("源序号连续性", self.contract)
        self.assertIn("连续性风险例外", self.entry)
        self.assertIn("#81 → #66 → #159", self.cases)
        self.assertIn("first jumps backward, then makes a large forward jump", self.cases)
        self.assertIn("recommend exploring the #66 question as the anchor", self.cases)
        mny_case = self.cases.split("## MNY-02", 1)[0]
        self.assertIn("must not be offered as an MNY-01 alternative", mny_case)
        self.assertNotIn("#81 → #82 → #83", mny_case)

    def test_one_contiguous_user_specified_opening_stays_locked(self):
        for source in (self.editorial, self.contract):
            self.assertIn("单纯非连续编号本身不触发", source)
        self.assertIn("若未触发例外，指定内容直接锁定", self.contract)
        self.assertIn("does not cross an evident scene/product boundary", self.cases)


if __name__ == "__main__":
    unittest.main()
