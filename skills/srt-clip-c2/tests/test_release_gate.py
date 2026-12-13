import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def from_codes(codes):
    return "".join(chr(value) for value in codes)
sys.path.insert(0, str(ROOT / "scripts"))
import release_gate


class ReleaseGateSemanticTests(unittest.TestCase):
    def test_release_target_matches_skill_version(self):
        self.assertEqual(release_gate.EXPECTED_SKILL, (ROOT / "VERSION").read_text(encoding="utf-8").strip())

    def test_historical_changelog_version_does_not_block_current_release(self):
        changelog = "## Skill / Plugin 0.4.88\nCurrent release.\n\n## Skill / Plugin 0.4.87\nPrevious release.\n\n## Skill / Plugin 0.4.86\nPrevious release.\n\n## Skill / Plugin 0.4.85\nPrevious release.\n\n## Skill / Plugin 0.4.82\nOlder release.\n\n## Skill / Plugin 0.4.74\nHistorical release.\n"
        current = release_gate.current_changelog_entry(changelog)
        self.assertIn("0.4.88", current)
        self.assertNotIn("0.4.77", current)
        self.assertNotIn("0.4.74", current)
        self.assertNotIn("0.4.70", current)
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_flags_retired_semantic_variants(self):
        from_codes = lambda codes: "".join(chr(value) for value in codes)
        stale_share = from_codes([22810, 24320, 22836, 20849, 35768, 20849, 20139, 21516, 19968, 26368, 20339, 38057, 23376])
        stale_cap = from_codes([20505, 36873, 26368, 22810, 23637, 31034, 19977, 20010])
        stale_auto = from_codes([65, 73, 40664, 35748, 33258, 21160, 36873, 25321, 20004, 20010, 36136, 37327, 21512, 26684, 30340, 29420, 31435, 24320, 22836])
        stale_hide = from_codes([26410, 36890, 36807, 30340, 20505, 36873, 30452, 25509, 28120, 27760])
        stale_fixed_order = from_codes([20869, 23481, 32467, 26500, 24517, 39035, 25353, 22266, 23450, 27169, 26495])
        for sample, label in (
            (stale_share, "hook_reuse"),
            (stale_cap, "candidate_display_cap"),
            (stale_auto, "automatic_opening_selection"),
            (stale_hide, "hide_failed_opening_candidate"),
            (stale_fixed_order, "fixed_block_order"),
        ):
            with self.subTest(label=label):
                self.assertEqual([item[1] for item in release_gate.semantic_conflicts(sample)], [label])

    def test_allows_user_owned_choice_and_value_filtered_display(self):
        current = "先全量识别潜在钩子，只展示仍具备实际选择价值的候选；有独立价值的未通过候选仍可展示。AI只推荐一个，之后等待用户选择1–3个开头，用户选择几个开头就生成几条独立成片。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_detects_unconditional_full_candidate_display(self):
        stale = "完整展示所有有开头价值的候选并只推荐一个。"
        self.assertEqual([item[1] for item in release_gate.semantic_conflicts(stale)], ["display_all_opening_candidates"])

    def test_blocks_automatic_opening_selection_and_failed_candidate_hiding(self):
        stale = (
            from_codes([65, 73, 33258, 21160, 36873, 25321, 20004, 20010, 24320, 22836, 12290]),
            from_codes([21482, 23637, 31034, 19977, 38382, 20840, 37096, 36890, 36807, 30340, 20505, 36873, 12290]),
            from_codes([26410, 20840, 37096, 36890, 36807, 30340, 20505, 36873, 30452, 25509, 38544, 34255, 12290]),
        )
        for sample in stale:
            with self.subTest(sample=sample):
                labels = [item[1] for item in release_gate.semantic_conflicts(sample)]
                self.assertTrue(any(label in {"automatic_opening_selection", "hide_failed_opening_candidate"} for label in labels))

    def test_negated_auto_selection_and_candidate_hiding_are_allowed(self):
        current = "不得自动选择或预选开头。仅因未通过而隐藏仍有独立选择价值的候选是错误的；不能只展示三问全部通过的候选。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_detects_retired_user_opening_choice_wording(self):
        # Human choice is now required; this method name is kept only for test compatibility.
        current = "用户选择后才开始正式成片编排。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_allows_current_opening_quality_and_body_reuse_rules(self):
        current = "AI只推荐一个最佳候选；用户选定后，每条成片从对应开头开始，主体内容可合理复用。默认两条只是产出目标。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_detects_mechanical_board_value_ranking(self):
        stale = "".join(chr(value) for value in [27491, 25991, 26495, 22359, 25353, 36141, 20080, 20215, 20540, 30001, 39640, 21040, 20302, 25490, 24207, 65292, 20215, 20540, 26368, 39640, 30340, 26495, 22359, 22266, 23450, 25918, 22312, 24320, 22836, 20043, 21518, 12290])
        self.assertEqual([item[1] for item in release_gate.semantic_conflicts(stale)], ["mechanical_board_value_order"])

    def test_allows_continuity_first_progressive_purchase_value(self):
        current = "各成片按整片连贯性优先动态编排，保持观看动力并让购买价值自然递进。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_allows_negated_fixed_template_prohibition(self):
        current = "不得按固定成交模板排列正文；正文根据真实购买信息动态组织。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_unrelated_negation_does_not_hide_a_retired_candidate_cap(self):
        stale = "候选最多展示" + "3" + "个。不得改写原话。"
        self.assertEqual([item[1] for item in release_gate.semantic_conflicts(stale)], ["candidate_display_cap"])

    def test_detects_retired_duration_and_closing_activity_rules_in_plain_chinese(self):
        samples = (
            ("旧口径要求超过" + "两分钟" + "之后才可以删减。", "duration_cap"),
            ("福利仍在活动期，所以" + "可以留在最后。", "closing_activity_exception"),
            ("Skill / Plugin 0.4." + "44", "stale_version"),
        )
        for text, expected in samples:
            with self.subTest(expected=expected):
                self.assertEqual([item[1] for item in release_gate.semantic_conflicts(text)], [expected])

    def test_detects_retired_whole_clip_speed_and_hook_only_variants(self):
        samples = (
            "全片按原素材 " + "１．０ " + "倍速估算。",
            "全片统一按 " + "1.2 " + "倍速估算.",
            "估时用 " + "1.0" + "x。",
            "1.2 倍速" + "只用于开头吸引力参考。",
            "仅" + "开" + "头" + "使用 1.2 倍速。",
            "The " + "1.2x reference applies " + "on" + "ly to the opening.",
            'selection.get("full_clip_playback_speed", ' + "1." + "0)",
        )
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertEqual([item[1] for item in release_gate.semantic_conflicts(sample)], ["retired_duration_speed"])
        current = "全片按 1.5 倍速估算。开头 1.5 倍速对应的 3 秒和 7.5 秒只作吸引力参考。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_allows_current_rule_that_explicitly_rejects_activity_exceptions(self):
        current = "活动有效期或活动素材需求不构成例外。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_stale_runtime_policy_markers_are_blocked(self):
        stale_markers = ("0.4." + "43", "old-" + "dictionary", "第三" + "阶段")
        for marker in stale_markers:
            with self.subTest(marker=marker), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                reference = root / "skills" / "srt-clip-c2" / "references" / "runtime-manifest.json"
                reference.parent.mkdir(parents=True)
                reference.write_text(json.dumps({"source_files": ["references/editorial-policy.md"], "runtime_file": "references/runtime-current.md", "summary_files": []}), encoding="utf-8")
                skill = reference.parent.parent
                (skill / "references/editorial-policy.md").write_text("active rule: " + marker, encoding="utf-8")
                (skill / "references/runtime-current.md").write_text("current runtime", encoding="utf-8")
                (skill / "SKILL.md").write_text("entry", encoding="utf-8")
                with patch.object(release_gate, "PLUGIN_ROOT", root), patch.object(release_gate, "SKILL_ROOT", skill):
                    with self.assertRaisesRegex(ValueError, "stale"):
                        release_gate.assert_no_historical_package_files()

    def test_inactive_historical_material_does_not_block_current_runtime(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "skills" / "srt-clip-c2"
            refs = skill / "references"
            refs.mkdir(parents=True)
            (root / "archive" / "old-rules").mkdir(parents=True)
            (root / "archive" / "old-rules" / "editorial-policy.md").write_text("old auto-select rule", encoding="utf-8")
            manifest = {"source_files": ["references/editorial-policy.md"], "runtime_file": "references/runtime-current.md", "summary_files": [], "optional_summary_files": []}
            (refs / "runtime-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (refs / "editorial-policy.md").write_text("current user-owned rule", encoding="utf-8")
            (refs / "runtime-current.md").write_text("current runtime", encoding="utf-8")
            (skill / "SKILL.md").write_text("entry", encoding="utf-8")
            (root / "CHANGELOG.md").write_text(f"## Skill / Plugin {release_gate.EXPECTED_SKILL}\n\ncurrent\n\n## Skill / Plugin 0.4.42\n\narchived", encoding="utf-8")
            with patch.object(release_gate, "PLUGIN_ROOT", root), patch.object(release_gate, "SKILL_ROOT", skill):
                release_gate.assert_no_historical_package_files()

    def test_active_runtime_cannot_reference_historical_material(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            skill = root / "skills" / "srt-clip-c2"
            refs = skill / "references"
            refs.mkdir(parents=True)
            manifest = {"source_files": ["archive/editorial.md"], "runtime_file": "references/runtime-current.md", "summary_files": []}
            (refs / "runtime-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            (refs / "runtime-current.md").write_text("current runtime", encoding="utf-8")
            (skill / "SKILL.md").write_text("entry", encoding="utf-8")
            with patch.object(release_gate, "PLUGIN_ROOT", root), patch.object(release_gate, "SKILL_ROOT", skill):
                with self.assertRaisesRegex(ValueError, "active runtime"):
                    release_gate.assert_no_historical_package_files()

    def test_semantic_scan_excludes_gitignored_superpowers_work_notes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / ".superpowers" / "sdd").mkdir(parents=True)
            note = root / ".superpowers" / "sdd" / "old-note.md"
            note.write_text("local working note", encoding="utf-8")
            readme = root / "README.md"
            readme.write_text("release source", encoding="utf-8")
            with patch.object(release_gate, "PLUGIN_ROOT", root):
                paths = release_gate.semantic_surface_paths()
            self.assertIn(readme, paths)
            self.assertNotIn(note, paths)

    def test_current_changelog_keeps_current_release_first_and_can_retain_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "CHANGELOG.md").write_text(f"## Skill / Plugin {release_gate.EXPECTED_SKILL}\n\nCurrent.\n\n## Skill / Plugin 0.4.46\n\nHistorical.\n", encoding="utf-8")
            skill = root / "skills" / "srt-clip-c2"
            refs = skill / "references"
            refs.mkdir(parents=True)
            (refs / "runtime-manifest.json").write_text(json.dumps({"source_files": [], "runtime_file": "references/runtime-current.md", "summary_files": []}), encoding="utf-8")
            (refs / "runtime-current.md").write_text("current", encoding="utf-8")
            (skill / "SKILL.md").write_text("entry", encoding="utf-8")
            with patch.object(release_gate, "PLUGIN_ROOT", root), patch.object(release_gate, "SKILL_ROOT", skill):
                release_gate.assert_no_historical_package_files()


if __name__ == "__main__":
    unittest.main()

