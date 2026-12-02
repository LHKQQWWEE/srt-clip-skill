import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class PurchaseDecisionPolicyTests(unittest.TestCase):
    def test_inventory_precedes_review_recommendation_user_choice_and_plan_generation(self):
        contract = read("references/runtime-contract.md")
        self.assertLess(contract.index("建立完整信息池"), contract.index("识别所有确有开头使用价值的真实候选"))
        self.assertLess(contract.index("等待用户明确选择 1–3 个开头"), contract.index("用户选择几个开头，就生成几条独立完整成片"))

    def test_each_plan_starts_from_the_same_pool_and_does_not_use_union_coverage(self):
        policy = read("references/clip-selection-policy.md")
        self.assertIn("每条成片先完整覆盖", policy)
        self.assertIn("方案之间不互相补足", policy)
        self.assertIn("容量复核", policy)

    def test_point_granularity_keeps_examples_grouped_and_facts_distinct(self):
        editorial = read("references/editorial-policy.md")
        self.assertIn("不把同一购买意义下的一组例子机械拆成多个卖点", editorial)
        self.assertIn("不同具体事实过度合并", editorial)

    def test_product_choice_precedes_candidate_review_and_user_choice(self):
        policy = read("references/clip-selection-policy.md")
        contract = read("references/runtime-contract.md")
        self.assertLess(contract.index("等待用户选择商品"), contract.index("确认后才为所选商品生成开头候选"))
        self.assertIn("候选识别不得以三问通过为资格条件", policy)
        self.assertIn("等待用户明确选择 1–3 个开头", policy)
        self.assertIn("默认两条视频是产出目标", policy)
        self.assertNotIn("默认自动选择", policy)

    def test_full_cut_competition_is_removed(self):
        editorial = read("references/editorial-policy.md")
        self.assertIn("不比较、评分或排名完整成片", editorial)

    def test_low_value_does_not_mean_weak_increment_or_fixed_category(self):
        policy = read("references/clip-selection-policy.md")
        self.assertIn("不得固定某些卖点永远低价值", policy)
        self.assertIn("低价值但有效信息", policy)
        self.assertIn("不等于弱增量", policy)

    def test_fixed_five_parts_and_one_ai_remain(self):
        contract = read("references/runtime-contract.md")
        self.assertIn("一个 AI", contract)
        self.assertIn("固定五部分交付", contract)
        self.assertIn("不新增 Agent", contract)


if __name__ == "__main__":
    unittest.main()
