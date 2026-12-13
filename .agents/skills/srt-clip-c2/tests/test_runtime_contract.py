import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class RuntimeContractTests(unittest.TestCase):
    def test_machine_and_ai_boundaries_keep_semantics_with_ai(self):
        final_check = read("references/final-check.md")
        self.assertIn("机器不判断", final_check)
        self.assertIn("AI 的语义判断", final_check)
        self.assertIn("risk_hint", final_check)
        self.assertIn("信息池完整性", final_check)

    def test_opening_compares_dynamic_hook_candidates_only(self):
        editorial = read("references/editorial-policy.md")
        self.assertIn("动态顾客心理驱动钩子机制", editorial)
        self.assertIn("潜在钩子识别不等于开头资格", editorial)
        self.assertIn("开放观察角度", editorial)
        self.assertIn("最终只展示仍具备实际选择价值", editorial)
        self.assertIn("它们只是开放观察角度", editorial)
        self.assertIn("不设固定公式、权重、评分、数量配额或最低候选数", editorial)
        self.assertIn("三问审核", editorial)
        self.assertIn("主体素材可以合理复用", read("references/clip-selection-policy.md"))
        self.assertIn("不比较、评分或排名完整成片", editorial)

    def test_pool_and_user_choice_precede_generation(self):
        contract = read("references/runtime-contract.md")
        self.assertLess(contract.index("建立完整信息池"), contract.index("等待用户明确选择1–3个开头"))
        self.assertLess(contract.index("等待用户选择商品"), contract.index("确认后才为所选商品生成开头候选"))
        self.assertIn("等待用户明确选择1–3个开头", contract)
        selection = read("references/clip-selection-policy.md")
        self.assertIn("整条视频连贯性优先", selection)
        self.assertIn("观看动力与购买价值递进", selection)

    def test_final_check_covers_actual_output_plans(self):
        final_check = read("references/final-check.md")
        self.assertIn("只对实际写出的成片执行终检", final_check)
        self.assertIn("方案数量", final_check)
        self.assertIn("容量复核", final_check)

    def test_duration_and_original_cta_contract(self):
        policy = read("references/clip-selection-policy.md")
        editorial = read("references/editorial-policy.md")
        self.assertIn("写出正文前完成首次容量规划", policy)
        self.assertIn("首稿必须以已完成容量优化的选段为基础", policy)
        self.assertIn("预计成片时长 = 原始选段累计时长 ÷ 1.5", policy)
        self.assertIn("90 秒是有效信息密度目标", policy)
        self.assertIn("超过 100 秒须逐条复核", policy)
        promotion = read("references/promotion-policy.md")
        self.assertIn("最小完整组合", promotion)
        self.assertIn("没有时不编造、改写或补充购买口号", promotion)

    def test_five_part_output_and_single_ai_remain(self):
        contract = read("references/runtime-contract.md")
        self.assertIn("一个 AI", contract)
        self.assertIn("固定五部分交付", contract)
        self.assertIn("不重写整份五部分", contract)

    def test_source_and_playback_durations_are_paired_per_output_plan(self):
        contract = read("references/runtime-contract.md")
        self.assertIn("每条实际成片分别列出", contract)
        self.assertIn("按第三部分方案顺序逐项对应", contract)
        self.assertIn("不得跨方案合计或移用", contract)

    def test_contract_skill_version_matches_current_skill_version(self):
        version = read("VERSION").strip()
        contract = read("references/runtime-contract.md")
        self.assertIn(f"Skill `{version}`", contract)

    def test_schema_describes_one_record_per_generated_plan(self):
        schema = json.loads(read("scripts/selection.schema.json"))
        self.assertIn("one final cut that starts with an opening the user explicitly selected", schema["description"])
        self.assertIn("Routine SRT execution never calls this JSON schema or Python tools", schema["description"])
        self.assertIn("opening_choice", schema["properties"])
        self.assertIn("plan_core", schema["properties"])
        self.assertIn("duration_review", schema["properties"])
        self.assertIn("content_blocks", schema["properties"])
        self.assertNotIn("multi_video_opportunity", schema["properties"])
        self.assertNotIn("checkpoint_status", schema["properties"])
        self.assertNotIn("candidate_comparison", schema["properties"])
        self.assertEqual(schema["properties"]["roles"]["items"]["properties"]["role"]["enum"], ["独立卖点", "证据", "条件", "必要衔接", "适用促单原话"])
        self.assertEqual(schema["properties"]["flags"]["items"]["properties"]["type"]["enum"], ["fact_pending", "risk_hint", "key_limit"])


if __name__ == "__main__":
    unittest.main()

