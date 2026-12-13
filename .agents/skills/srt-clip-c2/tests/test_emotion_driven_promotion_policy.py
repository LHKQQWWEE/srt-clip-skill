import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class EmotionDrivenPromotionPolicyTests(unittest.TestCase):
    def test_promotion_authority_connects_to_the_current_full_clip(self):
        policy = read("references/promotion-policy.md")
        for phrase in (
            "整条成片购买决策过程的最后一段",
            "主体已表达的商品价值与情绪",
            "主体末尾的实际承接",
            "当前成片的主要购买兴趣",
            "真实喜爱与推荐",
            "穿着/使用期待",
            "购买信心",
            "表达效率",
        ):
            self.assertIn(phrase, policy)

    def test_emotion_judgment_is_open_and_never_a_fixed_score_or_structure(self):
        policy = read("references/promotion-policy.md")
        self.assertIn("不是固定促单类别、优先级、权重、量化评分", policy)
        self.assertIn("没有固定结构、固定情绪曲线", policy)
        self.assertIn("不新增促单秒数上限", policy)
        self.assertIn("没有直接购买口号时", policy)
        self.assertIn("不得补造", policy)

    def test_information_granularity_preserves_independent_conditions(self):
        policy = read("references/promotion-policy.md")
        self.assertIn("不同顾客的身高、体重、尺码或问答对象不同，不自动证明购买信息独立", policy)
        self.assertIn("同样也不自动证明其重复", policy)
        self.assertIn("是否可能改变目标消费者的购买结论", policy)
        self.assertIn("笼统的“正码正拍”不能自动覆盖", policy)
        self.assertIn("不同顾客的不同身形、不同选择结果", policy)
        self.assertIn("不得把两个询问拼成一个顾客问答", policy)

    def test_complete_combinations_compete_without_forced_shortening(self):
        policy = read("references/promotion-policy.md")
        self.assertIn("完整原话单元及其可成立的组合", policy)
        self.assertIn("增加少量时长若能带来明显且真实的购买帮助、信心或情绪承接", policy)
        self.assertIn("不得为追求短而丢掉会改变决定的信息", policy)
        self.assertIn("不生成多份内部草稿", policy)

    def test_body_and_promotion_boundaries_and_all_existing_safeguards_remain(self):
        policy = read("references/promotion-policy.md")
        for phrase in (
            "不得为了让结尾更有情绪而把普通主体卖点搬过去",
            "不得把同一原话在主体和促单重复使用",
            "不得虚构紧迫感、库存稀缺、福利、价格刺激",
            "促单绝不豁免正式禁词",
            "不拼接不同顾客的问答，不混合不同商品或款式",
            "没有时不编造、改写或补充购买口号",
        ):
            self.assertIn(phrase, policy)
        contract = read("references/runtime-contract.md")
        self.assertIn("一个 AI", contract)
        self.assertIn("固定五部分", contract)
        self.assertIn("日常执行不调用 Python、脚本或外部工具", contract)

    def test_first_phase_body_orchestration_and_whole_clip_duration_are_frozen(self):
        editorial = read("references/editorial-policy.md")
        duration = read("references/clip-selection-policy.md")
        self.assertIn("板块内部", editorial)
        self.assertIn("全部有效卖点", duration)
        self.assertIn("预计成片时长 = 原始选段累计时长 ÷ 1.5", duration)
        self.assertIn("90 秒是有效信息密度目标", duration)
        self.assertIn("100 秒可作为可接受参考", duration)
        self.assertIn("不得自动截断", duration)

    def test_case_matrix_covers_phase_two_and_frozen_rules(self):
        cases = read("tests/emotion-driven-promotion-cases.md")
        required = (
            "Pear-shaped and narrow-hip",
            "generic “true to size” statement conflicts",
            "complete question and sufficient answer",
            "personal self-retain statement",
            "no direct CTA or emotional recommendation",
            "price, discount, gift, stock scarcity, countdown",
            "suspected ASR",
            "do not share rejection results",
        )
        self.assertTrue(all(item in cases for item in required))
        self.assertGreaterEqual(cases.count("|"), 40)

    def test_selection_schema_has_no_promotion_score_or_forced_taxonomy(self):
        schema = json.loads(read("scripts/selection.schema.json"))
        schema_text = json.dumps(schema, ensure_ascii=False).lower()
        for forbidden in ("emotion_score", "promotion_score", "cta_type", "promotion_order"):
            self.assertNotIn(forbidden, schema_text)


if __name__ == "__main__":
    unittest.main()

