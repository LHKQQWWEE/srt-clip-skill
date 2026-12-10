import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class PurchaseAnglePolicyTests(unittest.TestCase):
    def test_current_package_and_core_versions(self):
        plugin = ROOT.parents[1]
        manifest = json.loads(read("references/runtime-manifest.json"))
        self.assertEqual((plugin / "VERSION").read_text(encoding="utf-8").strip(), "0.4.7")
        self.assertEqual(json.loads((plugin / "plugin.json").read_text(encoding="utf-8"))["version"], "0.4.81")
        self.assertEqual(manifest["skill_version"], "0.4.81")

    def test_opening_choice_uses_dynamic_customer_motivation(self):
        editorial = read("references/editorial-policy.md")
        self.assertIn("动态顾客心理驱动钩子机制", editorial)
        self.assertIn("陌生潜在消费者", editorial)
        self.assertIn("持续观看动力", editorial)
        self.assertIn("目标商品、其使用结果或相关消费需求", editorial)
        self.assertIn("不比较、评分或排名完整成片", editorial)
        self.assertIn("开放观察角度", editorial)
        self.assertIn("最终只展示仍具备实际选择价值", editorial)
        self.assertIn("不设固定公式、权重、评分、数量配额或最低候选数", editorial)
        self.assertIn("潜在钩子全量识别、三问审核、候选竞争和最终展示是不同环节", editorial)
        self.assertIn("只从 3/3 中推荐一个最佳开头", editorial)
        self.assertIn("三问 3/3 候选", editorial)
        self.assertIn("每条从对应开头的完整连续语义单元开始", read("references/clip-selection-policy.md"))
        self.assertIn("主体素材可以合理复用", read("references/clip-selection-policy.md"))

    def test_opening_is_grounded_and_not_fabricated_as_customer_feedback(self):
        editorial = read("references/editorial-policy.md")
        self.assertIn("顾客反馈", editorial)
        self.assertIn("真实原话作为依据", read("references/clip-selection-policy.md"))
        self.assertIn("提问或信息缺口", editorial)

    def test_complete_pool_precedes_candidate_review_and_user_choice(self):
        contract = read("references/runtime-contract.md")
        policy = read("references/clip-selection-policy.md")
        self.assertLess(contract.index("建立完整信息池"), contract.index("全量识别潜在钩子"))
        self.assertLess(contract.index("等待用户明确选择1–3个开头"), contract.index("用户选择几个开头，就生成几条独立完整成片"))
        self.assertLess(contract.index("先只呈现商品身份"), contract.index("确认前不得生成开头候选"))
        self.assertIn("只展示仍具备实际选择价值的候选", policy)
        self.assertIn("默认两条视频是产出目标", policy)

    def test_each_plan_is_independent_and_capacity_review_is_explicit(self):
        policy = read("references/clip-selection-policy.md")
        self.assertIn("每条成片先完整覆盖", policy)
        self.assertIn("方案之间不互相补足", policy)
        self.assertIn("超过 100 秒须逐条复核", policy)
        self.assertIn("省略的完整板块", policy)

    def test_fixed_output_and_prohibited_terms_are_preserved(self):
        runtime = read("references/runtime-current.md")
        global_rules = read("references/global-rules.md")
        for title in ("一、文件解析结果", "二、商品识别", "三、最佳成片方案", "四、作品标题与话题", "五、原始 SRT 序号"):
            self.assertIn(title, runtime)
        for term in ("羊毛", "皮草", "羊绒", "特殊动物绒", "全金纺半高领"):
            self.assertIn(term, global_rules)


if __name__ == "__main__":
    unittest.main()

