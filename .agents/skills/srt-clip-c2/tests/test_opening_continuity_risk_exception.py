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
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.long_context = (ROOT / "references/long-context-mode.md").read_text(encoding="utf-8")
        cls.rubric = (ROOT / "tests/quality-rubric.md").read_text(encoding="utf-8")

    def test_repeated_source_jumps_raise_a_continuity_exception(self):
        for phrase in (
            "多处大跨度跳接、逆序跳转",
            "应提醒用户可能出现画面或语境跳脱",
            "进入正常的开头候选环节",
            "指定开头的字幕序号和内部顺序必须原样保留",
            "其他候选必须来自从完整目标商品素材中独立定位的原片段",
            "不得重排指定开头来制造低跳段候选",
            "仅有文本时说明画面连续性尚未验证",
        ):
            self.assertIn(phrase, self.editorial, f"missing editorial rule: {phrase}")
        self.assertIn("源序连续性", self.contract)
        self.assertIn("进入正常候选环节", self.entry, "compact entry must preserve the exception flow")
        self.assertIn("#81 → #66 → #159", self.cases)
        self.assertIn("将完整指定开头原样列为一项候选", self.cases)
        self.assertIn("独立搜索其他开头候选", self.cases)
        self.assertIn("推荐后等用户选择", self.cases)
        self.assertIn("先核对源序连续性", self.readme)
        self.assertIn("其他候选从完整目标商品素材独立搜索", self.readme)
        mny_case = self.cases.split("## MNY-02", 1)[0]
        self.assertIn("不得将 MNY-02 对照项冒充为 MNY-01 候选", mny_case)
        self.assertIn("禁止把 #81、#66、#159 改排", mny_case)
        self.assertIn("#66 → #81 → #159", mny_case)
        self.assertNotIn("#81 → #82 → #83", mny_case)

    def test_one_contiguous_user_specified_opening_stays_locked(self):
        for source in (self.editorial, self.contract):
            self.assertIn("单纯非连续编号本身不触发", source)
        self.assertIn("无上述风险时，定位成功后锁定原始指定内容并直接编排", self.contract)
        self.assertIn("does not cross an evident scene/product boundary", self.cases)

    def test_runtime_summaries_and_rubric_do_not_restore_blanket_candidate_exclusion(self):
        for source in (self.readme, self.long_context, self.rubric):
            self.assertIn("连续性风险", source)
            self.assertIn("候选", source)
        self.assertNotIn("只有未指定模式才在完整信息池后", self.readme)
        self.assertNotIn("指定模式不展示其他候选、不推荐、不要求二次选择", self.long_context)
        self.assertNotIn("指定开头模式若擅自运行上述审核", self.rubric)
        self.assertIn("出现多处大跨度跳接、逆序跳转或跨已知商品/场景边界等连续性风险时，必须进入正常候选流程", self.rubric)


if __name__ == "__main__":
    unittest.main()
