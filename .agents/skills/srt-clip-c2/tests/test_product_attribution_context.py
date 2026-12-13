import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ProductAttributionContextTests(unittest.TestCase):
    def setUp(self):
        self.contract = read("references/runtime-contract.md")
        self.final_check = read("references/final-check.md")
        self.registry = read("references/product-knowledge-registry.md")
        self.cases = json.loads(read("tests/product-attribution-regression-cases.json"))["cases"]
        self.cases_by_id = {case["id"]: case for case in self.cases}

    def test_each_product_claim_requires_evidence_for_its_actual_object(self):
        for text in (
            "每句商品属性、穿着体验、效果、销量或受欢迎度陈述",
            "实际评价的对象和范围",
            "本句点名、连续问答、明确指代、同一件商品未中断的展示讲解",
            "换款、换穿、拿起或脱下另一件衣服、转述买家反馈后，重新确认后续陈述的对象和范围",
            "同一目标 SKU",
            "主播/店铺的未指明款历史销量",
            "标为归属待定，不并入目标商品事实或卖点",
        ):
            self.assertIn(text, self.contract)

    def test_finished_cut_rechecks_claim_scope_in_actual_playback_order(self):
        for text in (
            "按实际播放顺序复核",
            "成片观众会把评价归给哪件商品",
            "商品范围、款式、时间、统计口径或适用条件发生变化",
            "原话明确指向同一目标 SKU 的历史销量",
            "主播/店铺未指明款式的历史销量和品类/季节需求不得转给目标 SKU",
            "标题、话题和板块说明",
        ):
            self.assertIn(text, self.final_check)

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
        self.assertEqual(
            self.cases_by_id["B-layered-winter-effect-belongs-to-outfit"]["expected"],
            {
                "window_owner": "pending-from-this-window-alone",
                "effect_owner": "complete-outfit",
                "include_as_target_product_specific_effect": False,
            },
        )
        self.assertEqual(
            self.cases_by_id["B-target-vest-in-outfit-styling"]["expected"]["effect_owner"],
            "complete-outfit",
        )
        self.assertEqual(
            self.cases_by_id["B-target-vest-in-outfit-styling"]["expected"]["include_in_target_product_window"],
            True,
        )
        self.assertEqual(
            self.cases_by_id["B-normandie-named-as-main-product"]["expected"]["vest_role"],
            "main-product",
        )

    def test_normandie_source_regressions_keep_scope_and_local_uncertainty(self):
        button_case = self.cases_by_id["B-button-detail-is-not-target-vest"]
        button = button_case["expected"]
        self.assertEqual(button["target_product_attribution"], "exclude")
        self.assertEqual(button["specific_item"], "pending")
        self.assertFalse(button["include_in_target_product_claims"])
        self.assertFalse(button["later_target_product_mention_changes_owner"])
        self.assertEqual(button_case["source_context_sequence"], list(range(125, 141)))
        self.assertEqual(
            [cue["sequence"] for cue in button_case["source_cues"]],
            button_case["source_context_sequence"],
        )
        self.assertIn(
            "user explicitly confirms #136 is not about the target vest",
            button_case["context"].lower(),
        )
        self.assertEqual(
            button_case["misleading_reordered_sequence"],
            [136, 137, 323, 324],
        )
        self.assertEqual(button_case["source_cues"][11]["text"], "你看扣子好好看")
        self.assertEqual(button_case["source_cues"][-1]["sequence"], 140)
        self.assertEqual(button_case["source_cues"][-1]["text"], "你穿它配一个马甲")

        seller_history = self.cases_by_id[
            "B-seller-historical-vest-sales-not-current-normandie-sku"
        ]
        self.assertEqual(
            seller_history["misleading_reordered_sequence"],
            [323, 324, 325, 57, 58, 59, 60],
        )
        self.assertEqual(
            seller_history["expected"]["claim_scope"],
            "seller-vest-business historical peak month; specific SKU unspecified",
        )
        self.assertTrue(seller_history["expected"]["may_keep_as_historical_seller_level_evidence"])
        self.assertFalse(seller_history["expected"]["same_sku_identity_established"])
        self.assertFalse(seller_history["expected"]["allow_as_target_product_evidence_after_reorder"])

        category_demand = self.cases_by_id[
            "B-category-seasonal-demand-not-current-sku-evidence"
        ]
        self.assertFalse(category_demand["expected"]["current_sku_sales_or_demand_supported"])
        self.assertFalse(category_demand["expected"]["allow_as_target_product_evidence_after_reorder"])
        self.assertEqual(category_demand["expected"]["claim_scope"], "category-and-seasonal-use")
        self.assertEqual(
            category_demand["misleading_reordered_sequence"],
            [323, 324, 325, 326, 327, 61, 62, 63, 64, 65, 66, 67, 68],
        )

        same_sku_history = self.cases_by_id[
            "B-same-target-sku-history-keeps-time-qualified-sales"
        ]
        self.assertEqual(same_sku_history["source_type"], "synthetic-boundary-control")
        self.assertTrue(same_sku_history["expected"]["historical_target_sku_sales_supported"])
        self.assertFalse(same_sku_history["expected"]["current_sku_sales_supported"])

        outer_jacket = self.cases_by_id[
            "B-outer-jacket-fit-does-not-transfer-to-target-vest"
        ]["expected"]
        self.assertEqual(outer_jacket["small_item"], "outer-down-jacket")
        self.assertFalse(outer_jacket["target_vest_size_claim_supported"])
        self.assertTrue(outer_jacket["layering_demonstration_may_be_kept"])

        base_layer = self.cases_by_id[
            "B-base-layer-fit-and-outfit-praise-keep-separate-owners"
        ]["expected"]
        self.assertEqual(base_layer["micro-waist_detail_owner"], "base-layer")
        self.assertEqual(base_layer["whole-look_praise_owner"], "complete-outfit")
        self.assertFalse(base_layer["target_vest_micro-waist_claim_supported"])
        self.assertTrue(base_layer["whole-look_praise_may_be_kept"])

        named_product = self.cases_by_id["B-normandie-named-as-main-product"]
        self.assertEqual(named_product["expected"]["vest_role"], "main-product")
        self.assertEqual(named_product["source_cues"][0]["sequence"], 323)


if __name__ == "__main__":
    unittest.main()

