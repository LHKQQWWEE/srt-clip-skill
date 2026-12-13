import hashlib
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = next(parent for parent in ROOT.parents if (parent / "plugin.json").is_file())


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def text_sha256(path):
    data = path.read_bytes().replace(b"\r\n", b"\n").replace(b"\r", b"\n")
    return hashlib.sha256(data).hexdigest()


class C2UniversalIntegrityTests(unittest.TestCase):
    def test_canonical_and_hidden_skill_mirrors_are_synchronized(self):
        mirror = PLUGIN / ".agents/skills/srt-clip-c2"

        def tracked_files(root):
            return {
                path.relative_to(root).as_posix(): path.read_bytes()
                for path in root.rglob("*")
                if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
            }

        self.assertEqual(tracked_files(ROOT), tracked_files(mirror))

    def test_required_sources_and_knowledge_packs_exist(self):
        for path in (
            "SKILL.md", "references/runtime-manifest.json", "references/runtime-current.md",
            "references/runtime-contract.md", "references/global-rules.md",
            "references/editorial-policy.md", "references/highlight-selection.md",
            "references/final-check.md", "scripts/srt_tools.py", "scripts/selection.schema.json",
            "tests/test_confirmed_workflow.py",
        ):
            self.assertTrue((ROOT / path).is_file(), path)
        for path in (
            "product-knowledge-packs/womens-fashion.md",
            "product-knowledge-packs/shoes.md",
            "product-knowledge-packs/scarves.md",
        ):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_core_skill_plugin_and_generated_versions_are_aligned(self):
        plugin = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        companion = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        manifest = json.loads(read("references/runtime-manifest.json"))
        self.assertEqual((PLUGIN / "VERSION").read_text(encoding="utf-8").strip(), "0.4.7")
        self.assertEqual((ROOT / "VERSION").read_text(encoding="utf-8").strip(), "0.4.91")
        self.assertEqual(plugin["version"], "0.4.91")
        self.assertEqual(companion["interface"]["defaultPrompt"], plugin["extensions"]["com.openai"]["interface"]["defaultPrompt"])
        for relative in ("README.md", "START-HERE.md"):
            self.assertIn("插件包与 Skill 版本：**0.4.91**", (PLUGIN / relative).read_text(encoding="utf-8"))
        self.assertEqual(manifest["core_version"], "0.4.7")
        self.assertEqual(manifest["skill_version"], "0.4.91")
        self.assertIn("0.4.91", read("C2-Universal-Portable.md"))

    def test_plugin_identity_and_entry_prompts_remain_aligned(self):
        plugin = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
        companion = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        prompt = plugin["extensions"]["com.openai"]["interface"]["defaultPrompt"]
        self.assertEqual(plugin["name"], "srt-clip-c2")
        self.assertEqual(companion["displayName"], plugin["displayName"])
        self.assertEqual(plugin["skills"], "./skills")
        self.assertEqual(companion["interface"]["displayName"], plugin["extensions"]["com.openai"]["interface"]["displayName"])
        self.assertEqual(prompt, companion["interface"]["defaultPrompt"])
        self.assertEqual(prompt, json.loads(read("agents/openai.yaml").split("default_prompt: ", 1)[1].strip()))

    def test_product_then_opening_choice_and_independent_full_cuts_are_current(self):
        contract = read("references/runtime-contract.md")
        policy = read("references/clip-selection-policy.md")
        self.assertLess(contract.index("等待用户选择商品"), contract.index("确认后才为所选商品生成开头候选"))
        self.assertIn("全量识别潜在钩子", policy)
        self.assertIn("等待用户明确选择 1–3 个开头", policy)
        self.assertIn("默认两条视频是产出目标", policy)
        self.assertIn("候选不足两个、没有 3/3 候选或用户只选一个/三个时，不得凑数", policy)
        self.assertIn("用户实际选择几个开头，分别生成几条独立完整成片", policy)
        self.assertIn("每条成片先完整覆盖", policy)

    def test_dynamic_opening_rules_and_business_boundaries_remain(self):
        editorial = read("references/editorial-policy.md")
        final_check = read("references/final-check.md")
        self.assertIn("AI-First", read("references/runtime-contract.md"))
        self.assertIn("一个 AI", read("references/runtime-contract.md"))
        self.assertIn("动态顾客心理驱动", editorial)
        self.assertIn("开放观察角度", editorial)
        self.assertIn("全量识别潜在钩子", editorial)
        self.assertIn("不比较、评分或排名完整成片", editorial)
        self.assertIn("序号硬门", final_check)
        self.assertIn("不调用 Python、脚本或外部工具", final_check)

    def test_exact_prohibited_term_scope_and_five_part_output_remain(self):
        global_rules = read("references/global-rules.md")
        contract = read("references/runtime-contract.md")
        for term in ("羊毛", "皮草", "羊绒", "特殊动物绒", "全金纺半高领"):
            self.assertIn(term, global_rules)
        self.assertIn("不得扩大到未授权", global_rules)
        for title in ("一、文件解析结果", "二、商品识别", "三、最佳成片方案", "四、作品标题与话题", "五、原始 SRT 序号"):
            self.assertIn(title, contract)
        self.assertIn("不添加第六部分", contract)

    def test_runtime_bundle_hashes_and_source_map_are_current(self):
        manifest = json.loads(read("references/runtime-manifest.json"))
        self.assertTrue(manifest["source_map"])
        self.assertEqual(text_sha256(ROOT / manifest["runtime_file"]), manifest["runtime_sha256"])
        for source, digest in manifest["source_hashes"].items():
            self.assertEqual(text_sha256(ROOT / source), digest, source)

    def test_portable_is_generated_from_current_sources(self):
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        import build_portable
        self.assertEqual((ROOT / "C2-Universal-Portable.md").read_text(encoding="utf-8"), build_portable.build())

    def test_update_protocol_and_tests_are_not_runtime_load_requirements(self):
        manifest = json.loads(read("references/runtime-manifest.json"))
        self.assertNotIn("references/update-protocol.md", manifest["source_files"])
        self.assertNotIn("references/update-protocol.md", manifest["required_files"])
        history = PLUGIN / "docs/history/releases"
        self.assertFalse(list(history.glob("*.md")) if history.exists() else [])


if __name__ == "__main__":
    unittest.main()

