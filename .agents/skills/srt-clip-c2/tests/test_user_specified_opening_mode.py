from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = next(parent for parent in ROOT.parents if (parent / "plugin.json").is_file())


class UserSpecifiedOpeningModeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.editorial = (ROOT / "references/editorial-policy.md").read_text(encoding="utf-8")
        cls.selection = (ROOT / "references/clip-selection-policy.md").read_text(encoding="utf-8")
        cls.contract = (ROOT / "references/runtime-contract.md").read_text(encoding="utf-8")
        cls.final_check = (ROOT / "references/final-check.md").read_text(encoding="utf-8")
        cls.entry = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.cases = (ROOT / "tests/user-specified-opening-mode-regression-cases.md").read_text(encoding="utf-8")

    def test_explicit_intent_routes_without_a_mode_menu(self):
        self.assertIn("不展示模式菜单", self.editorial)
        self.assertIn("根据用户明示意图和输入结构自动确定模式", self.editorial)
        self.assertIn("视为已指定开头，即使没有写“作为开头”", self.editorial)
        self.assertIn("只有商品名和 SRT、没有单独提供口播文案", self.editorial)
        for example in ("指定第 35—38 条为开头", "用这段话作为开头"):
            self.assertIn(example, self.editorial)
        self.assertIn("按用户意图识别模式", self.entry)

    def test_follow_up_reference_resolves_the_prior_user_supplied_opening(self):
        for source in (self.editorial, self.contract, self.entry, self.cases):
            self.assertIn("按我发的开头", source)
        self.assertIn("唯一对应的用户口播", self.editorial)
        self.assertIn("只询问必要指代信息并暂停，不转入模式一", self.editorial)
        self.assertIn("#81–92、#95–96", self.cases)
        self.assertIn("不纳入额外字幕 #93–94", self.cases)

    def test_inferred_opening_has_explicit_exclusions_and_ambiguity_handling(self):
        for phrase in ("标注为参考、核对、改写或正文内容", "用户明确要求 AI 选择开头", "多个匹配来源或起止边界无法可靠判断", "不得转入模式一展示候选"):
            self.assertIn(phrase, self.editorial)
        self.assertIn("唯一连续字幕段", self.editorial)
        self.assertIn("只询问解决定位歧义所需的信息并暂停成片", self.contract)

    def test_unspecified_mode_preserves_the_existing_choice_process(self):
        for source in (self.editorial, self.selection, self.contract):
            self.assertIn("模式一", source)
        for phrase in (
            "完整沿用既有流程",
            "唯一三问",
            "只推荐一个",
            "等待用户选择",
            "最终由用户选择",
        ):
            self.assertTrue(any(phrase in source for source in (self.editorial, self.selection, self.contract)))

    def test_specified_mode_skips_quality_and_choice_only_without_continuity_risk(self):
        mode_two = self.editorial.split("**模式二：用户已指定开头。**", 1)[1].split("**连续性风险例外：**", 1)[0]
        self.assertIn("未触发下节连续性风险例外时", mode_two)
        for phrase in (
            "不搜索其他开头",
            "不筛选或比较候选",
            "不运行三问或其他开头质量评价",
            "不展示候选、不推荐，也不等待二次选择",
        ):
            self.assertIn(phrase, mode_two)
        self.assertIn("未出现多处大跨度跳接、逆序跳转或跨已知商品/场景边界时", self.contract)
        self.assertIn("出现上述风险时", self.contract)
        self.assertIn("不运行三问或其他开头质量评价", self.editorial)
        self.assertIn("锁定指定内容并直接编排", self.selection)
        self.assertIn("无风险的指定模式不做开头质量判断，直接锁定", self.final_check)

    def test_continuity_risk_enters_candidates_without_reordering_the_specified_opening(self):
        for source in (self.editorial, self.selection, self.contract, self.final_check):
            self.assertIn("其他候选", source)
        self.assertIn("暂停直接成片，进入正常的开头候选环节", self.editorial)
        self.assertIn("指定开头的字幕序号和内部顺序必须原样保留", self.editorial)
        self.assertIn("不得重排指定开头来制造低跳段候选", self.editorial)
        self.assertIn("原指定版必须作为一个候选原样呈现", self.contract)
        self.assertIn("OM-11", self.cases)

    def test_original_subtitle_location_and_lock_are_explicit(self):
        for phrase in (
            "原始序号",
            "连续序号区间",
            "多个明确序号",
            "字幕原话",
            "标点、空格或不影响定位的合理转写差异",
            "不得虚构序号",
            "不得转入模式一",
            "完整保留用户最终选定的字幕",
            "用户给出的内部顺序",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("不回退模式一", self.contract)

    def test_existing_product_compliance_and_compiler_rules_remain_shared(self):
        for source in (self.editorial, self.selection, self.contract):
            self.assertIn("商品归属", source)
            self.assertIn("合规", source)
        for phrase in (
            "两种模式共用",
            "主体动态编排",
            "购买价值递进",
            "促单",
            "固定五部分交付",
        ):
            self.assertIn(phrase, self.selection + self.contract)
        self.assertIn("锁原序编排", self.entry)

    def test_counts_and_same_opening_multi_cut_boundary(self):
        self.assertIn("一个指定开头默认生成一条独立成片", self.selection)
        self.assertIn("每条保持该开头完全一致", self.selection)
        self.assertIn("不新建视频裂变机制", self.selection)
        self.assertIn("#54「我自己特别喜欢这个打底」", self.cases)
        self.assertIn("#572→#575", self.cases)

    def test_product_followed_by_unique_standalone_copy_routes_to_specified_mode(self):
        self.assertIn("OM-10", self.cases)
        self.assertIn("唯一连续字幕段", self.editorial)
        self.assertIn("未标注为参考、核对、改写或正文内容", self.editorial)

    def test_plugin_entries_route_both_modes(self):
        plugin = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        companion = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        prompt = plugin["extensions"]["com.openai"]["interface"]["defaultPrompt"]
        self.assertEqual(prompt, companion["interface"]["defaultPrompt"])
        for phrase in ("未指定开头", "已指定开头", "无连续性风险时", "跳过候选", "跨已知商品/场景边界", "进候选", "共用成片编排"):
            self.assertIn(phrase, prompt)


if __name__ == "__main__":
    unittest.main()

