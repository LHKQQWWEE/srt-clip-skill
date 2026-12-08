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
        self.assertIn("用户只是提供、引用或讨论一段文案，没有要求把它用作开头时，不算指定", self.editorial)
        for example in ("指定第 35—38 条为开头", "用这段话作为开头"):
            self.assertIn(example, self.editorial)
        self.assertIn("用户是否明确指定", self.entry)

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

    def test_specified_mode_skips_every_opening_quality_and_choice_step(self):
        for phrase in (
            "不搜索其他开头",
            "不筛选或比较候选",
            "不运行三问或其他开头质量评价",
            "不展示候选、不推荐，也不等待二次选择",
        ):
            self.assertIn(phrase, self.editorial)
        for phrase in (
            "候选搜索",
            "前2秒/前5秒审核",
            "三问",
            "其他质量评价",
            "AI推荐",
            "候选展示",
            "二次选择",
        ):
            self.assertIn(phrase, self.contract)
        self.assertIn("不再等待确认", self.selection)
        self.assertIn("不得在终检中补做三问、质量评分、候选竞争或推荐", self.final_check)

    def test_original_subtitle_location_and_lock_are_explicit(self):
        for phrase in (
            "原始序号",
            "连续序号区间",
            "多个明确序号",
            "字幕原话",
            "标点、空格或不影响定位的合理转写差异",
            "不得虚构序号",
            "不得转入模式一",
            "完整保留指定字幕",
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
        self.assertIn("同一套成片编排", self.entry)

    def test_counts_and_same_opening_multi_cut_boundary(self):
        self.assertIn("一个指定开头默认生成一条独立成片", self.selection)
        self.assertIn("每条保持该开头完全一致", self.selection)
        self.assertIn("不新建视频裂变机制", self.selection)
        self.assertIn("#54「我自己特别喜欢这个打底」", self.cases)
        self.assertIn("#572→#575", self.cases)

    def test_plugin_entries_route_both_modes(self):
        plugin = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        companion = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        prompt = plugin["extensions"]["com.openai"]["interface"]["defaultPrompt"]
        self.assertEqual(prompt, companion["interface"]["defaultPrompt"])
        for phrase in ("未指定开头", "已指定开头", "跳过候选搜索", "二次确认", "共用成片编排"):
            self.assertIn(phrase, prompt)


if __name__ == "__main__":
    unittest.main()
