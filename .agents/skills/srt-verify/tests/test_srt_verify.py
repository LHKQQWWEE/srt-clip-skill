import importlib.util
from pathlib import Path
import sys

import unittest


SCRIPT = Path(__file__).parents[1] / "scripts" / "srt_verify.py"


def api():
    assert SCRIPT.exists(), "srt_verify.py has not been implemented"
    spec = importlib.util.spec_from_file_location("srt_verify", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def segment(target, source_ids, **extra):
    value = {
        "target_text": target,
        "source_ids": source_ids,
        "candidate_ranges": [source_ids] if source_ids else [],
        "match_basis": "text_and_context",
        "context_ids": [],
        "match_evidence": "目标措辞和字幕上下文共同指向该位置。",
        "semantic_confirmed": True,
        "unique": True,
        "source_range_confirmed": True,
        "difference_note": "",
    }
    value.update(extra)
    return value


def plan(segments, **extra):
    value = {
        "title_topics": {
            "title": "示例作品标题",
            "topics": ["#话题一", "#话题二", "#话题三", "#话题四", "#话题五"],
        },
        "segments": segments,
    }
    value.update(extra)
    return value


class VerifyTests(unittest.TestCase):
  def test_parses_numbered_txt_duration_and_preserves_original_ids(self):
    mod = api()
    cues = mod.parse_transcript("【字幕列表】\n1 0.76 超细琢\n2 1.001 我跟你们说吧")
    self.assertEqual([(cue.id, cue.text, cue.duration) for cue in cues], [("1", "超细琢", 0.76), ("2", "我跟你们说吧", 1.001)])


  def test_rejects_unrecognized_txt_lines_instead_of_silently_dropping_them(self):
    mod = api()
    with self.assertRaisesRegex(ValueError, "Malformed numbered TXT line 3"):
      mod.parse_transcript("【字幕列表】\n1 0.76 已识别字幕\n这一行格式损坏")


  def test_parses_srt_and_calculates_original_duration(self):
    mod = api()
    cues = mod.parse_transcript(
        "1\n00:00:00,000 --> 00:00:01,250\n第一句。\n\n"
        "2\n00:00:01,250 --> 00:00:02,000\n第二句！"
    )
    self.assertEqual([cue.id for cue in cues], ["1", "2"])
    self.assertEqual([cue.duration for cue in cues], [1.25, 0.75])


  def test_normalization_ignores_spacing_and_punctuation_only(self):
    mod = api()
    self.assertEqual(mod.normalize_text("嗯，立裁！ A B"), "嗯立裁ab")
    self.assertEqual(mod.similarity("嗯，立裁！ A B", "嗯 立裁 ab"), 100.0)


  def test_similarity_is_normalized_character_edit_similarity_not_accuracy(self):
    mod = api()
    self.assertAlmostEqual(mod.similarity("abcdef", "abcdeg"), 83.33, delta=0.01)


  def test_success_lists_ids_in_target_order_and_sums_selected_durations(self):
    mod = api()
    cues = mod.parse_transcript("1 2.0 B\n2 1.0 A")
    mapping = plan([
            segment("A", ["2"], context_ids=["1"]),
            segment("B", ["1"], context_ids=["2"]),
        ])
    result = mod.validate_match(cues, "A，B", mapping)
    self.assertIs(result["ok"], True)
    self.assertEqual(result["sequence_numbers"], "2,1")
    self.assertEqual(result["cue_count"], 2)
    self.assertAlmostEqual(result["duration_seconds"], 3.0)


  def test_unresolved_segment_keeps_other_matched_cues_and_lists_candidates(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 setup\n2 1.0 same\n3 1.0 other\n4 1.0 same\n5 0.5 tail")
    unresolved = segment(
        "same",
        [],
        candidate_ranges=[["2"], ["4"]],
        match_status="unresolved",
        match_basis="unresolved",
        context_ids=["1", "3"],
        match_evidence="两处都在讨论同款，现有上下文不足以区分。",
        review_note="补充更长的前后文或听原音后再定。",
    )
    result = mod.validate_match(cues, "same tail", plan([unresolved, segment("tail", ["5"], context_ids=["4"])]))
    self.assertIs(result["ok"], True)
    self.assertIs(result["match_complete"], False)
    self.assertEqual(result["sequence_numbers"], "5")
    self.assertEqual(result["cue_count"], 1)
    self.assertEqual(result["unresolved_segments"][0]["source_candidates"][0]["source_ids"], ["2"])


  def test_likely_candidate_is_in_sequence_and_marked_for_audio_review(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 start\n2 1.0 repeated phrase\n3 1.0 follow-up\n4 1.0 repeated phrase\n5 1.0 other")
    item = segment(
        "repeated phrase",
        ["4"],
        candidate_ranges=[["2"], ["4"]],
        match_status="likely",
        match_basis="context",
        context_ids=["3", "5"],
        match_evidence="第四条后接用户目标中紧邻的后续话题，较第二条更吻合。",
        review_note="第二条也是候选，建议听原音确认。",
    )
    result = mod.validate_match(cues, "repeated phrase", plan([item]))
    self.assertIs(result["ok"], True)
    self.assertIs(result["match_complete"], True)
    self.assertEqual(result["sequence_numbers"], "4")
    self.assertEqual(result["review_segments"][0]["review_note"], "第二条也是候选，建议听原音确认。")


  def test_unresolved_segment_without_candidates_does_not_block_output(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 unrelated cue")
    item = segment(
        "no plausible match",
        [],
        candidate_ranges=[],
        match_status="unresolved",
        match_basis="unresolved",
        context_ids=[],
        match_evidence="完整源字幕中没有相邻话题或相近复述可用于定位。",
        review_note="需要更多上下文才能继续搜索。",
    )
    result = mod.validate_match(cues, "no plausible match", plan([item]))
    self.assertIs(result["ok"], True)
    self.assertFalse(result["match_complete"])
    self.assertNotIn("sequence_numbers", result)
    self.assertEqual(result["unresolved_segments"][0]["source_candidates"], [])


  def test_legacy_unconfirmed_candidate_is_kept_as_likely(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 phrase\n2 1.0 follow up")
    item = segment("phrase", ["1"], unique=False, context_ids=["2"])
    result = mod.validate_match(cues, "phrase", plan([item]))
    self.assertIs(result["ok"], True)
    self.assertEqual(result["segment_diagnostics"][0]["match_status"], "likely")
    self.assertEqual(result["sequence_numbers"], "1")


  def test_title_topics_require_one_title_and_exactly_five_hashtags(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 matched")
    result = mod.validate_match(
        cues,
        "matched",
        plan([segment("matched", ["1"])], title_topics={"title": "标题", "topics": ["#一", "二", "#三", "#四"]}),
    )
    self.assertIs(result["ok"], True)
    self.assertIs(result["title_topics_valid"], False)
    self.assertEqual(result["sequence_numbers"], "1")
    self.assertTrue(any("five" in warning.lower() or "五" in warning for warning in result["warnings"]))


  def test_each_topic_is_one_nonempty_hashtag(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 matched")
    topics = ["#一", "二", "#三", "#四", "#五"]
    result = mod.validate_match(
        cues,
        "matched",
        plan([segment("matched", ["1"])], title_topics={"title": "标题", "topics": topics}),
    )
    self.assertIs(result["ok"], True)
    self.assertIs(result["title_topics_valid"], False)
    self.assertEqual(result["sequence_numbers"], "1")
    self.assertTrue(any("hashtag" in warning.lower() for warning in result["warnings"]))


  def test_nonstring_title_is_reported_without_blocking_sequence(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 matched")
    result = mod.validate_match(
        cues,
        "matched",
        plan([segment("matched", ["1"])], title_topics={"title": 123, "topics": ["#一", "#二", "#三", "#四", "#五"]}),
    )
    self.assertIs(result["ok"], True)
    self.assertIs(result["title_topics_valid"], False)
    self.assertEqual(result["sequence_numbers"], "1")


  def test_text_difference_without_note_warns_but_keeps_contextual_match(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 揣手手\n2 1.0 今天穿起来暖和")
    item = segment("穿手绳", ["1"], context_ids=["2"], match_basis="context")
    result = mod.validate_match(cues, "穿手绳", plan([item]))
    self.assertIs(result["ok"], True)
    self.assertEqual(result["sequence_numbers"], "1")
    self.assertTrue(any("difference" in warning.lower() or "ASR" in warning for warning in result["warnings"]))


  def test_missing_target_text_coverage_blocks_all_ids(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 first\n2 1.0 second")
    mapping = plan([segment("first", ["1"], context_ids=["2"])])
    result = mod.validate_match(cues, "first second", mapping)
    self.assertIs(result["ok"], False)
    self.assertNotIn("sequence_numbers", result)
    self.assertIs(result["target_copy_segmentation_complete"], False)
    self.assertNotIn("target_coverage_percent", result)
    self.assertTrue(any("coverage" in reason.lower() for reason in result["blockers"]))


  def test_similarity_thresholds_do_not_decide_whether_a_match_passes(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 abcdef\n2 1.0 next cue")
    item = segment("abcdeg", ["1"], context_ids=["2"], match_basis="text_and_context", match_evidence="局部转写差异可由完整话轮和相邻语义确认。", difference_note="目标和字幕各有一处同音转写差异。")
    result = mod.validate_match(cues, "abcdeg", plan([item]))
    self.assertIs(result["ok"], True)
    self.assertLess(result["segment_diagnostics"][0]["similarity"], 95)


  def test_low_similarity_context_match_passes_with_original_target_preserved(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 这里有个口袋\n2 1.0 里面可以揣手手，今天穿起来暖和\n3 1.0 哎呀暖和呀")
    target = "这里有口袋，里面可以穿手绳，真暖和。"
    item = segment(
        "里面可以穿手绳，",
        ["2"],
        match_basis="context",
        context_ids=["1", "3"],
        match_evidence="前后都在说明口袋和保暖，唯一对应这段口袋讲解。",
        difference_note="目标和 TXT 对口袋处有转写差异；该整条字幕还多出‘今天穿起来暖和’，保留目标原文并以 TXT 序号定位。",
    )
    mapping = plan([
            segment("这里有口袋，", ["1"], context_ids=["2"], difference_note="TXT 多了语气助词‘个’。"),
            item,
            segment("真暖和。", ["3"], context_ids=["2"], difference_note="TXT 多了语气词‘哎呀’。"),
        ])
    result = mod.validate_match(cues, target, mapping)
    self.assertIs(result["ok"], True)
    self.assertEqual(mapping["segments"][1]["target_text"], "里面可以穿手绳，")


  def test_context_can_disambiguate_repeated_text_candidates(self):
    mod = api()
    cues = mod.parse_transcript(
        "1 1.0 外套拉开拉链\n2 1.0 里面可以揣手手\n3 1.0 这件很暖和\n"
        "4 1.0 我们换个颜色\n5 1.0 里面可以揣手手\n6 1.0 看一下袖口"
    )
    item = segment(
        "里面可以穿手绳",
        ["2"],
        candidate_ranges=[["2"], ["5"]],
        match_basis="context",
        context_ids=["1", "3"],
        match_evidence="第一个候选前后都在讲外套口袋和保暖，第二个候选在换色话题中。",
        difference_note="‘穿手绳’与 TXT 的‘揣手手’存在转写差异。",
    )
    result = mod.validate_match(cues, item["target_text"], plan([item]))
    self.assertIs(result["ok"], True)
    self.assertEqual(result["sequence_numbers"], "2")


  def test_context_evidence_must_reference_existing_source_cues(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 setup\n2 1.0 target\n3 1.0 ending")
    item = segment("target", ["2"], match_basis="context", context_ids=["99"], match_evidence="前后语义连续。")
    result = mod.validate_match(cues, "target", plan([item]))
    self.assertIs(result["ok"], False)
    self.assertNotIn("sequence_numbers", result)


  def test_context_evidence_must_be_adjacent_to_selected_range(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 old topic\n2 1.0 intervening topic\n3 1.0 target\n4 1.0 ending")
    item = segment("target", ["3"], match_basis="context", context_ids=["1"], match_evidence="语境可确认。")
    result = mod.validate_match(cues, "target", plan([item]))
    self.assertIs(result["ok"], False)
    self.assertNotIn("sequence_numbers", result)


  def test_user_confirmation_must_identify_the_selected_source_ids(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 selected phrase")
    item = segment(
        "selected phrase",
        ["1"],
        match_basis="user_confirmed",
        user_confirmation="按 TXT",
    )
    result = mod.validate_match(cues, "selected phrase", plan([item]))
    self.assertIs(result["ok"], False)
    self.assertNotIn("sequence_numbers", result)
    item["user_confirmation_source_ids"] = ["1"]
    item["user_confirmation"] = "这句采用 TXT 第 1 条"
    result = mod.validate_match(cues, "selected phrase", plan([item]))
    self.assertIs(result["ok"], True)


  def test_95_percent_similarity_does_not_auto_resolve_ambiguous_candidate(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 abcdefghij\n2 1.0 abcdefghij")
    item = segment(
        "abcdefghij", [], candidate_ranges=[["1"], ["2"]], match_status="unresolved",
        match_basis="unresolved", context_ids=["1", "2"],
        match_evidence="两条原文相同，当前没有足以区分的上下文。", review_note="",
    )
    result = mod.validate_match(cues, "abcdefghij", plan([item]))
    self.assertIs(result["ok"], True)
    self.assertFalse(result["match_complete"])
    self.assertNotIn("sequence_numbers", result)


  def test_similarity_diagnostic_is_labeled_as_candidate_search_only(self):
    mod = api()
    cues = mod.parse_transcript("1 1.0 exact wording")
    result = mod.validate_match(cues, "exact wording", plan([segment("exact wording", ["1"])]))
    self.assertIs(result["ok"], True)
    diagnostic = result["segment_diagnostics"][0]
    self.assertEqual(diagnostic["similarity_use"], "candidate search only; never an automatic pass or blocker")
    self.assertNotIn("threshold_sweep", result)


  def test_final_sequence_section_matches_srt_copy_delivery_format(self):
    skill_path = SCRIPT.parents[1] / "SKILL.md"
    skill = skill_path.read_text(encoding="utf-8")
    self.assertIn("以连续上下文判断口播是否对应", skill)
    self.assertIn("单段待确认不阻断其他已定位内容", skill)
    self.assertIn("### 四、作品标题与话题", skill)
    self.assertIn("每个目标方案恰好一个作品标题和五个话题", skill)
    self.assertIn("created-by-me-remote", skill)
    self.assertIn("runtime-current.md", skill)
    self.assertIn("### 五、原始 SRT 序号", skill)
    self.assertIn("半角逗号分隔且无空格", skill)
    self.assertIn("方案放在同一个文本代码框中", skill)
    self.assertIn("代码框内仅放序号", skill)
    self.assertIn("本部分必须是整份回复的最后一节", skill)
    self.assertIn("阻断时不得生成“### 五、原始 SRT 序号”部分或序号代码框", skill)
    sequence_section = skill.index("### 五、原始 SRT 序号")
    self.assertLess(skill.index("**字幕数量：**"), sequence_section)
    self.assertLess(skill.index("**原始累计时长：**"), sequence_section)


if __name__ == "__main__":
    unittest.main(verbosity=2)
