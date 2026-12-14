import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ContentAdmissionPolicyTests(unittest.TestCase):
    def setUp(self):
        self.policy = read("references/content-admission-policy.md")
        self.manifest = json.loads(read("references/runtime-manifest.json"))
        self.cases = json.loads(read("tests/content-admission-regression-cases.json"))["cases"]

    def test_admission_policy_is_compiled_and_manifested(self):
        builder = read("scripts/build_runtime.py")
        self.assertIn('"references/content-admission-policy.md"', builder)
        self.assertIn("references/content-admission-policy.md", self.manifest["source_files"])

    def test_four_admission_outcomes_are_distinct(self):
        for term in ("准入", "条件准入", "排除", "待核"):
            self.assertIn(term, self.policy)

    def test_semantic_function_not_keyword_blacklist_controls_admission(self):
        for phrase in ("实际语用功能", "不按孤立关键词", "直播间", "姐妹", "链接"):
            self.assertIn(phrase, self.policy)
        self.assertIn("不得仅因“直播间”“姐妹”出现在无关商品表达中而排除该表达", self.policy)

    def test_link_content_is_hard_excluded_even_when_it_contains_consumer_value(self):
        for phrase in (
            "全局硬性排除",
            "A 全局内容准入优先于 B 商品身份识别",
            "无论夹带颜色、尺码、商品信息或其他消费者价值",
            "不得删除词语、截取子句、改写或重组抢救",
        ):
            self.assertIn(phrase, self.policy)
        by_id = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(by_id["A-link-color-mixed-sister-cue"], "exclude")
        self.assertEqual(by_id["A-link-color-mixed-cue"], "exclude")
        self.assertEqual(by_id["A-known-product-link-operation"], "exclude")

    def test_link_questions_and_answers_are_excluded_as_complete_units(self):
        by_id = {case["id"]: case for case in self.cases}
        for case_id in (
            "A-question-link-color-answer-number",
            "A-color-question-answer-link-number",
            "A-cross-window-link-question-answer",
        ):
            self.assertEqual(by_id[case_id]["expected"], "exclude")
            self.assertEqual(by_id[case_id]["unit_behavior"], "exclude-complete-semantic-unit")
        self.assertEqual(by_id["A-cross-window-link-question-answer"]["context_scope"], "cross-window")

    def test_ordinary_product_name_with_number_is_not_a_link_number(self):
        self.assertIn("11号套装", self.policy)
        self.assertIn("普通商品名称或商品编号", self.policy)
        by_id = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(by_id["A-ordinary-product-name-11-set"], "admit")

    def test_final_cut_stands_alone_for_first_time_viewer(self):
        for phrase in (
            "最终切片独立理解原则",
            "第一次观看的陌生切片观众",
            "最终成片实际保留",
            "被剪掉的直播前文",
            "#905",
            "#906",
            "11号套装",
            "整体排除",
        ):
            self.assertIn(phrase, self.policy)

    def test_content_value_examples_remain_eligible(self):
        for phrase in ("材质", "版型", "体验", "故事", "情绪", "穿搭", "尺码", "颜色", "溯源"):
            self.assertIn(phrase, self.policy)
        self.assertIn("不能要求每条内容单独提供购买理由", self.policy)

    def test_original_cue_mapping_and_complete_units_are_immutable(self):
        for phrase in ("不得改写", "原始序号", "原始时长", "完整语义单元", "不得只保留问句"):
            self.assertIn(phrase, self.policy)

    def test_expected_scenarios_cover_operation_false_positive_and_context_recovery(self):
        by_id = {case["id"]: case["expected"] for case in self.cases}
        self.assertEqual(by_id["A-905-906-unexplained"], "exclude")
        self.assertEqual(by_id["A-905-906-explained-in-final-clip"], "conditional")
        self.assertEqual(by_id["A-link-number-only"], "exclude")
        self.assertEqual(by_id["A-operation-even-if-product-known"], "exclude")
        self.assertEqual(by_id["A-useful-line-with-live-room-word"], "admit")
        self.assertEqual(by_id["A-useful-color-matching-with-sister"], "admit")
        self.assertEqual(by_id["A-emotion-story-sizing-and-traceability"], "admit")


if __name__ == "__main__":
    unittest.main()

