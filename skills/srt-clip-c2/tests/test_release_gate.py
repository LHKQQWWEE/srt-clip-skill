import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import release_gate


class ReleaseGateSemanticTests(unittest.TestCase):
    def test_release_target_matches_skill_version(self):
        self.assertEqual(release_gate.EXPECTED_SKILL, (ROOT / "VERSION").read_text(encoding="utf-8").strip())

    def test_flags_retired_semantic_variants(self):
        from_codes = lambda codes: "".join(chr(value) for value in codes)
        stale_share = from_codes([22810, 24320, 22836, 20801, 35768, 20849, 20139, 21516, 19968, 26368, 20339, 38057, 23376])
        stale_cap = from_codes([20505, 36873, 26368, 22810, 23637, 31034, 19977, 20010])
        stale_user_choice = from_codes([31561, 24453, 29992, 25143, 20174, 20505, 36873, 20013, 36873, 25321, 24320, 22836])
        stale_fixed_order = from_codes([20869, 23481, 32467, 26500, 24517, 39035, 25353, 22266, 23450, 27169, 26495])
        for sample, label in (
            (stale_share, "hook_reuse"),
            (stale_cap, "candidate_display_cap"),
            (stale_user_choice, "user_opening_selection"),
            (stale_fixed_order, "fixed_block_order"),
        ):
            with self.subTest(label=label):
                self.assertEqual([item[1] for item in release_gate.semantic_conflicts(sample)], [label])

    def test_allows_current_automatic_selection_and_body_reuse_rules(self):
        current = "AI 默认自动选择两个质量合格的独立开头。主体内容可合理复用，但每条成片仍从对应开头开始。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_detects_retired_user_opening_selection_gate(self):
        stale = "".join(chr(value) for value in [23637, 31034, 20840, 37096, 21512, 26684, 24320, 22836, 20505, 36873, 21518, 31561, 24453, 29992, 25143, 36873, 25321, 65292, 25104, 29255, 25968, 30001, 29992, 25143, 25152, 36873, 24320, 22836, 25968, 37327, 20915, 23450, 12290])
        self.assertEqual(
            [item[1] for item in release_gate.semantic_conflicts(stale)],
            ["user_opening_selection"],
        )

    def test_detects_current_legacy_user_opening_choice_wording(self):
        legacy_three = "用户最多选择" + "三个"
        legacy_after_choice = "用户选择" + "后，每个已选开头各生成一条完整成片。"
        legacy_choice_count = "用户最多选择" + "三个，选择几个就各生成一条独立成片。"
        legacy_selected_opener = "每条从对应" + "用户所选开头开始。"
        samples = (
            "完整读取后展示所有合格候选，" + legacy_three + "；超出时暂停并要求重选。",
            legacy_after_choice,
            legacy_choice_count,
            legacy_selected_opener,
        )
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertIn(
                    "user_opening_selection",
                    [item[1] for item in release_gate.semantic_conflicts(sample)],
                )

    def test_allows_automatic_quality_gated_two_openings(self):
        current = "AI 自动选择两条质量合格的独立开头；候选不足两条时按现有数量成片，不为凑数降低门槛。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_detects_mechanical_board_value_ranking(self):
        stale = "".join(chr(value) for value in [27491, 25991, 26495, 22359, 25353, 36141, 20080, 20215, 20540, 30001, 39640, 21040, 20302, 25490, 24207, 65292, 20215, 20540, 26368, 39640, 30340, 26495, 22359, 22266, 23450, 25918, 22312, 24320, 22836, 20043, 21518, 12290])
        self.assertEqual(
            [item[1] for item in release_gate.semantic_conflicts(stale)],
            ["mechanical_board_value_order"],
        )

    def test_allows_continuity_first_progressive_purchase_value(self):
        current = "各成片按整片连贯性优先动态编排，保持观看动力并让购买价值自然递进。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_allows_negated_fixed_template_prohibition(self):
        current = "不得按固定成交模板排列正文；正文根据真实购买信息动态组织。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_unrelated_negation_does_not_hide_a_retired_candidate_cap(self):
        stale = "候选最多展示" + "3" + "个。不得改写原话。"
        self.assertEqual(
            [item[1] for item in release_gate.semantic_conflicts(stale)],
            ["candidate_display_cap"],
        )

    def test_detects_retired_duration_and_closing_activity_rules_in_plain_chinese(self):
        samples = (
            ("旧口径要求超过" + "两分钟" + "之后才可以删减。", "duration_cap"),
            ("福利仍在活动期，所以" +
             "可以留在最后。", "closing_activity_exception"),
            ("Skill / Plugin 0.4." + "44", "stale_version"),
        )
        for text, expected in samples:
            with self.subTest(expected=expected):
                self.assertEqual([item[1] for item in release_gate.semantic_conflicts(text)], [expected])

    def test_detects_retired_whole_clip_speed_and_hook_only_variants(self):
        samples = (
            "全片按原素材 " + "１．０ " + "倍速估算。",
            "估时用 " + "1.0" + "x。",
            "1.2 倍速" + "只用于开头吸引力参考。",
            "仅" + "开" + "头" + "使用 1.2 倍速。",
            "The " + "1.2x reference applies " + "on" + "ly to the opening.",
            'selection.get("full_clip_playback_speed", ' + "1." + "0)",
        )
        for sample in samples:
            with self.subTest(sample=sample):
                self.assertEqual([item[1] for item in release_gate.semantic_conflicts(sample)], ["retired_duration_speed"])
        current = "全片按 1.2 倍速估算。开头 1.2 倍速对应的 2.4 秒和 6 秒只作吸引力参考。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_allows_current_rule_that_explicitly_rejects_activity_exceptions(self):
        current = "活动有效期或活动素材需求不构成例外。"
        self.assertEqual(release_gate.semantic_conflicts(current), [])

    def test_stale_runtime_policy_markers_are_blocked(self):
        stale_markers = ("0.4." + "43", "old-" + "dictionary", "第三" + "阶段")
        for marker in stale_markers:
            with self.subTest(marker=marker), tempfile.TemporaryDirectory() as directory:
                root = Path(directory)
                reference = root / "skills" / "srt-clip-c2" / "references" / "global-rules.md"
                reference.parent.mkdir(parents=True)
                reference.write_text("retired marker: " + marker, encoding="utf-8")
                with patch.object(release_gate, "PLUGIN_ROOT", root):
                    with self.assertRaisesRegex(ValueError, "stale"):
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

    def test_empty_acceptance_directory_is_not_historical_content(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs" / "acceptance").mkdir(parents=True)
            with patch.object(release_gate, "PLUGIN_ROOT", root):
                release_gate.assert_no_historical_package_files()

    def test_stale_phase_plan_is_blocked_from_current_release_source(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            plan = root / "docs" / "superpowers" / "plans" / "2026-11-27-c2-phase3.md"
            plan.parent.mkdir(parents=True)
            plan.write_text("Target Skill 0.4." + "44; old duration policy.", encoding="utf-8")
            with patch.object(release_gate, "PLUGIN_ROOT", root):
                with self.assertRaisesRegex(ValueError, "historical"):
                    release_gate.assert_no_historical_package_files()

    def test_current_changelog_rejects_old_version_history(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "CHANGELOG.md").write_text(
                "# Current release\n\n## Skill / Plugin 0.4.63\n\nCurrent.\n\n## Skill / Plugin 0.4." + "46\n\nOld.\n",
                encoding="utf-8",
            )
            with patch.object(release_gate, "PLUGIN_ROOT", root):
                with self.assertRaisesRegex(ValueError, "historical"):
                    release_gate.assert_no_historical_package_files()


if __name__ == "__main__":
    unittest.main()
