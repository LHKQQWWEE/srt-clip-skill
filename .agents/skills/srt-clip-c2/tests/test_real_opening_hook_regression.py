from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CASES = (ROOT / "tests/real-opening-hook-regression.md").read_text(encoding="utf-8")


class RealOpeningHookRegressionTests(unittest.TestCase):
    def test_four_real_materials_and_all_required_case_anchors_are_present(self):
        for material in (
            "粘贴的文本 (1)(20261121-003453).txt",
            "粘贴的文本 (1)(20261125-104420).txt",
            "粘贴的文本 (1)(3).txt",
            "粘贴的文本 (1)(20261202-103426).txt",
        ):
            self.assertIn(material, CASES)
        for anchor in (
            "#9–10", "#309–312", "#479–484", "#815–816",
            "#107–109", "#302–304", "#313–317",
            "#446–449", "#451–454", "#564–565",
            "#4–6", "#44–46", "#247", "#406–407",
            "#539–544", "#720–722", "#918–919",
        ):
            self.assertIn(anchor, CASES)

    def test_report_keeps_current_rule_review_without_legacy_rule_replay(self):
        self.assertIn("现行规则复核", CASES)
        self.assertIn("不是旧版本运行日志", CASES)
        self.assertNotIn("0.4.70", CASES)
        self.assertNotIn("0.4.74", CASES)
        self.assertNotIn("旧规则会把所有被认定有开头使用价值的候选完整交给用户", CASES)
        self.assertIn("不证明真实平台自然流量留存、观看时长或成交变化", CASES)

    def test_target_product_interest_and_fit_limit_are_explicit(self):
        self.assertIn("兴趣集中在鞋子和鞋跟测量", CASES)
        self.assertIn("不能建立裤子的观看兴趣", CASES)
        self.assertIn("必须完整保留#447–449的限制", CASES)
        self.assertIn("跨商品不得混编", CASES)

    def test_front_five_second_gate_rejects_late_warmth_payoff(self):
        self.assertIn("#479–482累计7.04原始秒，即4.69播放秒", CASES)
        self.assertIn("前5秒只进入#483约0.31秒", CASES)
        self.assertIn("Q2未通过", CASES)
        self.assertNotIn("前5秒承接能进入保暖结果", CASES)

    def test_playback_boundaries_are_reported_as_subtitle_level_estimates(self):
        self.assertIn("#446完整句约1.71秒播放", CASES)
        self.assertIn("Q2待核（#313原字幕", CASES)
        self.assertIn("不表示第2秒或第5秒的精确字级落点", CASES)


if __name__ == "__main__":
    unittest.main()

