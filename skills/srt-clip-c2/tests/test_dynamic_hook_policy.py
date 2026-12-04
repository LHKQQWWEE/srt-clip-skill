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
    def test_opening_value_identification_is_separate_from_review_and_recommendation(self):
        policy = read("references/editorial-policy.md")
        selection = read("references/clip-selection-policy.md")
        self.assertIn("候选识别与三问审核是两个独立判断", policy)
        self.assertIn("识别所有确有开头使用价值的候选", policy)
        self.assertIn("数量不设上限", policy)
        self.assertIn("三问未全部通过、部分通过、全部未通过或待核", policy)
        self.assertIn("只推荐一个最佳候选", policy)
        self.assertIn("AI 展示候选和推荐后必须停止并等待用户明确选择 1–3 个开头", selection)
        self.assertIn("默认两条视频是产出目标", selection)
        self.assertIn("候选识别不得以三问通过为资格条件", selection)

    def test_open_ended_types_and_joint_timing_windows_remain(self):
        policy = read("references/editorial-policy.md")
        contract = read("references/runtime-contract.md")
        for dimension in ("情绪感染", "审美种草", "视觉好奇", "动作展示", "穿搭种草", "反差惊喜", "情感共鸣", "上身效果", "场景代入", "悬念期待", "质感种草", "设计吸引", "体验感染", "需求唤醒"):
            self.assertIn(dimension, policy)
        self.assertIn("联合编排为一个连续开头单元", policy)
        self.assertIn("前 2 秒能否吸引注意", policy)
        self.assertIn("前 5 秒能否把观看兴趣连续承接下去", policy)
        self.assertIn("沿用全片估时的 1.5 倍速", policy)
        self.assertIn("原素材累计 3 秒", policy)
        self.assertIn("原素材累计 7.5 秒", policy)
        self.assertIn("不得为对齐时间硬截完整原话", policy)
        self.assertIn("开放式观看动力优先级", policy)
        self.assertIn("不设固定类型清单", policy)

    def test_three_original_questions_are_verbatim_ordered_and_mandatory(self):
        policy = read("references/editorial-policy.md")
        expected = (
            "**信息缺口是否清楚？**听完开头单元，观众会期待知道什么？这个信息缺口或观看期待是否与目标商品相关，并能由本条后文真实承接？",
            "**悬念多久揭晓合适？**若开头形成悬念或期待，结合本条后续内容检查揭晓时机是否合理。不能在好奇刚建立时就立即结束悬念、让观看动力中断，也不能为留人而刻意拖延；应以新的真实信息、体验、发现或购买价值持续推进并自然揭晓，不设固定秒数。",
            "**遮住封面和标题后，能否独立留住观众？**只看开头单元本身，陌生观众能否理解并有继续观看的理由？",
        )
        positions = [policy.index(question) for question in expected]
        self.assertEqual(positions, sorted(positions))
        self.assertTrue(all(policy.count(question) == 1 for question in expected))
        self.assertIn("每个候选必须分别、完整执行以下三个原有问题", policy)
        self.assertIn("不得跳题", policy)
        self.assertIn("结合完整开头单元判断，并核对其后续实际承接和内容兑现", policy)
        self.assertIn("待核不计为通过", policy)

    def test_recommendation_preference_and_display_are_exact(self):
        policy = read("references/editorial-policy.md")
        contract = read("references/runtime-contract.md")
        self.assertIn("只要有三问 3/3 候选，推荐须从 3/3 候选中比较产生", policy)
        self.assertIn("没有 3/3 候选时，从仍有开头价值的候选中推荐", policy)
        self.assertIn("每项依次为：方案名称", policy)
        self.assertIn("完整、逐行、顺序不变的原始开头字幕", policy)
        self.assertIn("不得缩写、改写、截断字幕", policy)
        self.assertIn("只有一个候选标记 `【AI推荐】`", policy)
        self.assertIn("候选展示步骤", contract)
        self.assertIn("推荐不等于选择", contract)

    def test_user_selection_controls_compilation_count_and_preserves_independent_cuts(self):
        contract = read("references/runtime-contract.md")
        policy = read("references/clip-selection-policy.md")
        self.assertLess(contract.index("建立完整信息池"), contract.index("识别所有确有开头使用价值的真实候选"))
        self.assertLess(contract.index("等待用户明确选择 1–3 个开头"), contract.index("用户选择几个开头，就生成几条独立完整成片"))
        self.assertIn("用户实际选择几个开头，分别生成几条独立完整成片", policy)
        self.assertIn("每条成片独立覆盖全部有效卖点", policy)
        self.assertIn("不按板块价值高低机械排序", policy)
        self.assertIn("固定五部分", contract)

    def test_schema_records_user_choice_without_becoming_a_runtime_dependency(self):
        schema = json.loads(read("scripts/selection.schema.json"))
        opening = schema["properties"]["opening_choice"]
        self.assertIn("Human-owned opening decision", opening["description"])
        self.assertNotIn("selection.schema.json", read("SKILL.md"))
        self.assertIn("candidates", opening["properties"])
        self.assertIn("recommended_candidate_id", opening["properties"])
        choice = opening["properties"]["user_selected_candidate_ids"]
        self.assertEqual((choice["minItems"], choice["maxItems"]), (1, 3))
        self.assertIn("question_results", opening["properties"]["candidates"]["items"]["properties"])

    def test_versions_manifest_hashes_and_mirror_agree(self):
        plugin_root = ROOT.parent.parent
        plugin = json.loads((plugin_root / "plugin.json").read_text(encoding="utf-8"))
        core_version = (plugin_root / "VERSION").read_text(encoding="utf-8").strip()
        skill_version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        manifest = json.loads(read("references/runtime-manifest.json"))
        summary = json.loads(read("references/execution-summary.json"))
        self.assertEqual(core_version, "0.4.7")
        self.assertEqual(skill_version, "0.4.69")
        self.assertEqual(plugin["version"], "0.4.69")
        self.assertEqual(manifest["core_version"], core_version)
        self.assertEqual(manifest["skill_version"], skill_version)
        self.assertEqual(summary["core_version"], core_version)
        self.assertEqual(summary["skill_version"], skill_version)
        self.assertIn("三问", summary["summary"])
        self.assertIn("整条视频连贯性优先", summary["summary"])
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
