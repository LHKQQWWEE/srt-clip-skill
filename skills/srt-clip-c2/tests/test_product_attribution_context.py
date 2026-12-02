import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ProductAttributionContextTests(unittest.TestCase):
    def setUp(self):
        self.contract = read("references/runtime-contract.md")
        self.registry = read("references/product-knowledge-registry.md")
        self.cases = json.loads(read("tests/product-attribution-regression-cases.json"))["cases"]

    def test_contextual_attribution_order_is_explicit(self):
        steps = (
            "识别当前字幕",
            "查看必要前后文",
            "主商品/独立讲解商品/搭配辅助/仅提及/归属待定",
            "商品切换及关联关系",
        )
        positions = [self.contract.index(step) for step in steps]
        self.assertEqual(positions, sorted(positions))

    def test_uncertainty_uses_context_before_pending_status(self):
        for text in ("先看必要前后文", "上下文仍不能确认", "归属待定", "禁止猜测"):
            self.assertIn(text, self.contract)

    def test_product_number_alone_cannot_establish_identity(self):
        self.assertIn("商品编号不能单独作为商品身份", self.contract)
        self.assertEqual(
            {case["id"]: case["expected"] for case in self.cases}["B-number-is-not-identity"],
            "pending",
        )

    def test_existing_classes_and_multi_product_gate_are_preserved(self):
        for text in ("主商品", "独立讲解商品", "搭配辅助", "归属待定"):
            self.assertIn(text, self.contract)
        self.assertIn("多件独立讲解商品", self.contract)
        self.assertIn("搭配辅助不触发额外选择", self.contract)

    def test_matching_support_and_same_product_variants_are_not_split(self):
        self.assertIn("搭配辅助", self.registry)
        self.assertIn("多商品搭配不是混编错误", self.registry)
        self.assertIn("同款不同颜色/尺码不自动拆成不同商品", self.registry)
        expected = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(expected["B-matching-item-is-support"], "matching-support")
        self.assertEqual(expected["B-same-item-color-variant"], "same-product-variant")

    def test_pronouns_and_product_switches_use_adjacent_context(self):
        for text in ("代词指向", "商品切换", "相邻原始字幕", "身份"):
            self.assertIn(text, self.contract + self.registry)
        expected = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(expected["B-pronoun-resolved-from-context"], "assign-by-context")
        self.assertEqual(expected["B-product-switch-resolved-from-context"], "independent-product")

    def test_matching_item_and_outfit_effect_have_separate_attribution(self):
        for rule in (
            "商品身份归属与评价对象归属分开判定",
            "被“配”上的单品先判为搭配辅助",
            "多件单品共同形成的效果归给完整穿搭",
            "目标商品只是搭配辅助时，该窗口不并入目标商品窗口",
            "目标商品是当前讲解主商品且穿搭展示与讲解连续时，可保留相关片段",
            "窗口归属与评价对象不一致时分别保留",
        ):
            self.assertIn(rule, self.contract)
        expected = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(
            expected["B-matching-vest-does-not-own-outfit-winter-effect"],
            {
                "window_owner": "other-product",
                "vest_role": "matching-support",
                "effect_owner": "complete-outfit",
                "include_in_target_product_window": False,
            },
        )
        self.assertEqual(
            expected["B-target-vest-in-outfit-styling"]["effect_owner"],
            "complete-outfit",
        )
        self.assertEqual(
            expected["B-target-vest-in-outfit-styling"]["include_in_target_product_window"],
            True,
        )
        self.assertEqual(
            expected["B-normandie-named-as-main-product"]["vest_role"],
            "main-product",
        )


if __name__ == "__main__":
    unittest.main()
