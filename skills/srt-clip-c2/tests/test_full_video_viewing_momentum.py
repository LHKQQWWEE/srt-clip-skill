import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(relative):
    return (ROOT / relative).read_text(encoding="utf-8")


class FullVideoViewingMomentumTests(unittest.TestCase):
    def test_open_viewing_dimensions_are_not_a_template_or_score(self):
        editorial = read("references/editorial-policy.md")
        section = editorial.split("## 全片持续观看动力、信息递进与主体末尾价值", 1)[1]
        for phrase in (
            "兼顾商品购买价值、信息增量",
            "这些只是开放观察角度，不是固定类别、必填项、评分体系或固定顺序",
            "每个主体板块为何适合当前的位置",
            "下一板块如何延续、深化或自然转换兴趣",
        ):
            self.assertIn(phrase, section)

    def test_flat_necessary_information_is_preserved(self):
        editorial = read("references/editorial-policy.md")
        self.assertIn("即使情绪平淡，也依现有规则保留", editorial)
        self.assertIn("不得为了观看动力删掉不可替代的购买信息", editorial)

    def test_no_forced_curve_hooks_reversals_or_emotional_escalation(self):
        editorial = read("references/editorial-policy.md")
        for phrase in (
            "不预设情绪曲线或固定卖点顺序",
            "不得强制情绪持续上涨、固定高潮数量/位置、定时钩子、反转、故事或悬念",
            "不等于提高主播情绪强度",
        ):
            self.assertIn(phrase, editorial)

    def test_body_tail_value_is_optional_and_promotion_source_stays_authoritative(self):
        editorial = read("references/editorial-policy.md")
        promotion = read("references/promotion-policy.md")
        self.assertIn("它不是新增固定板块，不要求总结或升华", editorial)
        self.assertIn("功能分类、候选、结尾位置和限制仍唯一遵循 `references/promotion-policy.md`", editorial)
        self.assertIn("促单候选", promotion)
        self.assertIn("不新增促单秒数上限", promotion)

    def test_text_only_does_not_claim_verified_audio_visuals_or_metrics(self):
        editorial = read("references/editorial-policy.md")
        final_check = read("references/final-check.md")
        self.assertIn("不得声称已核验实际画面、主播表情、语气、情绪表现或真实观众留存/成交效果", editorial)
        self.assertIn("仅凭字幕声称实际音画、主播语气/表情/情绪、观众留存、转化或成交效果已经验证", final_check)

    def test_existing_single_pass_and_five_part_delivery_are_not_expanded(self):
        runtime = read("references/runtime-contract.md")
        skill = read("SKILL.md")
        final_check = read("references/final-check.md")
        self.assertIn("一个 AI、一次语义分析、一次终检", runtime)
        self.assertIn("最终输出仍只有原五部分", final_check)
        editorial = read("references/editorial-policy.md")
        self.assertIn("不得强制情绪持续上涨、固定高潮数量/位置、定时钩子、反转、故事或悬念", editorial)
        self.assertIn("不新增运行阶段、推理轮次或工具依赖", editorial)

    def test_boundary_matrix_covers_requested_direct_and_indirect_cases(self):
        cases = read("tests/full-video-viewing-momentum-cases.md")
        for case in ("VM-01", "VM-02", "VM-03", "VM-04", "VM-05", "VM-06", "VM-07", "VM-08", "VM-09", "VM-10", "VM-11"):
            self.assertIn(case, cases)


if __name__ == "__main__":
    unittest.main()
