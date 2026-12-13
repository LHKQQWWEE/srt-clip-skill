## Skill / Plugin 0.4.88 / Core 0.4.7

- 统一指定开头的运行表述：只有未触发连续性风险时才直接锁定并跳过候选。
- 出现多处大跨度/逆序跳段风险时，先提醒并暂停成片；指定字幕、真实序号和句序原样保留为一个候选，其他候选独立搜索，按正常规则筛选、比较、建议并等用户选择。
- 同步运行入口、摘要、插件短提示、质量验收、回归用例和镜像，重建生成文件。

## Skill / Plugin 0.4.87 / Core 0.4.7

- Correct the continuity-risk exception: pause direct compilation and enter the normal opening-candidate stage.
- Preserve the user-specified opening's exact subtitles, cue numbers, and internal order as one candidate; search other openings independently from the full target-product source.
- Explicitly prohibit reordering the specified cues to manufacture a lower-jump candidate; wait for the user's choice before compiling.
- Update continuity and specified-opening regression cases for the corrected behavior.

## Skill / Plugin 0.4.86 / Core 0.4.7

- Add a continuity-risk exception for user-specified openings that require multiple large or reverse source jumps: report the source sequence, offer evidence-based alternatives, recommend one, and wait for the user's choice.
- Keep ordinary specified openings directly locked; subtitle line breaks and isolated small gaps do not trigger the exception. Text-only inputs report possible visual discontinuity without claiming video verification.
- Add Manhattan Night regression coverage for #81 → #66 → #159 and a contiguous-opening control.

## Skill / Plugin 0.4.85 / Core 0.4.7

- Fix multi-turn opening references: “按我发的开头” now resolves the unique earlier user-provided script instead of reopening candidate selection.
- Correct the real SRT regression mapping to #81–92 and #95–96, excluding unrequested cues #93–94.
- Add cross-turn clarification rules and preserve existing C2 compilation, product attribution, compliance, and delivery behavior.

## Skill / Plugin 0.4.84 / Core 0.4.7

- Added context-aware opening intent recognition for a standalone product script that uniquely maps to the named target product. Preserved explicit review/reference/body and AI-selected-opening requests as separate paths.
- Added regression coverage for the original #81–96 color-script case, unspecified openings, explicit alternate intent, and ambiguous source matches.

## Skill / Plugin 0.4.83 / Core 0.4.7

- Expanded opening discovery with open-ended story, scene, identity, relationship, effect, sensory, decision-friction, convenience, contrast, curiosity, and product-feature examples. Added flexible entry-angle labels and prohibited inferring lasting preferences from a restricted candidate choice.
- Clarified the three questions: self-insertion is optional, genuine story/scene/value continuation can sustain Q2, and independence from removed context does not require naming the product or completing the pitch in the first line. Core 0.4.7 and unrelated rules remain unchanged.

## Skill / Plugin 0.4.82 / Core 0.4.7

- Aligned dual-mode regression expectations with the scanner’s actual cue-level result shape and final-check wording. Material gate behavior remains unchanged.

## Skill / Plugin 0.4.81 / Core 0.4.7

- Corrected the real-source regression fixture separator and aligned the animal-fur assertion with the exact registered rule wording; expanded OFF/ON isolation expectations. Runtime behavior remains unchanged from 0.4.80.

## Skill / Plugin 0.4.80 / Core 0.4.7

- Added a single material-compliance gate, default OFF; explicit one-task and persistent user instructions determine scope. Existing direct material terms and registered animal-fur rules remain intact and run when ON.
- Kept title/topic field restrictions, absolute claims, quality promises, link/entry, and promotion checks independent. Added regressions for the material switch and real-source 1474-cue baseline.

## Skill / Plugin 0.4.79 / Core 0.4.7

- Corrected the OM-06 real-source regression record from 706 to 703 cues to match the verified source; no opening-mode behavior changed.

## Skill / Plugin 0.4.78 / Core 0.4.7

- Added automatic opening-mode routing: unspecified openings retain candidate screening, the three questions, AI recommendation, and user choice; explicitly specified openings are located and locked without opening-quality review or a second choice.
- Both modes share the existing full-cut compiler, product attribution, compliance, timing, final check, and five-part output; Core and unrelated business rules are unchanged.

## Skill / Plugin 0.4.77 / Core 0.4.7

- Added `貂` as a global direct literal ban. Any occurrence is blocked, including `仿貂`; the word itself is not exempted by synthetic-material context.
- Updated focused prohibited-term regressions and synchronized generated runtime artifacts and mirrors.

## Skill / Plugin 0.4.76 / Core 0.4.7

- Added default-unverified handling for explicit animal-fur material claims, with context checks for natural descriptors and a clear exemption from false positives for explicitly faux or synthetic materials.
- Restricted “翡翠” to generated title and topic fields; body text remains available.
- Refreshed the versioned runtime, summary, manifest, portable package, mirrored Skill, and focused regressions.

## Skill / Plugin 0.4.75 / Core 0.4.7

- Strengthened product attribution for garment details, wear experiences, outfit effects, and category or seasonal demand. Final cuts now recheck each claim's owner and scope in playback order.
- Added source-backed Normandie regressions for the unidentified button detail, category demand after reordering, outfit and outer-layer attribution, and clearly named product claims.
- Corrected unsupported attribution in the earlier fixture, rebuilt generated files, and synchronized the current private plugin and repository source.

## Skill / Plugin 0.4.74 / Core 0.4.7

- Corrected the real-material replay for A #309–313: the continuation is pending until its unclear transcript/audio is verified; cue start time alone does not prove the Q2 payoff.
- Rebuilt the derived mirror, runtime, summary, portable file, and release packages from the current source; no business-policy, Core, architecture, plugin identity, permissions, or unique-entry changes.

## Skill / Plugin 0.4.73 / Core 0.4.7

- Corrected the #479–484 first-five-second regression using actual cue-duration accumulation: the warmth result starts at about 4.69 seconds of playback and is not delivered within the first five seconds.
- Added a targeted assertion and refreshed the real-material replay; business rules, Core, runtime architecture, permissions, and unique trigger remain unchanged.

## Skill / Plugin 0.4.72 / Core 0.4.7

- Corrected release package overlay handling and removed stale `.agents/` duplicate paths from the active plugin release.
- No Core, business-rule, runtime architecture, permission, or trigger changes in this repackaging.

# C2 Universal Current Release

## Skill / Plugin 0.4.71 / Core 0.4.7

- Refined opening selection: fully identify potential hooks, then filter for actual stranger-viewer interest and target-product direction.
- Added minimum-sufficient core-hook and necessary-continuation handling; first 2 seconds and first 5 seconds are judged from the actual planned playback.
- Kept the existing three questions and user choice, while showing only candidates with real selection value. Independent pending or failed candidates may still be shown; no candidate quota was added.
- Added four real-material regression replays for 3,334 source cues, including the pants-versus-shoes interest correction. These are semantic text reviews, not evidence of platform performance.
- Core 0.4.7 and unrelated body, promotion, compliance, timing, output, and execution rules remain unchanged.

## Skill / Plugin 0.4.70 / Core 0.4.7
- Replaced the opening review with three new questions and clarified the 2-second attraction and 5-second continuity judgments.
- Made suspense optional; updated viewer-centered emotion, complete-opening comparison, and honest weak-material handling.
- Synced final checks, launch summaries, tests, runtime, manifest, mirror, portable package, and plugin prompt. No body/promotion business rules changed.
- Text-editing judgments do not establish real platform retention, watch-time, click, or conversion lift.

## Skill / Plugin 0.4.69 / Core 0.4.7
- Updated the development helper guide to match the 1.5x whole-cut speed. No business rules changed.

## Skill / Plugin 0.4.68 / Core 0.4.7
- Aligned regression expectations with 1.5x playback and 3/7.5-second opening references. No business rules changed.

## Skill / Plugin 0.4.67 / Core 0.4.7
- Corrected the 1.5x release-gate pattern composition. No additional business rules changed.

## Skill / Plugin 0.4.66 / Core 0.4.7
- Unified playback speed across the whole cut at 1.5x and updated duration conversions. No other business rules changed.

## Skill / Plugin 0.4.65 / Core 0.4.7
- Release-integrity patch: align companion manifest serialization with the installed plugin, then refresh generated hashes and mirrors. No business rules changed.

# C2 Universal Current Release

## Skill / Plugin 0.4.64 / Core 0.4.7

- Separated opening-value candidate identification from the unchanged three-question quality review; every candidate is reviewed independently and remains visible with an honest pass/fail/pending state.
- Removed AI auto-selection. AI compares all visible candidates, recommends one, and waits for the user to select one to three openings before any full-cut planning.
- Made the default two-video target subordinate to opening quality and user choice; each selected opening still receives its own complete independent cut.
- Added regression coverage for mixed review states, no-3/3 cases, transcription uncertainty, exact candidate display, and user-selected cut counts.

- The opening review wording from this release was superseded by the current standard in Skill 0.4.70.
- Clarified that concern-based hooks need an immediate, source-supported purchase reason; a direct negative confirmation such as “会显肚子” is not a standalone opener. Real wearing limits may still be stated in the body.
- Required each independent cut's body to continue and fulfill its own opening, and paired each cut's source/playback duration and cue sequence across the existing five sections.
- Removed the retired user-opening-choice flow from guides and adapter specs; broadened release-gate coverage for legacy wording.

