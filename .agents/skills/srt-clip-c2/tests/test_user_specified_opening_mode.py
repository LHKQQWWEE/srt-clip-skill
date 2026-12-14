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
        cls.long_context = (ROOT / "references/long-context-mode.md").read_text(encoding="utf-8")
        cls.cases = (ROOT / "tests/user-specified-opening-mode-regression-cases.md").read_text(encoding="utf-8")

    def test_explicit_intent_routes_without_a_mode_menu(self):
        self.assertIn("不展示模式菜单", self.editorial)
        self.assertIn("根据用户明示意图和输入结构自动确定模式", self.editorial)
        self.assertIn("即使之后发现原字幕无法可靠匹配", self.editorial)
        self.assertIn("只有商品名和 SRT、没有单独提供口播文案", self.editorial)
        for example in ("指定第 35—38 条为开头", "用这段话作为开头"):
            self.assertIn(example, self.editorial)
        self.assertIn("按用户意图识别模式", self.entry)

    def test_follow_up_reference_and_ambiguous_reference_are_distinguished(self):
        self.assertIn("按我发的开头", self.editorial)
        self.assertIn("唯一对应的用户口播", self.editorial)
        self.assertIn("才询问必要的指代信息", self.editorial)

    def test_valid_specified_opening_is_locked_without_quality_review(self):
        for phrase in (
            "直接锁定并进入共用成片编排",
            "跳过开头候选搜索、三问审核、AI 推荐和二次选择",
            "此有效性检查不评价开头强弱",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("有效时直接锁定，跳过候选、三问和二次选择", self.selection)
        self.assertNotIn("未出现多处大跨度跳接", self.contract)

    def test_substantive_failure_falls_back_once_and_benign_gaps_do_not(self):
        for phrase in (
            "指定开头异常与自动回退",
            "自动回退至模式一候选流程",
            "序号不连续本身不构成异常",
            "不询问是否回退",
            "不得循环回退",
            "基础文件无法读取/解析",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("实质异常且基础输入仍可用时，简洁说明原因并一次性自动回退", self.selection)
        self.assertIn("简述原因并自动回退一次", self.final_check)

    def test_fallback_uses_one_pool_and_full_product_range(self):
        for phrase in (
            "开放式识别其主要开头类型",
            "核心情绪/观看动力",
            "陌生观众停留及继续观看的理由",
            "目标商品完整有效字幕范围内",
            "两类候选进入同一个现有候选池",
            "指定组合，不作为候选重新引入",
            "不重新解析已读字幕",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("统一竞争、去重、三问和推荐", self.selection)

    def test_fallback_explains_intent_similarity_and_difference(self):
        for phrase in (
            "回退候选展示时，先用一句话向用户说明指定表达的主要类型和观看意图",
            "简洁指出它对应了指定意图的哪一部分及与原表达的主要差异",
            "若没有合格的相近候选，明确说明",
            "推荐理由要回应指定意图的匹配程度和候选不足",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("回退时简述指定表达类型与意图", self.entry)

    def test_long_context_defers_opening_rules_to_the_authoritative_policy(self):
        self.assertIn("指定开头模式、连续性判断、来源匹配、异常回退", self.long_context)
        self.assertIn("唯一遵循 `references/editorial-policy.md`", self.long_context)
        self.assertNotIn("原指定字幕、序号、句序原样保留为一项候选", self.long_context)

    def test_type_is_title_metadata_not_a_new_quality_gate(self):
        for phrase in (
            "方案标题直接标注一个主要开头类型",
            "必要时加一个次要类型",
            "不增加权重、评分、配额、优先级或强制通过条件",
        ):
            self.assertIn(phrase, self.editorial)
        self.assertIn("不新增评分或第四问", self.contract)
        self.assertIn("所有进入候选展示的方案标题均标注开头类型", self.selection)
        self.assertIn("候选标题标注主要类型", self.contract)

    def test_unspecified_mode_and_user_choice_remain(self):
        for phrase in ("模式一", "唯一三问", "只推荐一个", "等待用户选择", "最终由用户选择"):
            self.assertTrue(any(phrase in src for src in (self.editorial, self.selection, self.contract)))
        self.assertIn("只有用户明确授权 AI 在本次任务中代选", self.editorial)
        self.assertIn("用户自主选择", self.selection)

    def test_plugin_entries_preserve_two_mode_summary(self):
        plugin = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        companion = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        prompt = plugin["extensions"]["com.openai"]["interface"]["defaultPrompt"]
        self.assertEqual(prompt, companion["interface"]["defaultPrompt"])
        for phrase in ("未指定开头", "已指定开头", "类型", "自动回退", "用户自主选择"):
            self.assertIn(phrase, prompt)


if __name__ == "__main__":
    unittest.main()
