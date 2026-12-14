from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8")


def text_sha256(path: Path) -> str:
    data = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return hashlib.sha256(data).hexdigest()


class DynamicHookPolicyTests(unittest.TestCase):
    def test_inventory_value_competition_and_display_are_separate(self):
        policy = read("references/editorial-policy.md")
        selection = read("references/clip-selection-policy.md")
        for phrase in (
            "全量识别潜在钩子",
            "具有购买价值不自动具有开头价值",
            "潜在钩子全量识别、三问审核、候选竞争和最终展示是不同环节",
            "最终只展示仍具备实际选择价值",
            "有独立选择价值的未通过或待核候选可以展示",
            "不设固定公式、权重、评分、数量配额或最低候选数",
        ):
            self.assertIn(phrase, policy)
        self.assertIn("默认两条视频是产出目标", selection)
        self.assertIn("用户实际选择几个开头，分别生成几条独立完整成片", selection)

    def test_hook_dimensions_are_open_and_do_not_create_hook_types_or_scores(self):
        policy = read("references/editorial-policy.md")
        for dimension in ("真实情绪与体验", "需求与痛点", "审美种草", "身材效果", "认知变化", "反差惊喜", "具体收益", "场景代入", "视觉或动作展示"):
            self.assertIn(dimension, policy)
        self.assertIn("不是固定类别、候选配额、必填条件、评分维度或优先级", policy)
        self.assertIn("不强制悬念、反常识、提问或信息缺口", policy)

    def test_core_hook_minimum_sufficient_wording_and_complete_source_lines(self):
        policy = read("references/editorial-policy.md")
        self.assertIn("一句完整原话已经建立真实观看兴趣时，可以单句成立", policy)
        self.assertIn("没有固定句数、字幕条数、字数、秒数上限", policy)
        self.assertIn("不得删句内词语、截句造钩子、改写、补写商品名", policy)
        self.assertIn("决定性来源、条件、限制或必要语义属于不可拆分的完整开头单元", policy)
        self.assertIn("核心钩子和作为审核依据的实际计划承接必须来自完整真实原话", policy)

    def test_three_questions_timing_and_context_are_preserved(self):
        policy = read("references/editorial-policy.md")
        expected = ("**凭什么停下来？**", "**凭什么继续看？**", "**开头能否独立成立，并自然开启整条种草视频？**")
        positions = [policy.index(question) for question in expected]
        self.assertEqual(positions, sorted(positions))
        self.assertTrue(all(policy.count(question) == 1 for question in expected))
        self.assertIn("不得用第 3 秒、第 5 秒或更晚的精彩内容倒推前 2 秒已有足够吸引力", policy)
        self.assertIn("依据计划播放的前 5 秒及完整开头单元", policy)
        self.assertIn("不设连接词禁词库", policy)
        self.assertIn("被剪掉的直播前文", policy)
        self.assertIn("决定性音画条件标为待核", policy)

    def test_target_product_interest_is_part_of_question_three(self):
        policy = read("references/editorial-policy.md")
        self.assertIn("原始语境中的商品身份归属，与陌生观众从最终开头实际形成的观看兴趣分开判断", policy)
        self.assertIn("该兴趣是否关联目标商品", policy)
        self.assertIn("#451–454", policy)
        self.assertIn("#446–449", policy)
        self.assertIn("目标商品名称不必出现在开头", policy)

    def test_user_choice_and_versioned_artifacts_remain_consistent(self):
        contract = read("references/runtime-contract.md")
        selection = read("references/clip-selection-policy.md")
        self.assertLess(contract.index("建立完整信息池"), contract.index("全量识别潜在钩子"))
        self.assertIn("等待用户明确选择1–3个开头", contract)
        self.assertIn("推荐不等于选择", contract)
        self.assertIn("不增加 Agent、额外语义分析轮次或工具依赖", read("references/editorial-policy.md"))
        plugin_root = ROOT.parent.parent
        plugin = json.loads((plugin_root / "plugin.json").read_text(encoding="utf-8"))
        core_version = (plugin_root / "VERSION").read_text(encoding="utf-8").strip()
        skill_version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        manifest = json.loads(read("references/runtime-manifest.json"))
        summary = json.loads(read("references/execution-summary.json"))
        self.assertEqual((core_version, skill_version, plugin["version"]), ("0.4.7", "0.4.92", "0.4.92"))
        self.assertEqual(manifest["core_version"], core_version)
        self.assertEqual(manifest["skill_version"], skill_version)
        self.assertEqual(summary["core_version"], core_version)
        self.assertEqual(summary["skill_version"], skill_version)
        for relative, digest in manifest["source_hashes"].items():
            self.assertEqual(text_sha256(ROOT / relative), digest)
        self.assertEqual(text_sha256(ROOT / "references/runtime-current.md"), manifest["runtime_sha256"])
        mirrored = plugin_root / ".agents/skills/srt-clip-c2"
        for path in ROOT.rglob("*"):
            if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                other = mirrored / path.relative_to(ROOT)
                self.assertTrue(other.is_file(), str(other))
                self.assertEqual(path.read_bytes(), other.read_bytes(), str(path.relative_to(ROOT)))


if __name__ == "__main__":
    unittest.main()

