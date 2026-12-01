import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ContentProductLinkageTests(unittest.TestCase):
    def setUp(self):
        self.admission = read("references/content-admission-policy.md")
        self.contract = read("references/runtime-contract.md")
        self.final_check = read("references/final-check.md")
        self.cases = json.loads(read("tests/content-product-linkage-cases.json"))["cases"]

    def test_admission_and_product_attribution_remain_separate(self):
        self.assertIn("内容准入与商品归属分别判断", self.admission)
        self.assertIn("A 内容准入", self.admission)
        self.assertIn("B 商品归属", self.admission)

    def test_operations_stay_excluded_even_when_product_is_known(self):
        self.assertIn("商品归属明确也不改变运营内容排除结论", self.admission)
        expected = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(expected["AB-known-product-operation-still-excluded"], "exclude")

    def test_pending_attribution_is_not_forced_into_target_product(self):
        self.assertIn("归属待定不得强行并入目标商品", self.contract)
        expected = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(expected["AB-valuable-but-owner-pending"], "do-not-assign")

    def test_final_check_uses_only_the_completed_cut_context(self):
        for phrase in ("最终切片独立理解", "陌生观众", "最终成片实际保留"):
            self.assertIn(phrase, self.final_check)
        self.assertIn("原始 SRT 可用于商品身份识别", self.final_check)

    def test_pairing_is_kept_whole_when_viewer_can_understand_both_items(self):
        self.assertIn("观众能够理解的多商品搭配关系允许保留完整语义单元", self.admission)
        expected = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(expected["AB-viewer-understands-pairing"], "admit-complete-relation")

    def test_all_case_fixtures_are_openly_marked_as_synthetic(self):
        for path in (
            "tests/content-admission-regression-cases.json",
            "tests/product-attribution-regression-cases.json",
            "tests/content-product-linkage-cases.json",
        ):
            self.assertIn("Synthetic", json.loads(read(path))["note"])


if __name__ == "__main__":
    unittest.main()
