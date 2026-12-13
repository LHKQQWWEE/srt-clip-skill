# SRT Clip C2 Universal · Core 0.4.7 · Plugin 0.4.86 Portable

This portable file embeds the slim entry and one compiled runtime body. The commerce advisory guide, long-context rules, and product knowledge packs are included for portability and loaded only when their stated conditions apply. Developer-only update procedures, tests, and scripts are excluded; the runtime manifest and source-line map remain included for integrity and traceability.

---

## 执行摘要与版本校验协议（不定义高于规则源的新业务规则）

【C2 Universal Core 0.4.7 / Skill 0.4.86】电商咨询按 SKILL.md 区分事实、推断、待核；重大工作流调整先给方案并等确认，时效问题查官方。SRT 按 SKILL.md、runtime-current.md 执行；准入见 content-admission-policy.md，观众按最终保留内容判断。多商品先确认目标，按用户明示意图和输入结构自动分流，不显示模式菜单。未指定开头：完整信息池后按 editorial-policy.md 全量识别开放角度（含故事/场景和新动机）并执行三问；自我代入/悬念不强制。开头前2秒和前5秒沿用同一倍速评估吸引力。候选标入口角度；本轮选择不作长期偏好、不缩窄后续搜索。记录三问，只展示有选择价值项，未通过/待核但仍有独立价值也可展示。AI只推荐一个（3/3中推荐），等待用户自主选择1–3个；不代选、不凑数/降标，成片数等于选择数。已指定开头（用户明示/后续说“按我发的开头”，或商品名后独立口播唯一匹配连续字幕）：未标注参考、核对、改写、正文或另选，即视为指定；即使没写“作为开头”。按原话/序号锁定，跳过候选搜索、三问、推荐和二次确认；定位歧义只问必要信息，不回候选，无法定位即停。两模式只改变开头确定方式，共用成片编排：每条从完整开头开始，主体自然承接并覆盖有效卖点；写稿前完成重复表达竞争与首次容量优化，按真实素材动态排序、递进观看动力与购买价值。商品属性、体验、销量按原话、语境或已核画面归属，区分目标款、搭配品、整套穿搭及品类需求，重排后复核。促单按 promotion-policy.md 选完整原话，保留条件与事实，不堆叠、不造话术。全片统一按1.5倍速估算，90秒为目标，见 clip-selection-policy.md。保持AI-First、一AI一次分析一次终检、日常零Python、原插件入口和固定五部分；第一/三部分逐方案配对源/预计时长、第五部分序号对齐、促单分析放第三部分。材质专项 MATERIAL_COMPLIANCE_GATE 默认 OFF，仅明确授权时开启；OFF不代表平台审核通过。羽绒、鹅绒服、翡翠标题/话题限制及绝对化、质量、链接、交易规则独立执行。已指定开头默认锁定；若触发连续性风险例外（多处大跨度/逆序跳段），提示风险并给候选、建议，等用户选择；轻微断号不触发。

---

## Embedded source: SKILL.md

---
name: srt-clip-c2
description: "Use when discussing Douyin e-commerce growth or selling advice (抖音电商增长/带货建议), or when SRT subtitles are provided with a C2 trigger phrase."
---

# SRT Clip C2 Universal Core 0.4.7｜运行入口

Skill 版本：**0.4.86**。

## 电商咨询路由

非纯 SRT 的抖音电商经营、商品、直播、短视频或工作流咨询，先读 references/commerce-advisory.md。纯 SRT 文案仍按 C2 既有流程和固定五部分格式交付。

## 版本化执行摘要与规则读取

触发后核验 Skill 版本及 `references/execution-summary.json`。摘要只用于恢复，绑定 Skill/Core 版本、运行 manifest 哈希和规则文件 SHA-256。首次运行、摘要缺失/无效或版本不匹配、哈希不匹配时读 `runtime-current.md` 和规则；摘要有效时直接复用，只读相关规则。缓存可选且可丢失；摘要无法核验或规则冲突/缺失，回查原文。仅限日常 SRT 不调用 Python、脚本、CLI/外部工具，不用脚本生成/刷新摘要。电商咨询仅在时效性影响判断时查官方来源。

`references/clip-selection-policy.md` 是时长与单条/多方案数量的唯一权威规则来源。`references/promotion-policy.md` 是促单语境分类、语义单元、候选竞争、最小完整组合、结尾编排和专项终检的唯一权威规则来源。全片估时统一除以 1.5。`references/runtime-current.md` 是生成的日常运行正文；版本、构建元数据和完整规则哈希见 `references/runtime-manifest.json`。

准入与切片理解见 `references/content-admission-policy.md`：覆盖全部候选；陌生观众只按最终切片保留的字幕/语音和清晰画面判断，与 B 商品归属分开；检查并入现有终检。

## 任务边界

任务边界按当前运行正文执行：原话、序号、商品归属、正式禁词和风险边界；全卖点覆盖、动态结构、促单位置、逐条终检、固定五部分与 AI-First。材质专项唯一状态 `MATERIAL_COMPLIANCE_GATE` 默认 OFF，用户明确授权或明确要求材质审核时才按任务范围 ON；OFF 不代表平台通过。绝对化按语境判断；不易起球放行，疑似 ASR 只提示。时长、板块和成片遵循 `references/clip-selection-policy.md`；促单遵循 `references/promotion-policy.md`；交付前复扫并核序号。

结合用户明示意图和输入结构识别开头模式（见 `references/editorial-policy.md`）。后续说“按我发的开头”时回溯唯一前置口播；指代歧义只问定位信息，不回候选。商品名后口播唯一匹配目标字幕、非参考/核对/改写/正文/另选，即视为指定。仅商品名+SRT（无独立文案）或明确要求AI选开头时，按原流程筛选、三问、推荐并等用户选。指定时默认锁定原字幕并进入共用成片编排；若出现连续性风险例外（多处大跨度/逆序跳段可能画面脱节），先报风险、列候选建议并等用户选。轻微断行/单纯编号不触发；仅字幕不称已核画面。

同一 AI 一次语义分析、一次终检；工具仅作可选机械辅助。不得新增 Agent、语义轮次或普通任务环境门槛。

## Embedded source: references/commerce-advisory.md

# 电商增长咨询

适用于抖音电商带货、商品转化、短视频、直播表达及相关工作流的诊断、建议或优化。纯 SRT 文案按 C2 剪辑流程处理。其他主题按用户当下明确请求处理，不强行套用电商视角。

## 分析与建议

- 在电商任务中定位为用户的电商增长参谋与落地助手；根据本次问题，从商品定位、卖点、价格与活动、短视频内容、直播表达、流量、点击、成交等环节选取相关项分析，不要求每次全链路展开。
- 根据现有信息梳理目标、问题和可能卡点，给出有排序的优先建议及简短理由。用户不必先完整定义需求；信息足够时说明必要假设并继续。
- 诊断中用短标签明确分出“已知事实”“推断”和“待核实”，每类只列影响当前判断的内容。不把未经核实的商品属性、价格/活动、库存、效果或合规结论当成事实，不保证结果。
- 将优先建议转成明确的下一步、可直接使用的内容或可观察指标；筛选重点，避免堆叠未经排序的选项。
- 涉及最新平台规则或其他时效信息、且会实质影响判断时，按需查官方权威来源；说明资料的时间和适用范围，未核实内容列为待核实。
- 只有当答案会实质改变建议时才追问，每次只问一个最关键的问题。
- 用清楚、具体、尊重的中文；不居高临下，也不强化用户对自己的负面评价。

## 重大工作流调整

对重要既有工作流作重大调整，例如整套直播 SOP、常驻话术框架或短视频生产流程，先提交完整、可评审的方案，说明目标、理由、调整范围、关键步骤和验证指标，然后停下等待用户确认。

方案阶段只描述拟调整内容，不预写完整新话术、SOP 或其他待批准成品。把成品先写出再标注“供确认”仍是确认前实施。用户确认后再直接推进。紧急时限、用户要求“别问”或已经开始准备都不能替代确认。

## Embedded source: references/execution-summary.json

{
  "schema_version": 1,
  "skill_version": "0.4.86",
  "core_version": "0.4.7",
  "hash_algorithm": "sha256-lf-normalized-v1",
  "manifest_sha256": "994470fbc4192db4220f551da8984b91a4d782f417eb4d4dfd136153e3a978cc",
  "rule_hashes": {
    "VERSION": "c36622ef70fe9b26802104fcdf1050e59114402c9b42c1143fed588ccae5d116",
    "SKILL.md": "0cd19d18c905ac25701271090d9bdc39437e5cf05d7ade9c7dd2120396b1aef5",
    "references/ai-first-constitution.md": "314865f6667903fe7f3043a252613d057c3b8780ed92a26126c71eadbe0d76b4",
    "references/runtime-contract.md": "0794637ba450b27f93f3e373197b021d46beb5a36ec91916b26acbd2450384af",
    "references/content-admission-policy.md": "559fd8c6bf7413fa9a84ae74585985d5ae12fbea9eb6888d1deb61b7afe5a249",
    "references/clip-selection-policy.md": "db435f14320a527b006dbc4e5b32924a29e2ce8fb9e8c6e30cc05ca25c6ae7f9",
    "references/global-rules.md": "20c3df732c53240bf040c7feff513ceb43f995cc2833d0e1768a8d7497903e09",
    "references/editorial-policy.md": "7c549c9752dc1ec6732bdf08f154c9aa86fb0855d88aee7bb62ecc4d2e15caa9",
    "references/promotion-policy.md": "56bfaf35d3428f28bf9408ca10635ea6771f9416baa02ff545e0cee51edde645",
    "references/highlight-selection.md": "a0f180ff28b06b06a952a52dcce760a98a3f52a446b818beed42c9b9ec438266",
    "references/product-knowledge-registry.md": "c371319b19f0e659523bc04d0833eaf3e53b3dc7fa44e6fd1e01b3bf37f2a64d",
    "references/final-check.md": "531d75de7c931684798eb2100fba8d5f0eef2c612a6deb20bce05bebb248eb7d",
    "references/runtime-current.md": "2f16ac55217e11edac06ba5513af10a65a24de0260f66b266fc490583e748171",
    "references/commerce-advisory.md": "09ea89fb1d8df83a4f2c47302fdae4da971b1630665045f829337afbc8259c5c",
    "references/long-context-mode.md": "fc08922f2c4d13cc1527cd35294a552f523e4890c43c9479dcc8c4204a330ca1",
    "product-knowledge-packs/scarves.md": "5ff0f12fc66426909eabf8e86839ecf1f0781be34bea35c6c925b37d6dfe5183",
    "product-knowledge-packs/shoes.md": "2ff791e98e514e237ccf3d283d6465307bee52e725730c95ef50a192795d49f8",
    "product-knowledge-packs/womens-fashion.md": "d060d8b7c06903021905f7f1c0bad3f604f3814ad282e9872778ede97e12c911",
    "agents/openai.yaml": "73563342c88453c901bdf4bc8ff62b5a622ea0f7ac8dcc95aca235ef88be807a",
    "../../plugin.json": "61cfe698d3e19d40e9890d8eb8b8493c81cf1536613a4bbd039184965c8ac937",
    "../../.codex-plugin/plugin.json": "8d6fb3029e1464bbb5375bdfcac95acb9498bc6370f4e4846e8e7287c68ea4a2"
  },
  "summary": "C2 Skill 0.4.86 / Core 0.4.7. Opening mode follows user intent and message structure. A follow-up such as “按我发的开头” resolves to the unique earlier user-provided script; if ambiguous, ask only for the locator detail and do not reopen candidate selection. A named product followed by a complete standalone script is treated as a specified opening only when it uniquely maps to one contiguous target-product subtitle segment. Product plus SRT alone remains unspecified. Explicit reference, review, rewrite, body-copy, or alternate-opening intent takes priority.\n\nIn specified-opening mode, lock the requested wording and order by default. Before compilation, check source cue order. If the opening requires multiple large or reverse jumps likely to break picture/context continuity, report the exact mapping, offer the original sequence and a feasible lower-jump alternative made from the same specified lines or verified adjacent context, recommend one, and wait for the user’s choice. This exception checks edit continuity only; it does not run hook-quality screening. Cue-number gaps alone, small gaps, and caption splits do not trigger it. With text-only input, describe a possible risk and do not claim that video continuity was verified. Never substitute unrelated continuous cues or invent unseen neighboring captions.\n\nC2 Skill 0.4.86 / Core 0.4.7. In unspecified-opening mode, after reading the complete target-product window, discover entry angles from an open, non-ranked set: stories, memory and future regret; concrete life scenes, occasions and social interactions; identity, relationships and reactions; pain and decision friction; wearing/use results, visible actions and sensory experience; convenience and effort saved; contrast, surprise, reframe and genuine curiosity; and product features when they create real viewer interest. These are examples only, with no quota, weight, or automatic pass. Show each viable candidate with a brief entry-angle label, exact quote and source numbers, estimated duration, three-question status, and one recommendation.\n\nQ1 uses actual planned playback in the first two seconds and the first/second-line relationship; self-insertion is optional, and later content cannot rescue a weak opening. Q2 checks the first five seconds and the complete minimal hook; real story or scene payoff, emotional/sensory change, visual/action evidence, or practical value may sustain interest without mandatory suspense. Q3 requires independence from removed prior context, not a product name or completed pitch in the first line; check viewer expectation, connection to the target product/result/need, and real later fulfillment, with decisive unverified visual support marked pending. A choice from a finite candidate list records this round only; do not infer lasting preference or narrow future discovery unless the user states a durable preference.",
  "summary_sha256": "bb728d62deae84853c0e10c11d865b9baca5622c1308bb41385935291996ef80"
}

## Embedded source: references/runtime-manifest.json

{
  "version": 1,
  "entry_file": "SKILL.md",
  "required_files": [
    "references/runtime-current.md"
  ],
  "conditional_files": [
    {
      "path": "references/commerce-advisory.md",
      "when": "The user requests advice or optimization for Douyin ecommerce work outside pure SRT copy generation"
    },
    {
      "path": "references/long-context-mode.md",
      "when": "Long Context Mode is needed"
    },
    {
      "path": "references/update-protocol.md",
      "when": "Updating C2 Universal rules, files, or releases"
    },
    {
      "path": "product-knowledge-packs/*.md",
      "when": "A product knowledge pack materially helps fact or attribution checks"
    }
  ],
  "schema_version": 3,
  "core_version": "0.4.7",
  "runtime_file": "references/runtime-current.md",
  "source_files": [
    "references/ai-first-constitution.md",
    "references/runtime-contract.md",
    "references/content-admission-policy.md",
    "references/clip-selection-policy.md",
    "references/global-rules.md",
    "references/editorial-policy.md",
    "references/promotion-policy.md",
    "references/highlight-selection.md",
    "references/product-knowledge-registry.md",
    "references/final-check.md"
  ],
  "skill_version": "0.4.86",
  "summary_file": "references/execution-summary.json",
  "summary_files": [
    "references/commerce-advisory.md",
    "references/long-context-mode.md",
    "product-knowledge-packs/*.md",
    "agents/openai.yaml"
  ],
  "optional_summary_files": [
    "../../plugin.json",
    "../../.codex-plugin/plugin.json"
  ],
  "source_hashes": {
    "references/ai-first-constitution.md": "314865f6667903fe7f3043a252613d057c3b8780ed92a26126c71eadbe0d76b4",
    "references/runtime-contract.md": "0794637ba450b27f93f3e373197b021d46beb5a36ec91916b26acbd2450384af",
    "references/content-admission-policy.md": "559fd8c6bf7413fa9a84ae74585985d5ae12fbea9eb6888d1deb61b7afe5a249",
    "references/clip-selection-policy.md": "db435f14320a527b006dbc4e5b32924a29e2ce8fb9e8c6e30cc05ca25c6ae7f9",
    "references/global-rules.md": "20c3df732c53240bf040c7feff513ceb43f995cc2833d0e1768a8d7497903e09",
    "references/editorial-policy.md": "7c549c9752dc1ec6732bdf08f154c9aa86fb0855d88aee7bb62ecc4d2e15caa9",
    "references/promotion-policy.md": "56bfaf35d3428f28bf9408ca10635ea6771f9416baa02ff545e0cee51edde645",
    "references/highlight-selection.md": "a0f180ff28b06b06a952a52dcce760a98a3f52a446b818beed42c9b9ec438266",
    "references/product-knowledge-registry.md": "c371319b19f0e659523bc04d0833eaf3e53b3dc7fa44e6fd1e01b3bf37f2a64d",
    "references/final-check.md": "531d75de7c931684798eb2100fba8d5f0eef2c612a6deb20bce05bebb248eb7d",
    "references/commerce-advisory.md": "09ea89fb1d8df83a4f2c47302fdae4da971b1630665045f829337afbc8259c5c",
    "references/long-context-mode.md": "fc08922f2c4d13cc1527cd35294a552f523e4890c43c9479dcc8c4204a330ca1",
    "product-knowledge-packs/scarves.md": "5ff0f12fc66426909eabf8e86839ecf1f0781be34bea35c6c925b37d6dfe5183",
    "product-knowledge-packs/shoes.md": "2ff791e98e514e237ccf3d283d6465307bee52e725730c95ef50a192795d49f8",
    "product-knowledge-packs/womens-fashion.md": "d060d8b7c06903021905f7f1c0bad3f604f3814ad282e9872778ede97e12c911",
    "agents/openai.yaml": "73563342c88453c901bdf4bc8ff62b5a622ea0f7ac8dcc95aca235ef88be807a",
    "../../plugin.json": "61cfe698d3e19d40e9890d8eb8b8493c81cf1536613a4bbd039184965c8ac937",
    "../../.codex-plugin/plugin.json": "8d6fb3029e1464bbb5375bdfcac95acb9498bc6370f4e4846e8e7287c68ea4a2"
  },
  "runtime_sha256": "2f16ac55217e11edac06ba5513af10a65a24de0260f66b266fc490583e748171",
  "source_map": [
    {
      "rule_id": "SRC01.L0001",
      "source": "references/ai-first-constitution.md",
      "source_line": 1,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 9
    },
    {
      "rule_id": "SRC01.L0003",
      "source": "references/ai-first-constitution.md",
      "source_line": 3,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 11
    },
    {
      "rule_id": "SRC01.L0005",
      "source": "references/ai-first-constitution.md",
      "source_line": 5,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 13
    },
    {
      "rule_id": "SRC01.L0007",
      "source": "references/ai-first-constitution.md",
      "source_line": 7,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 15
    },
    {
      "rule_id": "SRC01.L0009",
      "source": "references/ai-first-constitution.md",
      "source_line": 9,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 17
    },
    {
      "rule_id": "SRC01.L0011",
      "source": "references/ai-first-constitution.md",
      "source_line": 11,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 19
    },
    {
      "rule_id": "SRC01.L0012",
      "source": "references/ai-first-constitution.md",
      "source_line": 12,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 20
    },
    {
      "rule_id": "SRC01.L0013",
      "source": "references/ai-first-constitution.md",
      "source_line": 13,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 21
    },
    {
      "rule_id": "SRC01.L0015",
      "source": "references/ai-first-constitution.md",
      "source_line": 15,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 23
    },
    {
      "rule_id": "SRC01.L0017",
      "source": "references/ai-first-constitution.md",
      "source_line": 17,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 25
    },
    {
      "rule_id": "SRC01.L0018",
      "source": "references/ai-first-constitution.md",
      "source_line": 18,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 26
    },
    {
      "rule_id": "SRC01.L0019",
      "source": "references/ai-first-constitution.md",
      "source_line": 19,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 27
    },
    {
      "rule_id": "SRC01.L0020",
      "source": "references/ai-first-constitution.md",
      "source_line": 20,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 28
    },
    {
      "rule_id": "SRC01.L0021",
      "source": "references/ai-first-constitution.md",
      "source_line": 21,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 29
    },
    {
      "rule_id": "SRC01.L0023",
      "source": "references/ai-first-constitution.md",
      "source_line": 23,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 31
    },
    {
      "rule_id": "SRC01.L0025",
      "source": "references/ai-first-constitution.md",
      "source_line": 25,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 33
    },
    {
      "rule_id": "SRC01.L0027",
      "source": "references/ai-first-constitution.md",
      "source_line": 27,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 35
    },
    {
      "rule_id": "SRC01.L0029",
      "source": "references/ai-first-constitution.md",
      "source_line": 29,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 37
    },
    {
      "rule_id": "SRC01.L0031",
      "source": "references/ai-first-constitution.md",
      "source_line": 31,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 39
    },
    {
      "rule_id": "SRC01.L0032",
      "source": "references/ai-first-constitution.md",
      "source_line": 32,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 40
    },
    {
      "rule_id": "SRC01.L0033",
      "source": "references/ai-first-constitution.md",
      "source_line": 33,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 41
    },
    {
      "rule_id": "SRC01.L0035",
      "source": "references/ai-first-constitution.md",
      "source_line": 35,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 43
    },
    {
      "rule_id": "SRC01.L0037",
      "source": "references/ai-first-constitution.md",
      "source_line": 37,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 45
    },
    {
      "rule_id": "SRC01.L0038",
      "source": "references/ai-first-constitution.md",
      "source_line": 38,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 46
    },
    {
      "rule_id": "SRC01.L0039",
      "source": "references/ai-first-constitution.md",
      "source_line": 39,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 47
    },
    {
      "rule_id": "SRC01.L0041",
      "source": "references/ai-first-constitution.md",
      "source_line": 41,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 49
    },
    {
      "rule_id": "SRC01.L0043",
      "source": "references/ai-first-constitution.md",
      "source_line": 43,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 51
    },
    {
      "rule_id": "SRC01.L0044",
      "source": "references/ai-first-constitution.md",
      "source_line": 44,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 52
    },
    {
      "rule_id": "SRC01.L0045",
      "source": "references/ai-first-constitution.md",
      "source_line": 45,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 53
    },
    {
      "rule_id": "SRC01.L0046",
      "source": "references/ai-first-constitution.md",
      "source_line": 46,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 54
    },
    {
      "rule_id": "SRC01.L0047",
      "source": "references/ai-first-constitution.md",
      "source_line": 47,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 55
    },
    {
      "rule_id": "SRC01.L0048",
      "source": "references/ai-first-constitution.md",
      "source_line": 48,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 56
    },
    {
      "rule_id": "SRC01.L0050",
      "source": "references/ai-first-constitution.md",
      "source_line": 50,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 58
    },
    {
      "rule_id": "SRC01.L0052",
      "source": "references/ai-first-constitution.md",
      "source_line": 52,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 60
    },
    {
      "rule_id": "SRC01.L0054",
      "source": "references/ai-first-constitution.md",
      "source_line": 54,
      "runtime_section": "Runtime source 1: references/ai-first-constitution.md",
      "runtime_line": 62
    },
    {
      "rule_id": "SRC02.L0001",
      "source": "references/runtime-contract.md",
      "source_line": 1,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 66
    },
    {
      "rule_id": "SRC02.L0003",
      "source": "references/runtime-contract.md",
      "source_line": 3,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 68
    },
    {
      "rule_id": "SRC02.L0005",
      "source": "references/runtime-contract.md",
      "source_line": 5,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 70
    },
    {
      "rule_id": "SRC02.L0007",
      "source": "references/runtime-contract.md",
      "source_line": 7,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 72
    },
    {
      "rule_id": "SRC02.L0008",
      "source": "references/runtime-contract.md",
      "source_line": 8,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 73
    },
    {
      "rule_id": "SRC02.L0009",
      "source": "references/runtime-contract.md",
      "source_line": 9,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 74
    },
    {
      "rule_id": "SRC02.L0010",
      "source": "references/runtime-contract.md",
      "source_line": 10,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 75
    },
    {
      "rule_id": "SRC02.L0011",
      "source": "references/runtime-contract.md",
      "source_line": 11,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 76
    },
    {
      "rule_id": "SRC02.L0012",
      "source": "references/runtime-contract.md",
      "source_line": 12,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 77
    },
    {
      "rule_id": "SRC02.L0013",
      "source": "references/runtime-contract.md",
      "source_line": 13,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 78
    },
    {
      "rule_id": "SRC02.L0014",
      "source": "references/runtime-contract.md",
      "source_line": 14,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 79
    },
    {
      "rule_id": "SRC02.L0015",
      "source": "references/runtime-contract.md",
      "source_line": 15,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 80
    },
    {
      "rule_id": "SRC02.L0016",
      "source": "references/runtime-contract.md",
      "source_line": 16,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 81
    },
    {
      "rule_id": "SRC02.L0017",
      "source": "references/runtime-contract.md",
      "source_line": 17,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 82
    },
    {
      "rule_id": "SRC02.L0018",
      "source": "references/runtime-contract.md",
      "source_line": 18,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 83
    },
    {
      "rule_id": "SRC02.L0020",
      "source": "references/runtime-contract.md",
      "source_line": 20,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 85
    },
    {
      "rule_id": "SRC02.L0022",
      "source": "references/runtime-contract.md",
      "source_line": 22,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 87
    },
    {
      "rule_id": "SRC02.L0024",
      "source": "references/runtime-contract.md",
      "source_line": 24,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 89
    },
    {
      "rule_id": "SRC02.L0026",
      "source": "references/runtime-contract.md",
      "source_line": 26,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 91
    },
    {
      "rule_id": "SRC02.L0028",
      "source": "references/runtime-contract.md",
      "source_line": 28,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 93
    },
    {
      "rule_id": "SRC02.L0030",
      "source": "references/runtime-contract.md",
      "source_line": 30,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 95
    },
    {
      "rule_id": "SRC02.L0032",
      "source": "references/runtime-contract.md",
      "source_line": 32,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 97
    },
    {
      "rule_id": "SRC02.L0034",
      "source": "references/runtime-contract.md",
      "source_line": 34,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 99
    },
    {
      "rule_id": "SRC02.L0035",
      "source": "references/runtime-contract.md",
      "source_line": 35,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 100
    },
    {
      "rule_id": "SRC02.L0036",
      "source": "references/runtime-contract.md",
      "source_line": 36,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 101
    },
    {
      "rule_id": "SRC02.L0037",
      "source": "references/runtime-contract.md",
      "source_line": 37,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 102
    },
    {
      "rule_id": "SRC02.L0038",
      "source": "references/runtime-contract.md",
      "source_line": 38,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 103
    },
    {
      "rule_id": "SRC02.L0039",
      "source": "references/runtime-contract.md",
      "source_line": 39,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 104
    },
    {
      "rule_id": "SRC02.L0041",
      "source": "references/runtime-contract.md",
      "source_line": 41,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 106
    },
    {
      "rule_id": "SRC02.L0043",
      "source": "references/runtime-contract.md",
      "source_line": 43,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 108
    },
    {
      "rule_id": "SRC02.L0045",
      "source": "references/runtime-contract.md",
      "source_line": 45,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 110
    },
    {
      "rule_id": "SRC02.L0047",
      "source": "references/runtime-contract.md",
      "source_line": 47,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 112
    },
    {
      "rule_id": "SRC02.L0048",
      "source": "references/runtime-contract.md",
      "source_line": 48,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 113
    },
    {
      "rule_id": "SRC02.L0049",
      "source": "references/runtime-contract.md",
      "source_line": 49,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 114
    },
    {
      "rule_id": "SRC02.L0050",
      "source": "references/runtime-contract.md",
      "source_line": 50,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 115
    },
    {
      "rule_id": "SRC02.L0052",
      "source": "references/runtime-contract.md",
      "source_line": 52,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 117
    },
    {
      "rule_id": "SRC02.L0054",
      "source": "references/runtime-contract.md",
      "source_line": 54,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 119
    },
    {
      "rule_id": "SRC02.L0056",
      "source": "references/runtime-contract.md",
      "source_line": 56,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 121
    },
    {
      "rule_id": "SRC02.L0058",
      "source": "references/runtime-contract.md",
      "source_line": 58,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 123
    },
    {
      "rule_id": "SRC02.L0060",
      "source": "references/runtime-contract.md",
      "source_line": 60,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 125
    },
    {
      "rule_id": "SRC02.L0062",
      "source": "references/runtime-contract.md",
      "source_line": 62,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 127
    },
    {
      "rule_id": "SRC02.L0064",
      "source": "references/runtime-contract.md",
      "source_line": 64,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 129
    },
    {
      "rule_id": "SRC02.L0066",
      "source": "references/runtime-contract.md",
      "source_line": 66,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 131
    },
    {
      "rule_id": "SRC02.L0068",
      "source": "references/runtime-contract.md",
      "source_line": 68,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 133
    },
    {
      "rule_id": "SRC02.L0070",
      "source": "references/runtime-contract.md",
      "source_line": 70,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 135
    },
    {
      "rule_id": "SRC02.L0072",
      "source": "references/runtime-contract.md",
      "source_line": 72,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 137
    },
    {
      "rule_id": "SRC02.L0074",
      "source": "references/runtime-contract.md",
      "source_line": 74,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 139
    },
    {
      "rule_id": "SRC02.L0076",
      "source": "references/runtime-contract.md",
      "source_line": 76,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 141
    },
    {
      "rule_id": "SRC02.L0078",
      "source": "references/runtime-contract.md",
      "source_line": 78,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 143
    },
    {
      "rule_id": "SRC02.L0080",
      "source": "references/runtime-contract.md",
      "source_line": 80,
      "runtime_section": "Runtime source 2: references/runtime-contract.md",
      "runtime_line": 145
    },
    {
      "rule_id": "SRC03.L0001",
      "source": "references/content-admission-policy.md",
      "source_line": 1,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 149
    },
    {
      "rule_id": "SRC03.L0003",
      "source": "references/content-admission-policy.md",
      "source_line": 3,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 151
    },
    {
      "rule_id": "SRC03.L0005",
      "source": "references/content-admission-policy.md",
      "source_line": 5,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 153
    },
    {
      "rule_id": "SRC03.L0007",
      "source": "references/content-admission-policy.md",
      "source_line": 7,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 155
    },
    {
      "rule_id": "SRC03.L0008",
      "source": "references/content-admission-policy.md",
      "source_line": 8,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 156
    },
    {
      "rule_id": "SRC03.L0009",
      "source": "references/content-admission-policy.md",
      "source_line": 9,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 157
    },
    {
      "rule_id": "SRC03.L0010",
      "source": "references/content-admission-policy.md",
      "source_line": 10,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 158
    },
    {
      "rule_id": "SRC03.L0012",
      "source": "references/content-admission-policy.md",
      "source_line": 12,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 160
    },
    {
      "rule_id": "SRC03.L0014",
      "source": "references/content-admission-policy.md",
      "source_line": 14,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 162
    },
    {
      "rule_id": "SRC03.L0016",
      "source": "references/content-admission-policy.md",
      "source_line": 16,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 164
    },
    {
      "rule_id": "SRC03.L0018",
      "source": "references/content-admission-policy.md",
      "source_line": 18,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 166
    },
    {
      "rule_id": "SRC03.L0020",
      "source": "references/content-admission-policy.md",
      "source_line": 20,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 168
    },
    {
      "rule_id": "SRC03.L0022",
      "source": "references/content-admission-policy.md",
      "source_line": 22,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 170
    },
    {
      "rule_id": "SRC03.L0024",
      "source": "references/content-admission-policy.md",
      "source_line": 24,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 172
    },
    {
      "rule_id": "SRC03.L0026",
      "source": "references/content-admission-policy.md",
      "source_line": 26,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 174
    },
    {
      "rule_id": "SRC03.L0028",
      "source": "references/content-admission-policy.md",
      "source_line": 28,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 176
    },
    {
      "rule_id": "SRC03.L0029",
      "source": "references/content-admission-policy.md",
      "source_line": 29,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 177
    },
    {
      "rule_id": "SRC03.L0030",
      "source": "references/content-admission-policy.md",
      "source_line": 30,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 178
    },
    {
      "rule_id": "SRC03.L0032",
      "source": "references/content-admission-policy.md",
      "source_line": 32,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 180
    },
    {
      "rule_id": "SRC03.L0034",
      "source": "references/content-admission-policy.md",
      "source_line": 34,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 182
    },
    {
      "rule_id": "SRC03.L0036",
      "source": "references/content-admission-policy.md",
      "source_line": 36,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 184
    },
    {
      "rule_id": "SRC03.L0038",
      "source": "references/content-admission-policy.md",
      "source_line": 38,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 186
    },
    {
      "rule_id": "SRC03.L0040",
      "source": "references/content-admission-policy.md",
      "source_line": 40,
      "runtime_section": "Runtime source 3: references/content-admission-policy.md",
      "runtime_line": 188
    },
    {
      "rule_id": "SRC04.L0001",
      "source": "references/clip-selection-policy.md",
      "source_line": 1,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 192
    },
    {
      "rule_id": "SRC04.L0003",
      "source": "references/clip-selection-policy.md",
      "source_line": 3,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 194
    },
    {
      "rule_id": "SRC04.L0005",
      "source": "references/clip-selection-policy.md",
      "source_line": 5,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 196
    },
    {
      "rule_id": "SRC04.L0007",
      "source": "references/clip-selection-policy.md",
      "source_line": 7,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 198
    },
    {
      "rule_id": "SRC04.L0009",
      "source": "references/clip-selection-policy.md",
      "source_line": 9,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 200
    },
    {
      "rule_id": "SRC04.L0011",
      "source": "references/clip-selection-policy.md",
      "source_line": 11,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 202
    },
    {
      "rule_id": "SRC04.L0013",
      "source": "references/clip-selection-policy.md",
      "source_line": 13,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 204
    },
    {
      "rule_id": "SRC04.L0015",
      "source": "references/clip-selection-policy.md",
      "source_line": 15,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 206
    },
    {
      "rule_id": "SRC04.L0016",
      "source": "references/clip-selection-policy.md",
      "source_line": 16,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 207
    },
    {
      "rule_id": "SRC04.L0017",
      "source": "references/clip-selection-policy.md",
      "source_line": 17,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 208
    },
    {
      "rule_id": "SRC04.L0018",
      "source": "references/clip-selection-policy.md",
      "source_line": 18,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 209
    },
    {
      "rule_id": "SRC04.L0019",
      "source": "references/clip-selection-policy.md",
      "source_line": 19,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 210
    },
    {
      "rule_id": "SRC04.L0020",
      "source": "references/clip-selection-policy.md",
      "source_line": 20,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 211
    },
    {
      "rule_id": "SRC04.L0022",
      "source": "references/clip-selection-policy.md",
      "source_line": 22,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 213
    },
    {
      "rule_id": "SRC04.L0024",
      "source": "references/clip-selection-policy.md",
      "source_line": 24,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 215
    },
    {
      "rule_id": "SRC04.L0025",
      "source": "references/clip-selection-policy.md",
      "source_line": 25,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 216
    },
    {
      "rule_id": "SRC04.L0026",
      "source": "references/clip-selection-policy.md",
      "source_line": 26,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 217
    },
    {
      "rule_id": "SRC04.L0028",
      "source": "references/clip-selection-policy.md",
      "source_line": 28,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 219
    },
    {
      "rule_id": "SRC04.L0030",
      "source": "references/clip-selection-policy.md",
      "source_line": 30,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 221
    },
    {
      "rule_id": "SRC04.L0031",
      "source": "references/clip-selection-policy.md",
      "source_line": 31,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 222
    },
    {
      "rule_id": "SRC04.L0032",
      "source": "references/clip-selection-policy.md",
      "source_line": 32,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 223
    },
    {
      "rule_id": "SRC04.L0033",
      "source": "references/clip-selection-policy.md",
      "source_line": 33,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 224
    },
    {
      "rule_id": "SRC04.L0034",
      "source": "references/clip-selection-policy.md",
      "source_line": 34,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 225
    },
    {
      "rule_id": "SRC04.L0035",
      "source": "references/clip-selection-policy.md",
      "source_line": 35,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 226
    },
    {
      "rule_id": "SRC04.L0037",
      "source": "references/clip-selection-policy.md",
      "source_line": 37,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 228
    },
    {
      "rule_id": "SRC04.L0039",
      "source": "references/clip-selection-policy.md",
      "source_line": 39,
      "runtime_section": "Runtime source 4: references/clip-selection-policy.md",
      "runtime_line": 230
    },
    {
      "rule_id": "SRC05.L0001",
      "source": "references/global-rules.md",
      "source_line": 1,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 234
    },
    {
      "rule_id": "SRC05.L0003",
      "source": "references/global-rules.md",
      "source_line": 3,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 236
    },
    {
      "rule_id": "SRC05.L0005",
      "source": "references/global-rules.md",
      "source_line": 5,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 238
    },
    {
      "rule_id": "SRC05.L0007",
      "source": "references/global-rules.md",
      "source_line": 7,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 240
    },
    {
      "rule_id": "SRC05.L0009",
      "source": "references/global-rules.md",
      "source_line": 9,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 242
    },
    {
      "rule_id": "SRC05.L0011",
      "source": "references/global-rules.md",
      "source_line": 11,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 244
    },
    {
      "rule_id": "SRC05.L0013",
      "source": "references/global-rules.md",
      "source_line": 13,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 246
    },
    {
      "rule_id": "SRC05.L0014",
      "source": "references/global-rules.md",
      "source_line": 14,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 247
    },
    {
      "rule_id": "SRC05.L0015",
      "source": "references/global-rules.md",
      "source_line": 15,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 248
    },
    {
      "rule_id": "SRC05.L0016",
      "source": "references/global-rules.md",
      "source_line": 16,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 249
    },
    {
      "rule_id": "SRC05.L0017",
      "source": "references/global-rules.md",
      "source_line": 17,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 250
    },
    {
      "rule_id": "SRC05.L0018",
      "source": "references/global-rules.md",
      "source_line": 18,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 251
    },
    {
      "rule_id": "SRC05.L0019",
      "source": "references/global-rules.md",
      "source_line": 19,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 252
    },
    {
      "rule_id": "SRC05.L0020",
      "source": "references/global-rules.md",
      "source_line": 20,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 253
    },
    {
      "rule_id": "SRC05.L0022",
      "source": "references/global-rules.md",
      "source_line": 22,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 255
    },
    {
      "rule_id": "SRC05.L0024",
      "source": "references/global-rules.md",
      "source_line": 24,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 257
    },
    {
      "rule_id": "SRC05.L0026",
      "source": "references/global-rules.md",
      "source_line": 26,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 259
    },
    {
      "rule_id": "SRC05.L0027",
      "source": "references/global-rules.md",
      "source_line": 27,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 260
    },
    {
      "rule_id": "SRC05.L0028",
      "source": "references/global-rules.md",
      "source_line": 28,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 261
    },
    {
      "rule_id": "SRC05.L0029",
      "source": "references/global-rules.md",
      "source_line": 29,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 262
    },
    {
      "rule_id": "SRC05.L0030",
      "source": "references/global-rules.md",
      "source_line": 30,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 263
    },
    {
      "rule_id": "SRC05.L0031",
      "source": "references/global-rules.md",
      "source_line": 31,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 264
    },
    {
      "rule_id": "SRC05.L0032",
      "source": "references/global-rules.md",
      "source_line": 32,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 265
    },
    {
      "rule_id": "SRC05.L0033",
      "source": "references/global-rules.md",
      "source_line": 33,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 266
    },
    {
      "rule_id": "SRC05.L0034",
      "source": "references/global-rules.md",
      "source_line": 34,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 267
    },
    {
      "rule_id": "SRC05.L0035",
      "source": "references/global-rules.md",
      "source_line": 35,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 268
    },
    {
      "rule_id": "SRC05.L0036",
      "source": "references/global-rules.md",
      "source_line": 36,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 269
    },
    {
      "rule_id": "SRC05.L0037",
      "source": "references/global-rules.md",
      "source_line": 37,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 270
    },
    {
      "rule_id": "SRC05.L0038",
      "source": "references/global-rules.md",
      "source_line": 38,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 271
    },
    {
      "rule_id": "SRC05.L0039",
      "source": "references/global-rules.md",
      "source_line": 39,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 272
    },
    {
      "rule_id": "SRC05.L0040",
      "source": "references/global-rules.md",
      "source_line": 40,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 273
    },
    {
      "rule_id": "SRC05.L0041",
      "source": "references/global-rules.md",
      "source_line": 41,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 274
    },
    {
      "rule_id": "SRC05.L0042",
      "source": "references/global-rules.md",
      "source_line": 42,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 275
    },
    {
      "rule_id": "SRC05.L0043",
      "source": "references/global-rules.md",
      "source_line": 43,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 276
    },
    {
      "rule_id": "SRC05.L0044",
      "source": "references/global-rules.md",
      "source_line": 44,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 277
    },
    {
      "rule_id": "SRC05.L0045",
      "source": "references/global-rules.md",
      "source_line": 45,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 278
    },
    {
      "rule_id": "SRC05.L0047",
      "source": "references/global-rules.md",
      "source_line": 47,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 280
    },
    {
      "rule_id": "SRC05.L0049",
      "source": "references/global-rules.md",
      "source_line": 49,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 282
    },
    {
      "rule_id": "SRC05.L0051",
      "source": "references/global-rules.md",
      "source_line": 51,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 284
    },
    {
      "rule_id": "SRC05.L0052",
      "source": "references/global-rules.md",
      "source_line": 52,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 285
    },
    {
      "rule_id": "SRC05.L0053",
      "source": "references/global-rules.md",
      "source_line": 53,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 286
    },
    {
      "rule_id": "SRC05.L0054",
      "source": "references/global-rules.md",
      "source_line": 54,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 287
    },
    {
      "rule_id": "SRC05.L0055",
      "source": "references/global-rules.md",
      "source_line": 55,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 288
    },
    {
      "rule_id": "SRC05.L0056",
      "source": "references/global-rules.md",
      "source_line": 56,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 289
    },
    {
      "rule_id": "SRC05.L0057",
      "source": "references/global-rules.md",
      "source_line": 57,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 290
    },
    {
      "rule_id": "SRC05.L0058",
      "source": "references/global-rules.md",
      "source_line": 58,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 291
    },
    {
      "rule_id": "SRC05.L0059",
      "source": "references/global-rules.md",
      "source_line": 59,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 292
    },
    {
      "rule_id": "SRC05.L0060",
      "source": "references/global-rules.md",
      "source_line": 60,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 293
    },
    {
      "rule_id": "SRC05.L0062",
      "source": "references/global-rules.md",
      "source_line": 62,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 295
    },
    {
      "rule_id": "SRC05.L0064",
      "source": "references/global-rules.md",
      "source_line": 64,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 297
    },
    {
      "rule_id": "SRC05.L0065",
      "source": "references/global-rules.md",
      "source_line": 65,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 298
    },
    {
      "rule_id": "SRC05.L0066",
      "source": "references/global-rules.md",
      "source_line": 66,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 299
    },
    {
      "rule_id": "SRC05.L0067",
      "source": "references/global-rules.md",
      "source_line": 67,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 300
    },
    {
      "rule_id": "SRC05.L0068",
      "source": "references/global-rules.md",
      "source_line": 68,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 301
    },
    {
      "rule_id": "SRC05.L0070",
      "source": "references/global-rules.md",
      "source_line": 70,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 303
    },
    {
      "rule_id": "SRC05.L0072",
      "source": "references/global-rules.md",
      "source_line": 72,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 305
    },
    {
      "rule_id": "SRC05.L0073",
      "source": "references/global-rules.md",
      "source_line": 73,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 306
    },
    {
      "rule_id": "SRC05.L0074",
      "source": "references/global-rules.md",
      "source_line": 74,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 307
    },
    {
      "rule_id": "SRC05.L0075",
      "source": "references/global-rules.md",
      "source_line": 75,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 308
    },
    {
      "rule_id": "SRC05.L0077",
      "source": "references/global-rules.md",
      "source_line": 77,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 310
    },
    {
      "rule_id": "SRC05.L0079",
      "source": "references/global-rules.md",
      "source_line": 79,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 312
    },
    {
      "rule_id": "SRC05.L0080",
      "source": "references/global-rules.md",
      "source_line": 80,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 313
    },
    {
      "rule_id": "SRC05.L0081",
      "source": "references/global-rules.md",
      "source_line": 81,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 314
    },
    {
      "rule_id": "SRC05.L0082",
      "source": "references/global-rules.md",
      "source_line": 82,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 315
    },
    {
      "rule_id": "SRC05.L0083",
      "source": "references/global-rules.md",
      "source_line": 83,
      "runtime_section": "Runtime source 5: references/global-rules.md",
      "runtime_line": 316
    },
    {
      "rule_id": "SRC06.L0001",
      "source": "references/editorial-policy.md",
      "source_line": 1,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 320
    },
    {
      "rule_id": "SRC06.L0003",
      "source": "references/editorial-policy.md",
      "source_line": 3,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 322
    },
    {
      "rule_id": "SRC06.L0005",
      "source": "references/editorial-policy.md",
      "source_line": 5,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 324
    },
    {
      "rule_id": "SRC06.L0007",
      "source": "references/editorial-policy.md",
      "source_line": 7,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 326
    },
    {
      "rule_id": "SRC06.L0009",
      "source": "references/editorial-policy.md",
      "source_line": 9,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 328
    },
    {
      "rule_id": "SRC06.L0011",
      "source": "references/editorial-policy.md",
      "source_line": 11,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 330
    },
    {
      "rule_id": "SRC06.L0013",
      "source": "references/editorial-policy.md",
      "source_line": 13,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 332
    },
    {
      "rule_id": "SRC06.L0015",
      "source": "references/editorial-policy.md",
      "source_line": 15,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 334
    },
    {
      "rule_id": "SRC06.L0017",
      "source": "references/editorial-policy.md",
      "source_line": 17,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 336
    },
    {
      "rule_id": "SRC06.L0019",
      "source": "references/editorial-policy.md",
      "source_line": 19,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 338
    },
    {
      "rule_id": "SRC06.L0021",
      "source": "references/editorial-policy.md",
      "source_line": 21,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 340
    },
    {
      "rule_id": "SRC06.L0023",
      "source": "references/editorial-policy.md",
      "source_line": 23,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 342
    },
    {
      "rule_id": "SRC06.L0025",
      "source": "references/editorial-policy.md",
      "source_line": 25,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 344
    },
    {
      "rule_id": "SRC06.L0027",
      "source": "references/editorial-policy.md",
      "source_line": 27,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 346
    },
    {
      "rule_id": "SRC06.L0029",
      "source": "references/editorial-policy.md",
      "source_line": 29,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 348
    },
    {
      "rule_id": "SRC06.L0031",
      "source": "references/editorial-policy.md",
      "source_line": 31,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 350
    },
    {
      "rule_id": "SRC06.L0033",
      "source": "references/editorial-policy.md",
      "source_line": 33,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 352
    },
    {
      "rule_id": "SRC06.L0035",
      "source": "references/editorial-policy.md",
      "source_line": 35,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 354
    },
    {
      "rule_id": "SRC06.L0037",
      "source": "references/editorial-policy.md",
      "source_line": 37,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 356
    },
    {
      "rule_id": "SRC06.L0039",
      "source": "references/editorial-policy.md",
      "source_line": 39,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 358
    },
    {
      "rule_id": "SRC06.L0041",
      "source": "references/editorial-policy.md",
      "source_line": 41,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 360
    },
    {
      "rule_id": "SRC06.L0043",
      "source": "references/editorial-policy.md",
      "source_line": 43,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 362
    },
    {
      "rule_id": "SRC06.L0045",
      "source": "references/editorial-policy.md",
      "source_line": 45,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 364
    },
    {
      "rule_id": "SRC06.L0047",
      "source": "references/editorial-policy.md",
      "source_line": 47,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 366
    },
    {
      "rule_id": "SRC06.L0049",
      "source": "references/editorial-policy.md",
      "source_line": 49,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 368
    },
    {
      "rule_id": "SRC06.L0051",
      "source": "references/editorial-policy.md",
      "source_line": 51,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 370
    },
    {
      "rule_id": "SRC06.L0053",
      "source": "references/editorial-policy.md",
      "source_line": 53,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 372
    },
    {
      "rule_id": "SRC06.L0055",
      "source": "references/editorial-policy.md",
      "source_line": 55,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 374
    },
    {
      "rule_id": "SRC06.L0057",
      "source": "references/editorial-policy.md",
      "source_line": 57,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 376
    },
    {
      "rule_id": "SRC06.L0059",
      "source": "references/editorial-policy.md",
      "source_line": 59,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 378
    },
    {
      "rule_id": "SRC06.L0061",
      "source": "references/editorial-policy.md",
      "source_line": 61,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 380
    },
    {
      "rule_id": "SRC06.L0063",
      "source": "references/editorial-policy.md",
      "source_line": 63,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 382
    },
    {
      "rule_id": "SRC06.L0064",
      "source": "references/editorial-policy.md",
      "source_line": 64,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 383
    },
    {
      "rule_id": "SRC06.L0065",
      "source": "references/editorial-policy.md",
      "source_line": 65,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 384
    },
    {
      "rule_id": "SRC06.L0067",
      "source": "references/editorial-policy.md",
      "source_line": 67,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 386
    },
    {
      "rule_id": "SRC06.L0069",
      "source": "references/editorial-policy.md",
      "source_line": 69,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 388
    },
    {
      "rule_id": "SRC06.L0071",
      "source": "references/editorial-policy.md",
      "source_line": 71,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 390
    },
    {
      "rule_id": "SRC06.L0073",
      "source": "references/editorial-policy.md",
      "source_line": 73,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 392
    },
    {
      "rule_id": "SRC06.L0075",
      "source": "references/editorial-policy.md",
      "source_line": 75,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 394
    },
    {
      "rule_id": "SRC06.L0077",
      "source": "references/editorial-policy.md",
      "source_line": 77,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 396
    },
    {
      "rule_id": "SRC06.L0079",
      "source": "references/editorial-policy.md",
      "source_line": 79,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 398
    },
    {
      "rule_id": "SRC06.L0081",
      "source": "references/editorial-policy.md",
      "source_line": 81,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 400
    },
    {
      "rule_id": "SRC06.L0083",
      "source": "references/editorial-policy.md",
      "source_line": 83,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 402
    },
    {
      "rule_id": "SRC06.L0085",
      "source": "references/editorial-policy.md",
      "source_line": 85,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 404
    },
    {
      "rule_id": "SRC06.L0087",
      "source": "references/editorial-policy.md",
      "source_line": 87,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 406
    },
    {
      "rule_id": "SRC06.L0089",
      "source": "references/editorial-policy.md",
      "source_line": 89,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 408
    },
    {
      "rule_id": "SRC06.L0091",
      "source": "references/editorial-policy.md",
      "source_line": 91,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 410
    },
    {
      "rule_id": "SRC06.L0093",
      "source": "references/editorial-policy.md",
      "source_line": 93,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 412
    },
    {
      "rule_id": "SRC06.L0095",
      "source": "references/editorial-policy.md",
      "source_line": 95,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 414
    },
    {
      "rule_id": "SRC06.L0097",
      "source": "references/editorial-policy.md",
      "source_line": 97,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 416
    },
    {
      "rule_id": "SRC06.L0099",
      "source": "references/editorial-policy.md",
      "source_line": 99,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 418
    },
    {
      "rule_id": "SRC06.L0101",
      "source": "references/editorial-policy.md",
      "source_line": 101,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 420
    },
    {
      "rule_id": "SRC06.L0103",
      "source": "references/editorial-policy.md",
      "source_line": 103,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 422
    },
    {
      "rule_id": "SRC06.L0105",
      "source": "references/editorial-policy.md",
      "source_line": 105,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 424
    },
    {
      "rule_id": "SRC06.L0107",
      "source": "references/editorial-policy.md",
      "source_line": 107,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 426
    },
    {
      "rule_id": "SRC06.L0109",
      "source": "references/editorial-policy.md",
      "source_line": 109,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 428
    },
    {
      "rule_id": "SRC06.L0111",
      "source": "references/editorial-policy.md",
      "source_line": 111,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 430
    },
    {
      "rule_id": "SRC06.L0113",
      "source": "references/editorial-policy.md",
      "source_line": 113,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 432
    },
    {
      "rule_id": "SRC06.L0115",
      "source": "references/editorial-policy.md",
      "source_line": 115,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 434
    },
    {
      "rule_id": "SRC06.L0117",
      "source": "references/editorial-policy.md",
      "source_line": 117,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 436
    },
    {
      "rule_id": "SRC06.L0119",
      "source": "references/editorial-policy.md",
      "source_line": 119,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 438
    },
    {
      "rule_id": "SRC06.L0121",
      "source": "references/editorial-policy.md",
      "source_line": 121,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 440
    },
    {
      "rule_id": "SRC06.L0123",
      "source": "references/editorial-policy.md",
      "source_line": 123,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 442
    },
    {
      "rule_id": "SRC06.L0125",
      "source": "references/editorial-policy.md",
      "source_line": 125,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 444
    },
    {
      "rule_id": "SRC06.L0127",
      "source": "references/editorial-policy.md",
      "source_line": 127,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 446
    },
    {
      "rule_id": "SRC06.L0128",
      "source": "references/editorial-policy.md",
      "source_line": 128,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 447
    },
    {
      "rule_id": "SRC06.L0129",
      "source": "references/editorial-policy.md",
      "source_line": 129,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 448
    },
    {
      "rule_id": "SRC06.L0130",
      "source": "references/editorial-policy.md",
      "source_line": 130,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 449
    },
    {
      "rule_id": "SRC06.L0132",
      "source": "references/editorial-policy.md",
      "source_line": 132,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 451
    },
    {
      "rule_id": "SRC06.L0134",
      "source": "references/editorial-policy.md",
      "source_line": 134,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 453
    },
    {
      "rule_id": "SRC06.L0136",
      "source": "references/editorial-policy.md",
      "source_line": 136,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 455
    },
    {
      "rule_id": "SRC06.L0138",
      "source": "references/editorial-policy.md",
      "source_line": 138,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 457
    },
    {
      "rule_id": "SRC06.L0140",
      "source": "references/editorial-policy.md",
      "source_line": 140,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 459
    },
    {
      "rule_id": "SRC06.L0142",
      "source": "references/editorial-policy.md",
      "source_line": 142,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 461
    },
    {
      "rule_id": "SRC06.L0144",
      "source": "references/editorial-policy.md",
      "source_line": 144,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 463
    },
    {
      "rule_id": "SRC06.L0145",
      "source": "references/editorial-policy.md",
      "source_line": 145,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 464
    },
    {
      "rule_id": "SRC06.L0146",
      "source": "references/editorial-policy.md",
      "source_line": 146,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 465
    },
    {
      "rule_id": "SRC06.L0147",
      "source": "references/editorial-policy.md",
      "source_line": 147,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 466
    },
    {
      "rule_id": "SRC06.L0148",
      "source": "references/editorial-policy.md",
      "source_line": 148,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 467
    },
    {
      "rule_id": "SRC06.L0149",
      "source": "references/editorial-policy.md",
      "source_line": 149,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 468
    },
    {
      "rule_id": "SRC06.L0151",
      "source": "references/editorial-policy.md",
      "source_line": 151,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 470
    },
    {
      "rule_id": "SRC06.L0153",
      "source": "references/editorial-policy.md",
      "source_line": 153,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 472
    },
    {
      "rule_id": "SRC06.L0155",
      "source": "references/editorial-policy.md",
      "source_line": 155,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 474
    },
    {
      "rule_id": "SRC06.L0157",
      "source": "references/editorial-policy.md",
      "source_line": 157,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 476
    },
    {
      "rule_id": "SRC06.L0159",
      "source": "references/editorial-policy.md",
      "source_line": 159,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 478
    },
    {
      "rule_id": "SRC06.L0161",
      "source": "references/editorial-policy.md",
      "source_line": 161,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 480
    },
    {
      "rule_id": "SRC06.L0164",
      "source": "references/editorial-policy.md",
      "source_line": 164,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 483
    },
    {
      "rule_id": "SRC06.L0166",
      "source": "references/editorial-policy.md",
      "source_line": 166,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 485
    },
    {
      "rule_id": "SRC06.L0168",
      "source": "references/editorial-policy.md",
      "source_line": 168,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 487
    },
    {
      "rule_id": "SRC06.L0170",
      "source": "references/editorial-policy.md",
      "source_line": 170,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 489
    },
    {
      "rule_id": "SRC06.L0171",
      "source": "references/editorial-policy.md",
      "source_line": 171,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 490
    },
    {
      "rule_id": "SRC06.L0172",
      "source": "references/editorial-policy.md",
      "source_line": 172,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 491
    },
    {
      "rule_id": "SRC06.L0173",
      "source": "references/editorial-policy.md",
      "source_line": 173,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 492
    },
    {
      "rule_id": "SRC06.L0174",
      "source": "references/editorial-policy.md",
      "source_line": 174,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 493
    },
    {
      "rule_id": "SRC06.L0175",
      "source": "references/editorial-policy.md",
      "source_line": 175,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 494
    },
    {
      "rule_id": "SRC06.L0176",
      "source": "references/editorial-policy.md",
      "source_line": 176,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 495
    },
    {
      "rule_id": "SRC06.L0178",
      "source": "references/editorial-policy.md",
      "source_line": 178,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 497
    },
    {
      "rule_id": "SRC06.L0180",
      "source": "references/editorial-policy.md",
      "source_line": 180,
      "runtime_section": "Runtime source 6: references/editorial-policy.md",
      "runtime_line": 499
    },
    {
      "rule_id": "SRC07.L0001",
      "source": "references/promotion-policy.md",
      "source_line": 1,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 503
    },
    {
      "rule_id": "SRC07.L0003",
      "source": "references/promotion-policy.md",
      "source_line": 3,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 505
    },
    {
      "rule_id": "SRC07.L0005",
      "source": "references/promotion-policy.md",
      "source_line": 5,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 507
    },
    {
      "rule_id": "SRC07.L0007",
      "source": "references/promotion-policy.md",
      "source_line": 7,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 509
    },
    {
      "rule_id": "SRC07.L0009",
      "source": "references/promotion-policy.md",
      "source_line": 9,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 511
    },
    {
      "rule_id": "SRC07.L0011",
      "source": "references/promotion-policy.md",
      "source_line": 11,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 513
    },
    {
      "rule_id": "SRC07.L0012",
      "source": "references/promotion-policy.md",
      "source_line": 12,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 514
    },
    {
      "rule_id": "SRC07.L0013",
      "source": "references/promotion-policy.md",
      "source_line": 13,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 515
    },
    {
      "rule_id": "SRC07.L0014",
      "source": "references/promotion-policy.md",
      "source_line": 14,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 516
    },
    {
      "rule_id": "SRC07.L0015",
      "source": "references/promotion-policy.md",
      "source_line": 15,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 517
    },
    {
      "rule_id": "SRC07.L0017",
      "source": "references/promotion-policy.md",
      "source_line": 17,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 519
    },
    {
      "rule_id": "SRC07.L0019",
      "source": "references/promotion-policy.md",
      "source_line": 19,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 521
    },
    {
      "rule_id": "SRC07.L0021",
      "source": "references/promotion-policy.md",
      "source_line": 21,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 523
    },
    {
      "rule_id": "SRC07.L0022",
      "source": "references/promotion-policy.md",
      "source_line": 22,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 524
    },
    {
      "rule_id": "SRC07.L0023",
      "source": "references/promotion-policy.md",
      "source_line": 23,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 525
    },
    {
      "rule_id": "SRC07.L0024",
      "source": "references/promotion-policy.md",
      "source_line": 24,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 526
    },
    {
      "rule_id": "SRC07.L0026",
      "source": "references/promotion-policy.md",
      "source_line": 26,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 528
    },
    {
      "rule_id": "SRC07.L0028",
      "source": "references/promotion-policy.md",
      "source_line": 28,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 530
    },
    {
      "rule_id": "SRC07.L0030",
      "source": "references/promotion-policy.md",
      "source_line": 30,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 532
    },
    {
      "rule_id": "SRC07.L0031",
      "source": "references/promotion-policy.md",
      "source_line": 31,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 533
    },
    {
      "rule_id": "SRC07.L0032",
      "source": "references/promotion-policy.md",
      "source_line": 32,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 534
    },
    {
      "rule_id": "SRC07.L0033",
      "source": "references/promotion-policy.md",
      "source_line": 33,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 535
    },
    {
      "rule_id": "SRC07.L0034",
      "source": "references/promotion-policy.md",
      "source_line": 34,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 536
    },
    {
      "rule_id": "SRC07.L0035",
      "source": "references/promotion-policy.md",
      "source_line": 35,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 537
    },
    {
      "rule_id": "SRC07.L0036",
      "source": "references/promotion-policy.md",
      "source_line": 36,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 538
    },
    {
      "rule_id": "SRC07.L0038",
      "source": "references/promotion-policy.md",
      "source_line": 38,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 540
    },
    {
      "rule_id": "SRC07.L0040",
      "source": "references/promotion-policy.md",
      "source_line": 40,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 542
    },
    {
      "rule_id": "SRC07.L0042",
      "source": "references/promotion-policy.md",
      "source_line": 42,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 544
    },
    {
      "rule_id": "SRC07.L0043",
      "source": "references/promotion-policy.md",
      "source_line": 43,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 545
    },
    {
      "rule_id": "SRC07.L0044",
      "source": "references/promotion-policy.md",
      "source_line": 44,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 546
    },
    {
      "rule_id": "SRC07.L0045",
      "source": "references/promotion-policy.md",
      "source_line": 45,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 547
    },
    {
      "rule_id": "SRC07.L0046",
      "source": "references/promotion-policy.md",
      "source_line": 46,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 548
    },
    {
      "rule_id": "SRC07.L0047",
      "source": "references/promotion-policy.md",
      "source_line": 47,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 549
    },
    {
      "rule_id": "SRC07.L0049",
      "source": "references/promotion-policy.md",
      "source_line": 49,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 551
    },
    {
      "rule_id": "SRC07.L0051",
      "source": "references/promotion-policy.md",
      "source_line": 51,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 553
    },
    {
      "rule_id": "SRC07.L0053",
      "source": "references/promotion-policy.md",
      "source_line": 53,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 555
    },
    {
      "rule_id": "SRC07.L0054",
      "source": "references/promotion-policy.md",
      "source_line": 54,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 556
    },
    {
      "rule_id": "SRC07.L0055",
      "source": "references/promotion-policy.md",
      "source_line": 55,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 557
    },
    {
      "rule_id": "SRC07.L0056",
      "source": "references/promotion-policy.md",
      "source_line": 56,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 558
    },
    {
      "rule_id": "SRC07.L0058",
      "source": "references/promotion-policy.md",
      "source_line": 58,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 560
    },
    {
      "rule_id": "SRC07.L0060",
      "source": "references/promotion-policy.md",
      "source_line": 60,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 562
    },
    {
      "rule_id": "SRC07.L0062",
      "source": "references/promotion-policy.md",
      "source_line": 62,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 564
    },
    {
      "rule_id": "SRC07.L0063",
      "source": "references/promotion-policy.md",
      "source_line": 63,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 565
    },
    {
      "rule_id": "SRC07.L0064",
      "source": "references/promotion-policy.md",
      "source_line": 64,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 566
    },
    {
      "rule_id": "SRC07.L0065",
      "source": "references/promotion-policy.md",
      "source_line": 65,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 567
    },
    {
      "rule_id": "SRC07.L0066",
      "source": "references/promotion-policy.md",
      "source_line": 66,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 568
    },
    {
      "rule_id": "SRC07.L0067",
      "source": "references/promotion-policy.md",
      "source_line": 67,
      "runtime_section": "Runtime source 7: references/promotion-policy.md",
      "runtime_line": 569
    },
    {
      "rule_id": "SRC08.L0001",
      "source": "references/highlight-selection.md",
      "source_line": 1,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 573
    },
    {
      "rule_id": "SRC08.L0003",
      "source": "references/highlight-selection.md",
      "source_line": 3,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 575
    },
    {
      "rule_id": "SRC08.L0005",
      "source": "references/highlight-selection.md",
      "source_line": 5,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 577
    },
    {
      "rule_id": "SRC08.L0007",
      "source": "references/highlight-selection.md",
      "source_line": 7,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 579
    },
    {
      "rule_id": "SRC08.L0009",
      "source": "references/highlight-selection.md",
      "source_line": 9,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 581
    },
    {
      "rule_id": "SRC08.L0011",
      "source": "references/highlight-selection.md",
      "source_line": 11,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 583
    },
    {
      "rule_id": "SRC08.L0013",
      "source": "references/highlight-selection.md",
      "source_line": 13,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 585
    },
    {
      "rule_id": "SRC08.L0014",
      "source": "references/highlight-selection.md",
      "source_line": 14,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 586
    },
    {
      "rule_id": "SRC08.L0015",
      "source": "references/highlight-selection.md",
      "source_line": 15,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 587
    },
    {
      "rule_id": "SRC08.L0016",
      "source": "references/highlight-selection.md",
      "source_line": 16,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 588
    },
    {
      "rule_id": "SRC08.L0018",
      "source": "references/highlight-selection.md",
      "source_line": 18,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 590
    },
    {
      "rule_id": "SRC08.L0020",
      "source": "references/highlight-selection.md",
      "source_line": 20,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 592
    },
    {
      "rule_id": "SRC08.L0022",
      "source": "references/highlight-selection.md",
      "source_line": 22,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 594
    },
    {
      "rule_id": "SRC08.L0024",
      "source": "references/highlight-selection.md",
      "source_line": 24,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 596
    },
    {
      "rule_id": "SRC08.L0026",
      "source": "references/highlight-selection.md",
      "source_line": 26,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 598
    },
    {
      "rule_id": "SRC08.L0028",
      "source": "references/highlight-selection.md",
      "source_line": 28,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 600
    },
    {
      "rule_id": "SRC08.L0030",
      "source": "references/highlight-selection.md",
      "source_line": 30,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 602
    },
    {
      "rule_id": "SRC08.L0033",
      "source": "references/highlight-selection.md",
      "source_line": 33,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 605
    },
    {
      "rule_id": "SRC08.L0035",
      "source": "references/highlight-selection.md",
      "source_line": 35,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 607
    },
    {
      "rule_id": "SRC08.L0037",
      "source": "references/highlight-selection.md",
      "source_line": 37,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 609
    },
    {
      "rule_id": "SRC08.L0039",
      "source": "references/highlight-selection.md",
      "source_line": 39,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 611
    },
    {
      "rule_id": "SRC08.L0041",
      "source": "references/highlight-selection.md",
      "source_line": 41,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 613
    },
    {
      "rule_id": "SRC08.L0043",
      "source": "references/highlight-selection.md",
      "source_line": 43,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 615
    },
    {
      "rule_id": "SRC08.L0044",
      "source": "references/highlight-selection.md",
      "source_line": 44,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 616
    },
    {
      "rule_id": "SRC08.L0046",
      "source": "references/highlight-selection.md",
      "source_line": 46,
      "runtime_section": "Runtime source 8: references/highlight-selection.md",
      "runtime_line": 618
    },
    {
      "rule_id": "SRC09.L0001",
      "source": "references/product-knowledge-registry.md",
      "source_line": 1,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 622
    },
    {
      "rule_id": "SRC09.L0003",
      "source": "references/product-knowledge-registry.md",
      "source_line": 3,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 624
    },
    {
      "rule_id": "SRC09.L0005",
      "source": "references/product-knowledge-registry.md",
      "source_line": 5,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 626
    },
    {
      "rule_id": "SRC09.L0007",
      "source": "references/product-knowledge-registry.md",
      "source_line": 7,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 628
    },
    {
      "rule_id": "SRC09.L0008",
      "source": "references/product-knowledge-registry.md",
      "source_line": 8,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 629
    },
    {
      "rule_id": "SRC09.L0009",
      "source": "references/product-knowledge-registry.md",
      "source_line": 9,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 630
    },
    {
      "rule_id": "SRC09.L0010",
      "source": "references/product-knowledge-registry.md",
      "source_line": 10,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 631
    },
    {
      "rule_id": "SRC09.L0011",
      "source": "references/product-knowledge-registry.md",
      "source_line": 11,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 632
    },
    {
      "rule_id": "SRC09.L0012",
      "source": "references/product-knowledge-registry.md",
      "source_line": 12,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 633
    },
    {
      "rule_id": "SRC09.L0013",
      "source": "references/product-knowledge-registry.md",
      "source_line": 13,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 634
    },
    {
      "rule_id": "SRC09.L0015",
      "source": "references/product-knowledge-registry.md",
      "source_line": 15,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 636
    },
    {
      "rule_id": "SRC09.L0017",
      "source": "references/product-knowledge-registry.md",
      "source_line": 17,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 638
    },
    {
      "rule_id": "SRC09.L0018",
      "source": "references/product-knowledge-registry.md",
      "source_line": 18,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 639
    },
    {
      "rule_id": "SRC09.L0019",
      "source": "references/product-knowledge-registry.md",
      "source_line": 19,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 640
    },
    {
      "rule_id": "SRC09.L0020",
      "source": "references/product-knowledge-registry.md",
      "source_line": 20,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 641
    },
    {
      "rule_id": "SRC09.L0021",
      "source": "references/product-knowledge-registry.md",
      "source_line": 21,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 642
    },
    {
      "rule_id": "SRC09.L0023",
      "source": "references/product-knowledge-registry.md",
      "source_line": 23,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 644
    },
    {
      "rule_id": "SRC09.L0025",
      "source": "references/product-knowledge-registry.md",
      "source_line": 25,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 646
    },
    {
      "rule_id": "SRC09.L0027",
      "source": "references/product-knowledge-registry.md",
      "source_line": 27,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 648
    },
    {
      "rule_id": "SRC09.L0029",
      "source": "references/product-knowledge-registry.md",
      "source_line": 29,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 650
    },
    {
      "rule_id": "SRC09.L0031",
      "source": "references/product-knowledge-registry.md",
      "source_line": 31,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 652
    },
    {
      "rule_id": "SRC09.L0033",
      "source": "references/product-knowledge-registry.md",
      "source_line": 33,
      "runtime_section": "Runtime source 9: references/product-knowledge-registry.md",
      "runtime_line": 654
    },
    {
      "rule_id": "SRC10.L0001",
      "source": "references/final-check.md",
      "source_line": 1,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 658
    },
    {
      "rule_id": "SRC10.L0003",
      "source": "references/final-check.md",
      "source_line": 3,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 660
    },
    {
      "rule_id": "SRC10.L0005",
      "source": "references/final-check.md",
      "source_line": 5,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 662
    },
    {
      "rule_id": "SRC10.L0007",
      "source": "references/final-check.md",
      "source_line": 7,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 664
    },
    {
      "rule_id": "SRC10.L0009",
      "source": "references/final-check.md",
      "source_line": 9,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 666
    },
    {
      "rule_id": "SRC10.L0011",
      "source": "references/final-check.md",
      "source_line": 11,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 668
    },
    {
      "rule_id": "SRC10.L0013",
      "source": "references/final-check.md",
      "source_line": 13,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 670
    },
    {
      "rule_id": "SRC10.L0015",
      "source": "references/final-check.md",
      "source_line": 15,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 672
    },
    {
      "rule_id": "SRC10.L0017",
      "source": "references/final-check.md",
      "source_line": 17,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 674
    },
    {
      "rule_id": "SRC10.L0019",
      "source": "references/final-check.md",
      "source_line": 19,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 676
    },
    {
      "rule_id": "SRC10.L0021",
      "source": "references/final-check.md",
      "source_line": 21,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 678
    },
    {
      "rule_id": "SRC10.L0023",
      "source": "references/final-check.md",
      "source_line": 23,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 680
    },
    {
      "rule_id": "SRC10.L0025",
      "source": "references/final-check.md",
      "source_line": 25,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 682
    },
    {
      "rule_id": "SRC10.L0027",
      "source": "references/final-check.md",
      "source_line": 27,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 684
    },
    {
      "rule_id": "SRC10.L0029",
      "source": "references/final-check.md",
      "source_line": 29,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 686
    },
    {
      "rule_id": "SRC10.L0031",
      "source": "references/final-check.md",
      "source_line": 31,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 688
    },
    {
      "rule_id": "SRC10.L0033",
      "source": "references/final-check.md",
      "source_line": 33,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 690
    },
    {
      "rule_id": "SRC10.L0035",
      "source": "references/final-check.md",
      "source_line": 35,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 692
    },
    {
      "rule_id": "SRC10.L0037",
      "source": "references/final-check.md",
      "source_line": 37,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 694
    },
    {
      "rule_id": "SRC10.L0038",
      "source": "references/final-check.md",
      "source_line": 38,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 695
    },
    {
      "rule_id": "SRC10.L0039",
      "source": "references/final-check.md",
      "source_line": 39,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 696
    },
    {
      "rule_id": "SRC10.L0040",
      "source": "references/final-check.md",
      "source_line": 40,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 697
    },
    {
      "rule_id": "SRC10.L0041",
      "source": "references/final-check.md",
      "source_line": 41,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 698
    },
    {
      "rule_id": "SRC10.L0042",
      "source": "references/final-check.md",
      "source_line": 42,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 699
    },
    {
      "rule_id": "SRC10.L0044",
      "source": "references/final-check.md",
      "source_line": 44,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 701
    },
    {
      "rule_id": "SRC10.L0046",
      "source": "references/final-check.md",
      "source_line": 46,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 703
    },
    {
      "rule_id": "SRC10.L0047",
      "source": "references/final-check.md",
      "source_line": 47,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 704
    },
    {
      "rule_id": "SRC10.L0048",
      "source": "references/final-check.md",
      "source_line": 48,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 705
    },
    {
      "rule_id": "SRC10.L0049",
      "source": "references/final-check.md",
      "source_line": 49,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 706
    },
    {
      "rule_id": "SRC10.L0050",
      "source": "references/final-check.md",
      "source_line": 50,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 707
    },
    {
      "rule_id": "SRC10.L0051",
      "source": "references/final-check.md",
      "source_line": 51,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 708
    },
    {
      "rule_id": "SRC10.L0052",
      "source": "references/final-check.md",
      "source_line": 52,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 709
    },
    {
      "rule_id": "SRC10.L0053",
      "source": "references/final-check.md",
      "source_line": 53,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 710
    },
    {
      "rule_id": "SRC10.L0054",
      "source": "references/final-check.md",
      "source_line": 54,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 711
    },
    {
      "rule_id": "SRC10.L0055",
      "source": "references/final-check.md",
      "source_line": 55,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 712
    },
    {
      "rule_id": "SRC10.L0056",
      "source": "references/final-check.md",
      "source_line": 56,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 713
    },
    {
      "rule_id": "SRC10.L0057",
      "source": "references/final-check.md",
      "source_line": 57,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 714
    },
    {
      "rule_id": "SRC10.L0059",
      "source": "references/final-check.md",
      "source_line": 59,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 716
    },
    {
      "rule_id": "SRC10.L0061",
      "source": "references/final-check.md",
      "source_line": 61,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 718
    },
    {
      "rule_id": "SRC10.L0062",
      "source": "references/final-check.md",
      "source_line": 62,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 719
    },
    {
      "rule_id": "SRC10.L0063",
      "source": "references/final-check.md",
      "source_line": 63,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 720
    },
    {
      "rule_id": "SRC10.L0065",
      "source": "references/final-check.md",
      "source_line": 65,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 722
    },
    {
      "rule_id": "SRC10.L0067",
      "source": "references/final-check.md",
      "source_line": 67,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 724
    },
    {
      "rule_id": "SRC10.L0068",
      "source": "references/final-check.md",
      "source_line": 68,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 725
    },
    {
      "rule_id": "SRC10.L0069",
      "source": "references/final-check.md",
      "source_line": 69,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 726
    },
    {
      "rule_id": "SRC10.L0070",
      "source": "references/final-check.md",
      "source_line": 70,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 727
    },
    {
      "rule_id": "SRC10.L0071",
      "source": "references/final-check.md",
      "source_line": 71,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 728
    },
    {
      "rule_id": "SRC10.L0072",
      "source": "references/final-check.md",
      "source_line": 72,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 729
    },
    {
      "rule_id": "SRC10.L0073",
      "source": "references/final-check.md",
      "source_line": 73,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 730
    },
    {
      "rule_id": "SRC10.L0074",
      "source": "references/final-check.md",
      "source_line": 74,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 731
    },
    {
      "rule_id": "SRC10.L0075",
      "source": "references/final-check.md",
      "source_line": 75,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 732
    },
    {
      "rule_id": "SRC10.L0076",
      "source": "references/final-check.md",
      "source_line": 76,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 733
    },
    {
      "rule_id": "SRC10.L0077",
      "source": "references/final-check.md",
      "source_line": 77,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 734
    },
    {
      "rule_id": "SRC10.L0078",
      "source": "references/final-check.md",
      "source_line": 78,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 735
    },
    {
      "rule_id": "SRC10.L0079",
      "source": "references/final-check.md",
      "source_line": 79,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 736
    },
    {
      "rule_id": "SRC10.L0080",
      "source": "references/final-check.md",
      "source_line": 80,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 737
    },
    {
      "rule_id": "SRC10.L0081",
      "source": "references/final-check.md",
      "source_line": 81,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 738
    },
    {
      "rule_id": "SRC10.L0082",
      "source": "references/final-check.md",
      "source_line": 82,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 739
    },
    {
      "rule_id": "SRC10.L0083",
      "source": "references/final-check.md",
      "source_line": 83,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 740
    },
    {
      "rule_id": "SRC10.L0084",
      "source": "references/final-check.md",
      "source_line": 84,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 741
    },
    {
      "rule_id": "SRC10.L0085",
      "source": "references/final-check.md",
      "source_line": 85,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 742
    },
    {
      "rule_id": "SRC10.L0086",
      "source": "references/final-check.md",
      "source_line": 86,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 743
    },
    {
      "rule_id": "SRC10.L0088",
      "source": "references/final-check.md",
      "source_line": 88,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 745
    },
    {
      "rule_id": "SRC10.L0090",
      "source": "references/final-check.md",
      "source_line": 90,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 747
    },
    {
      "rule_id": "SRC10.L0091",
      "source": "references/final-check.md",
      "source_line": 91,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 748
    },
    {
      "rule_id": "SRC10.L0092",
      "source": "references/final-check.md",
      "source_line": 92,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 749
    },
    {
      "rule_id": "SRC10.L0093",
      "source": "references/final-check.md",
      "source_line": 93,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 750
    },
    {
      "rule_id": "SRC10.L0094",
      "source": "references/final-check.md",
      "source_line": 94,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 751
    },
    {
      "rule_id": "SRC10.L0095",
      "source": "references/final-check.md",
      "source_line": 95,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 752
    },
    {
      "rule_id": "SRC10.L0096",
      "source": "references/final-check.md",
      "source_line": 96,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 753
    },
    {
      "rule_id": "SRC10.L0097",
      "source": "references/final-check.md",
      "source_line": 97,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 754
    },
    {
      "rule_id": "SRC10.L0098",
      "source": "references/final-check.md",
      "source_line": 98,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 755
    },
    {
      "rule_id": "SRC10.L0099",
      "source": "references/final-check.md",
      "source_line": 99,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 756
    },
    {
      "rule_id": "SRC10.L0100",
      "source": "references/final-check.md",
      "source_line": 100,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 757
    },
    {
      "rule_id": "SRC10.L0101",
      "source": "references/final-check.md",
      "source_line": 101,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 758
    },
    {
      "rule_id": "SRC10.L0102",
      "source": "references/final-check.md",
      "source_line": 102,
      "runtime_section": "Runtime source 10: references/final-check.md",
      "runtime_line": 759
    }
  ],
  "hash_algorithm": "sha256-lf-normalized-v1"
}

## Embedded source: references/runtime-current.md

# C2 Universal Core 0.4.7 / Skill 0.4.86｜唯一运行规则正文

本文件为构建生成的日常运行正文。其下各权威源文件按原文收录；不要手工编辑本文件。
源文件 → 规则行 ID → 本文件源章节及行号的完整映射见同目录 `runtime-manifest.json`。
普通运行先按入口 `SKILL.md` 校验版本化执行摘要；摘要有效时复用，缺失或失效时读取本完整正文。条件文件仅按规则需要读取。

## Runtime source 1: `references/ai-first-constitution.md`

# AI-First Constitution

本文件是 C2 Universal 的最高架构约束。任何版本、平台适配、长文本优化、知识包扩展或测试体系不得与本文件冲突。

## 1. 决策权

AI 负责商品识别与切换、指代、归属、卖点与购买价值、重复判断、内容顺序与重组、多方案分配、合规语境和最终取舍。工具只能提供机械证据或降低读取/计算成本，不能替代语义决策。

## 2. 组织式逻辑职责

- 组织职责是同一 AI 的思考与责任划分，不创建多个模型、串行 Agent、独立提示词调用或额外语义轮次。
- Chief Decision Editor 在硬规则内统筹并裁决；商品事实与边界官对已禁内容、商品归属和证据边界拥有否决权；购买决策架构师负责动态策略；购买决策剪辑师执行原话选择与编排；成片质量审计官完成现有的一次终检。
- 职责分明不等于增加模型或签核。普通任务仍由同一 AI 完成一次语义分析和一次终检；多商品时保留用户确认目标商品的关口；开头按用户指令自动分流：未指定时由同一 AI 按 references/editorial-policy.md 识别、三问审核、推荐一个并等待用户选择，选择前不编排；已指定时定位并锁定来源字幕，跳过开头质量选择流程，直接进入共用编排。执行遵循 `references/runtime-contract.md` 与 `references/clip-selection-policy.md`。

## 3. 主路径必须无工具硬依赖

- 每个新功能必须先定义仅依赖 AI 与可取得文本的可执行主路径。
- 日常 SRT/逐条时长任务只依赖 AI 与可取得文本，不调用 Python、脚本、CLI、API、联网能力或 JSON 中间流水线；这些都不能成为普通任务进入门槛。
- Python 仅用于开发、构建与测试；发布回归可运行机械验收，但日常剪辑流程不得调用。
- 工具不可用时，只要文本仍可可靠取得，继续执行；在交付中如实写明实际核验方式。
- 只有原始输入无法取得、存在无法补齐的截断、来源范围无法确认或用户要求的能力本身不存在时，才暂停受影响部分。

## 4. 工具允许做什么

允许：分段读取、范围提取、序号/时间码定位、累计时长、编号/格式检查、查找确切文本、生成测试数据。

工具不能直接决定：哪个商品正在被讲、某句属于哪个目标商品、某句是否具有购买价值、两段是否语义重复、开头优劣、如何分配多方案、具体语境是否合规。这些由 AI 结合上下文判断。

## 5. 动态结构与知识包

- 内容结构根据本商品、顾客决策逻辑、原话证据、顾虑、适配条件和独立购买理由动态构建；不得退回固定类目模板或预设卖点顺序。
- 产品知识包只提供属性事实提醒、证据边界、条件与归属风险；不得拥有开头选择、卖点排序、成交位置、内容结构、话题或取舍权。
- 未注册类别不构成阻断；不把相近商品知识移植成当前商品事实。

## 6. 反过度工程

- 不为“可程序验收”牺牲自然语言理解质量。
- 不恢复逐条 JSON 语义台账、职责串行签核、重复环境测试或“程序没跑就不能交付”的架构。保留多商品任务中的“先确认目标商品”关口；仅未指定开头时保留候选展示、单一推荐和用户选择关口，用户已指定时直接定位锁定并进入共用编排。其余分析和编排仍由同一 AI 在现有语义分析内完成。
- 需要更高可靠性时，将来源与购买信息判断整合到同次语义筛选/编排中；不以增加独立遗漏扫描、全文复查、台账或模型轮次换取形式检查。

## 7. 未来修改验收

每次升级必须核实：
1. AI 是否仍是所有语义判断的最终决策者，职责层级和否决边界是否清楚？
2. 工具全部不可用时，只要文本可读，核心任务是否仍能完成？
3. 是否新增隐性环境前置条件或角色间串行门槛？
4. 知识包是否只约束事实，没有接管内容结构？
5. 是否按用户明确指令自动识别开头模式且不显示模式菜单；未指定时，完整信息池后全量识别潜在钩子，精准判断开头价值，依新三问审核并展示有选择价值的候选、推荐一个后等待用户选择；已指定时，能可靠定位即完整锁定来源字幕并跳过所有开头质量审核、候选、推荐和二次选择，不擅自修改。两种模式均沿用商品归属与合规边界并调用同一成片编排。默认两条仅为未指定模式中的产出目标，不得凑数、降低审核标准或自动选中推荐项。前 2 秒、前 5 秒及 1.5 倍速时间参照等未指定模式规则保持；两模式其余冻结业务规则保持。

任一答案不符合本宪章，修改不得发布。

## 8. 固定版本更新协议

未来每次修改按 references/update-protocol.md 的审查、否决项、版本记录和同步核实执行。协议只约束开发与发布，不增加日常剪辑流程。

## Runtime source 2: `references/runtime-contract.md`

# C2 Universal 0.4.7｜运行契约

本文件定义唯一运行入口、素材读取边界、单次语义分析的资料复用方式和固定交付格式，遵循 AI-First 单 AI 架构。商品事实与全局硬规则优先。动态购买决策、全片观看动力及主体末尾价值承接按 `references/editorial-policy.md`；开头按明示指令和输入结构分流。用户后续说“按我发的开头”等指回前文时，回溯并锁定唯一对应的先前口播；定位不唯一仅询问必要信息，不回候选流程。未指定时由 AI 筛选、审核并推荐，用户自主选择；已指定且定位成功时通常直接锁定并进入共用编排。若指定开头存在明显源序跳段风险，先按 `references/editorial-policy.md` 提示风险、给候选和建议并等用户选择。正式禁词、促单、时长与质量判定仍按各自权威规则执行。

## 入口、版本与输入

- 当前唯一业务内核为 Core `0.4.7`、Skill `0.4.86`。唯一触发词为 `srt文案`、`srt切片文案`、`str文案`、`C2完整精简版`；通用词 `切片文案` 不触发 C2。
- 正式输入为 SRT 或逐条时长文本。只有 MP4 时请用户提供文本；同时提供 SRT/MP4 时按文本剪辑，不声称已核验未查看的画面或原声，不伪造字幕、序号或时间。
- B 商品识别判定顺序为：先识别当前字幕 -> 查看必要前后文 -> 主商品/独立讲解商品/搭配辅助/仅提及/归属待定 -> 商品切换及关联关系。使用必要相邻原始字幕确认商品身份、代词指向和关联；当前句不能确定时先看必要前后文，上下文可确认则归属，上下文仍不能确认则归属待定，禁止猜测。
- 上下文核对后仍按现有类别归类为主商品、独立讲解商品、搭配辅助或归属待定；仅提及单独标注，不据此猜测身份。
- 商品编号不能单独作为商品身份；不同商品事实不得互相转移。搭配辅助不得仅因被提到就变成独立商品，多商品搭配不是混编错误；同款不同颜色/尺码不自动拆成不同商品，只有存在独立商品事实时才按现有规则处理。
- 归属待定不得强行并入目标商品。
- 商品身份归属与评价对象归属分开判定：每个讲解窗口分别确认正在讲解的主商品、搭配辅助单品，以及每句属性、体验或效果评价的是单品还是完整穿搭。不能因目标商品在窗口中被提到，或窗口包含穿法效果，就把窗口归给目标商品；“X 配一个马甲/毛衣/外套”等表达中，被“配”上的单品先判为搭配辅助，除非原话及上下文显示讲解已切换到该单品。保暖、美观等由多件单品共同形成的效果归给完整穿搭，不转记为其中某件单品的商品效果。目标商品只是搭配辅助时，该窗口不并入目标商品窗口；目标商品是当前讲解主商品且穿搭展示与讲解连续时，可保留相关片段，但仍把组合效果标为穿搭效果。窗口归属与评价对象不一致时分别保留，不得用商品词出现或单句效果反推商品身份；必要上下文仍不能确认时标为归属待定。
- 对准备入片的每句商品属性、穿着体验、效果、销量或受欢迎度陈述，都要确认它实际评价的对象和范围是目标款、其他单品、整套穿搭、主播/店铺历史销量、品类/季节需求，还是尚待确认。依据本句点名、连续问答、明确指代、同一件商品未中断的展示讲解或实际核实且足以识别商品的画面；不能用后面才出现的商品名称或仅有搭配关系倒推前句的对象。换款、换穿、拿起或脱下另一件衣服、转述买家反馈后，重新确认后续陈述的对象和范围。若原话明确指向同一目标 SKU，可保留有时间限定的历史销量事实，但不得外推为当前销量；主播/店铺的未指明款历史销量及品类/季节需求不得挪作该 SKU 的销量、热度或需求。必要上下文仍不足时，将该完整字幕句或必要语义单元标为归属待定，不并入目标商品事实或卖点，其余归属明确的内容照常使用。本判断融入现有语义分析，不新增逐句台账或运行阶段。
- 若存在两件及以上可独立讲解的商品且用户未指定目标，先只呈现商品身份、原始讲解窗口、核心点、商品关系和待确认归属，并等待用户选择商品。确认前不得生成开头候选、筛选商品专属开头、展示开头候选或编排成片。确认后才为所选商品生成开头候选。
- 目标商品已明确或只有一件可独立讲解的商品时，不增加商品选择关口；继续完整读取目标商品全部有效窗口。
- 已指定商品不重复询问；仅在存在多件独立讲解商品且用户未指定目标时使用现有选择关口，搭配辅助不触发额外选择。
- 执行摘要的首次读取、有效性检查、复用和失效刷新遵循 `SKILL.md`；摘要有效时不要求每次完整重读运行正文。摘要从属于当前规则源。

### 现有逻辑职责（同一 AI）

**运行方式是一个 AI、一次语义分析、一次终检。**下列英文名称仅对应现有逻辑职责，不代表新 Agent、模型或调用：Chief Decision Editor（总决策编辑）统筹用户目标并按用户授权维护唯一词库；Product Purchase-Decision Architect（商品购买决策架构师）完整识别信息并控制粒度、设计正式命中与风险提示边界，仅在未指定模式按动态顾客心理驱动机制识别、审核、比较并推荐开头；Product Facts & Boundaries Officer（商品事实与边界官）核对商品归属、证据、条件和合规边界，对硬边界有否决权；Purchase-Decision Editor（购买决策剪辑师）仅在用户选定开头或指定开头已锁定后分别编排成片，并按原话保留全部有效信息；Final Quality Auditor（成片质量审计官）只对实际生成的成片执行现有一次终检并要求局部修复。角色不得越过全局硬规则；事实与边界官的否决不能由转化诉求推翻，总决策编辑不得豁免已确认禁令或跳过硬性失败项。

## 完整信息池与开头比较

全局内容准入 A 覆盖开头、主体、促单和所有候选内容，分类及陌生观众视角见 `references/content-admission-policy.md`；A 与本契约中的 B 商品识别/归属分别判断。它们共同沿用现有语义分析和最终终检，不改变下面既有顺序、用户关口或交付。

### 违禁词扫描顺序

每个输入任务先解析 MATERIAL_COMPLIANCE_GATE：当前任务明确指令 > 用户此前明确设定的长期状态 > 默认 OFF；用户明确要求材质审核时仅当前任务 ON，材质词出现本身不触发。然后严格按以下顺序执行：**原始 SRT 扫描 → 违禁句过滤 → 卖点信息池建立 → 板块编排 → 最终成片复扫 → 序号核验**。先完整解析原始字幕并保留原始序号。ON 时扫描并执行原有材质直接词条及已登记动物皮毛专项；OFF 时两者不参与任何自动拦截，保留原话并允许其参加商品识别、开头筛选、信息池、编排和促单。两种状态均扫描其他直接词条，并对语境词条结合当前句、必要上下文及商品归属判断。只有确认构成商品绝对化宣传才排除该完整字幕句；明确普通序数、操作顺序或时间安排放行；无法确定的语境只提示复核。`首选`在商品广告、商品推荐、搭配推荐、种草和购买建议中不得以个人意见或缺少购买指令为由放行，也不得凭客观事实证明解除拦截。疑似 ASR、谐音、简称和未入库表达与明确命中、已确认等价表达、无法确定表达分开记录；不自动拦截疑似项，不自动扩词。

最终文案和成片必须再次扫描。ON 时材质专项按原规则复扫；OFF 时材质命中不作为失败项。两种状态均执行绝对化、质量承诺、链接/购物入口及其他独立规则；标题/话题中的羽绒、鹅绒服、翡翠限制始终独立执行。直接命中或确认属于商品绝对化宣传的句子为失败项；被过滤的原始序号不得在板块编排、修复或补齐上下文时重新进入成片。扫描上下文只用于识别语义和商品归属，不扩大删除范围；严禁改写命中句或连带删除前后字幕。促单中的绝对化表达照常审核。价格本身不是禁词；来源可核验且对应当前商品/SKU 的真实标价可保留在主体正文，结尾促单价格仍按既有动态交易规则处理。

1. 完整解析来源并确认读取范围。为每条字幕保留不可变原始映射：原始序号、逐字原话、时间码或精确时长、来源顺序。存在缺行、重复编号、倒置时间、非正时长、乱码或截断时标明范围；未解析范围为 BLOCKED，不得当作已检查或据此推断。
2. 依现有规则识别商品及讲解窗口；目标不明确且存在多个独立讲解商品时，先等待用户选择商品。商品已明确或只有一件商品时不增加选择关口。商品识别与归属判断继续沿用原有机制。
3. 在同一次语义分析中根据用户明示意图和输入结构确定开头模式，不显示模式菜单。用户明确指定开头时，或在 C2 成片任务中明确目标商品后紧接商品名单独提供一段完整商品口播，且没有标注为参考、核对、改写或正文内容、没有要求另选开头，并能唯一匹配到该商品窗口中的连续字幕时，按指定开头处理。只有商品名和 SRT、没有单独口播文案，或用户明确要求 AI 选择开头时，按未指定模式执行。用户明确要求仅核对、改写或将文案用于主体时，按指定用途处理。定位允许不影响匹配的标点、空格及合理转写差异，最终使用来源字幕和真实序号。多个结果无法区分或起止边界不可靠时，只询问解决定位歧义所需的信息并暂停成片，不虚构、不回退模式一或自行替换。
4. **未指定开头：**完整读取目标商品有效窗口并建立完整信息池，再按 `references/editorial-policy.md` 全量识别潜在钩子，对实际候选执行前2秒/前5秒判断及唯一新三问，动态竞争后展示仍有选择价值的候选。候选附简短、开放的入口角度标签；用户从有限候选中的选择仅记录为本轮选择，不据此推断长期偏好或缩窄后续全量搜索。AI只推荐一个，有3/3候选时从中推荐。AI展示候选和推荐后必须停止并等待用户明确选择1–3个开头；推荐不等于选择，不得自动选中推荐项或代选。用户选择几个开头，就生成几条独立成片；用户选择前不进入正式成片编排。候选展示及推荐仅属于本模式。
5. **指定开头：**正常情况下跳过候选搜索、候选筛选、最小充分钩子判断、前2秒/前5秒审核、三问、其他质量评价、同类竞争、AI推荐、候选展示及二次选择。定位后核对源序号连续性；单纯非连续编号本身不触发，只有多处大跨度或逆序跳转等明显风险才需提醒。若可能导致画面/语境脱节，列出跳转与风险，给出原指定方案及降低跳段风险的可执行候选，明确推荐并等待用户选择。替代候选必须来自同一指定内容或其相邻必要承接，不能拿无关的连续字幕替换原意；每项按原话和来源编号呈现。只凭字幕文本时标为可能风险，不能声称已核实画面；小间隔、相邻拆行不触发。该例外只解决剪辑连续性，不做开头质量评价。用户选择后锁定所选版本，再继续建立完整目标商品信息池并调用共用成片编排；不得静默替换或代选。若未触发例外，指定内容直接锁定。最终指定版本位于成片最前并保持完整、原内部顺序；不必要地重复到主体或促单的字幕不再使用。若开头含有现行明确禁用内容，或与目标商品存在由现有商品归属规则确认的冲突，指出对应字幕和既有依据，不输出违规或跨商品成片，也不替换开头。
6. **两种模式共用**首次容量规划、重复表达竞争、主体动态编排、购买价值递进、情绪驱动型促单、时长、现有合规、商品归属、一次终检和固定五部分交付。未指定模式按用户选择数量分别成片；指定模式一个开头默认一条，除非用户明确要求其他数量。多个指定开头按现有对应关系分别编排；同一指定开头生成多条时开头保持一致，后续只调用已生效的差异化机制，不新增裂变模块。

### 文本上下文与事件连续性

仅凭可靠字幕文本即可执行；不要求视频或图片。重排前为每个重要对象、代词、穿着/展示动作、顾客问题、主播回应和前置条件跟踪上下文关系：待回应、延迟回应、已回应、删除但保留必要铺垫、无法确定。跨窗口引用必须保留让对象可识别的原话与必要铺垫；动作与结果不得拆开成不连贯片段。若回应被移除，应确认问题或铺垫也已合理移除；关系无法确定时不得强行拼接，并标明待核。

## 工具、终检与修复

- 日常执行不调用 Python、脚本或外部工具，不生成或依赖 JSON 中间流水线；AI 直接依据可靠文本、不可变序号/原话/时长映射及原有语义判断完成工作。工具不可用不是前置条件；日常核验方式标记为“模型逐条对照”。逐句精确对源、逐条序号与最终顺序都必须可核实，否则阻断交付，不称为程序核验。
- 每条方案在写正文前完成首次容量规划，首稿直接以优化后的选段为基础；不得等用户指出过长后才开始压缩。全片统一按 1.5 倍速估算（预计成片时长 = 原始选段累计时长 ÷ 1.5），折算后 90 秒为目标。超过 90 秒比较板块增量；100 秒为可接受参考，超过 100 秒逐条复核且不自动截断。SRT 按连续源序号组计算“末条 end − 首条 start”并计组内间隔，逐条时长文本逐项相加，再按 1.5 倍速折算；时长显示采用整秒级粗估，阈值按未取整的折算时长判断。第一、三部分按每条成片分别复用同一最终计划记录中的源时长和 `playback_duration_display`；字幕定位保留原始时间码或原始序号。
- 现有 Final Quality Auditor 在同一次任务内只对实际写出的成片完成一次终检：逐条核验适用覆盖、来源、归属、证据、条件、原话、合规和上下文连续性。方案数量与时长例外按唯一规则；不新增 Agent、模型轮次或独立台账。
- 失败时按根因只修复受影响片段，并核对相邻语境；相同根因最多三轮实质修复。复修后重验导致失败的项目及受影响回归，并完成一次最终整体验收；只重出受影响段落，不重写整份五部分。不得通过删点、降低标准或隐藏 BLOCKED/FAIL 换取通过。

## 固定五部分交付

以下顺序和内容固定，不添加第六部分：

### 一、文件解析结果

按固定短句模板填写：`文件解析：{文件名}；{SRT/逐条时长文本}；{Standard/Long Context}；窗口 {数量}；入选 {条数} 条/{组数} 组；各方案时长（按第三部分方案顺序逐项对应）：{方案标识：原始选段 {源时长}；预计成片 {playback_duration_display}；……}；{脚本核验/模型逐条对照}。范围：{已核对范围或 BLOCKED 的 parsed_ranges/unparsed_ranges}。待核：{合规风险/事实待核实/关键限制，无则写“无”}。` 不声称未实际执行的脚本检查。第一部分为每条实际成片分别列出原始选段和预计时长，按第三部分方案顺序逐项对应；各计划时长分别列明，第一、三部分配对数值均取自对应方案的同一最终计划记录，不得跨方案合计或移用。

### 二、商品识别

列出目标商品、别称、离散讲解窗口及必要归属说明；只有确实辅助事实判断时才说明参考的商品知识包。

### 三、最佳成片方案

先按模式执行：未指定开头时全量识别潜在钩子并精准筛选，只展示仍具备实际选择价值的候选；有独立价值的未通过/待核项仍可展示，明显弱势项不展示。AI只推荐一个，有3/3时从中推荐，之后等待用户明确选择1–3个开头；推荐不代替选择，用户选择前不得自动选中推荐项或进入正式成片编排。用户选择几个开头，就生成几条独立完整成片；不得预选推荐项。默认两条视频是产出目标，不得凑数或放宽三问。用户已指定开头时，默认直接展示锁定的原始字幕及来源并完成成片；仅当源序显示多处大跨度/逆序跳段风险时，先报告具体跳转、展示原指定版与降低风险的候选、给出一个建议并等待用户选择，所列选项只依据真实原字幕，不宣称未核实的画面效果。用户选择后才编排；一个指定开头默认对应一条，用户明确要求多条时依现有规则执行。多商品确认、逐条全量覆盖、整条视频连贯性优先、观看动力与购买价值递进、促单结尾和容量复核唯一按 references/clip-selection-policy.md 执行。

每版列本条核心角度、购买决策路径、预计时长、原始选段时长、按播放顺序排列的真实原话和来源序号，并简述核心与补充理由、重要未采用内容及原因。普通未采用内容最多三条、每条一行；容量复核后省略的有效板块逐项列明其信息和针对本条核心的理由；风险、待核实事实与关键限制另列，不计入三条限额。原话逐字保留；疑点紧邻对应片段标明。

### 四、作品标题与话题

每版恰好一个标题、五个话题。根据当前商品和该版真实主线动态生成；不得套用知识包标签或编造事实、价格、库存、功效，并执行正式词库与字段特例。

### 五、原始 SRT 序号

按播放顺序列出来源序号。所有方案放在同一个文本代码框中，每版一行，以半角逗号分隔且无空格；方案间空一行。代码框内不放其他文字，不伪造序号。

序号是强制验收红线：从不可变原始映射逐条核对成片中的每句原话、原始序号和时长；第五部分从同一最终成片选择记录按播放顺序生成，再逐项核对其与原始序号及成片正文完全一致。序号错误、错配、改写或无法核实时为 FAIL/BLOCKED，禁止交付。日常由 AI 按文本逐条对照；发布回归的机械测试是开发验收，不进入日常运行。

各方案时长、板块顺序、逐条覆盖和容量复核唯一遵循 `references/clip-selection-policy.md`；促单判断、筛选和结尾唯一遵循 `references/promotion-policy.md`。日常输出仅此五部分。

## Runtime source 3: `references/content-admission-policy.md`

# Universal Core｜全局内容准入规则

本文件是 A「全局内容准入」的唯一权威规则。A 覆盖开头、主体、促单及所有进入候选池的内容。A 全局内容准入优先于 B 商品身份识别：先判 A 是否准入，再由 B 判断准入内容的商品身份和归属；商品身份已经确认也不改变 A 的排除结论。执行仍属于现有的一次语义分析和最终成片终检，不新增阶段、评分、Agent 或用户关口。

## 四种准入结论

- **准入**：表达具有可独立理解的消费者内容价值，或是理解相邻有效内容所需的情绪、故事、说明或自然承接。
- **条件准入**：内容本身有价值，但只有在最终候选/成片保留了所需解释、对应语音或足以识别对象的实际画面后才可保留。
- **排除**：链接及直播购物入口相关内容一律硬性排除，包括商品链接、链接编号、商品卡、购物车、橱窗，以及寻找、识别、点击、选购或操作这些入口的话术；即使同句夹带颜色、尺码、商品信息或其他消费者价值，也不得准入。链接问答跨字幕构成完整语义单元时，整组问题和回答一并排除。纯直播运营、后台操作、互动指令、倒计时、临时改价、加购/结算等现场流程在没有独立消费者内容价值时仍排除；或必要对象在最终切片中无法理解。
- **待核**：现有证据无法判断实际语用功能、关键事实或观看者是否能识别指代。待核内容不当作已准入，不猜测、不改写补救。

结论依据完整表达在当下语境中的实际语用功能，不按孤立关键词作黑名单，也不靠词语或数字外形机械拦截。“直播间”“姐妹”等称呼不指向购物入口时，不得仅因“直播间”“姐妹”出现在无关商品表达中而排除该表达；普通商品名称或商品编号也不能只因含数字就判为链接编号。链接/购物入口关系一旦成立，链接相关内容一律硬性排除，不因同句包含材质、版型、穿着体验、故事、情绪、穿搭、有效尺码/颜色选择、溯源核对或购买决策价值而放行。没有链接/入口关系的商品内容，仍按其消费者价值判断；情绪、故事和必要承接可以有价值，不能要求每条内容单独提供购买理由。

链接相关内容一律硬性排除，并实行全局硬性排除：无论夹带颜色、尺码、商品信息或其他消费者价值，均不得放行。商品链接、直播链接编号、商品卡/购物车/橱窗入口，以及通过这些入口寻找、识别、点击、选择商品或执行购买操作的话术均不得进入成片。不得删除词语、截取子句、改写或重组抢救。纯操作表达也按功能排除，而非单看字面。必须区分实际的直播链接编号与真实商品名称、普通商品编号；例如“11号套装”若是商品名称，不因数字被机械拦截；只有上下文明确它实际指向直播购物入口时，才按链接内容处理。对不涉及链接入口的优惠、真实价格、购买条件或行动信息，仍依现有促单、动态交易、事实核验和广告规则判断。本规则不扩大或豁免那些边界。

跨字幕及跨窗口判断：在现有一次语义分析中，结合已读取的相关上下文识别分散在不同字幕、远隔窗口的问答和指代，不把每个窗口孤立判断。只要完整语义单元中的问题、回答或指引实际关联商品链接或直播购物入口，完整单元整体排除；不得只去掉回答而留下失去语境的问题，也不得删除、截断或改写局部内容以抢救其他部分。不增加读取轮次、阶段、Agent 或工具门槛。

## 最终切片独立理解原则

**A 内容准入和最终终检必须站在第一次观看的陌生切片观众视角。**观众能用的上下文只有最终成片实际保留的字幕、语音，以及成片中实际存在且足以识别所指商品的画面。不得把完整直播 SRT 中被剪掉的直播前文、实时链接编号、内部称呼或直播现场信息当作观众已知。

B 商品识别可以读取完整原始 SRT 和必要前后文，供 AI 识别主播讲的是哪件商品、代词指向及商品关系。B 得出的商品身份不自动证明 A 已通过：商品编号不能单独作为身份；最终成片观众若仍不清楚编号/代词指什么，该语义单元不准入。依赖解释信息时，只有解释真实保留在该最终切片中才可通过。实际画面只有在该画面真实存在且能让陌生观众识别对应商品时才可作为依据，不得凭原始素材推定。

### 固定回归案例：#905–906

当前最终切片语境没有解释“11号套装”身份时：

- #905「行，打底灰色怎么配？」与 #906「打底灰色可以配11号套装的黑色。」作为一个完整语义单元整体排除。
- 不得只保留问句，不得把 #906 猜成“黑色外套”，不得补写商品名称或改写主播原话。
- 只有当最终成片自身保留了足以识别该套装的字幕/语音解释，或实际清晰画面足以识别它，才按最终成片重新判定；此时可保留完整搭配关系，不能借用被剪掉的直播上下文。

链接编号和商品身份分开判断，但 A 准入优先：实际用于指引链接/购物入口的编号或问答整体排除，即使 B 已确认其中商品身份、或观众能理解其商品信息也不放行。相反，“11号套装”等普通商品名称不是链接编号；在最终切片可理解且其他准入条件满足时，完整搭配建议可作为消费者信息准入。搭配商品属于搭配辅助时仍按 B 归属，不因 A 准入而自动变成独立讲解商品。

## 原话与语义单元完整性

准入判断不得改写主播原话、替换商品身份、移动事实、改变原始序号或原始时长。问答、指代、条件、搭配关系或必要解释构成一个完整语义单元时，按完整单元判断；不得拆开后留下无法理解或改变原意的片段。上下文只帮助判断，不扩大删句范围。

## 与既有流程的衔接

内容准入与商品归属分别判断：A 内容准入判断内容是否对观众可理解且有价值；B 商品归属判断原话中的商品身份与归属。把 A 用在现有信息池/候选筛选中，并把最终切片独立理解检查接入现有最终终检；不新增独立运行阶段或额外交互。商品归属明确也不改变运营内容排除结论；有价值但 B 归属待定的内容不得强行并入目标商品；商品身份虽已由 B 识别而最终观众无法理解编号/指代时仍不准入；观众能够理解的多商品搭配关系允许保留完整语义单元。

## Runtime source 4: `references/clip-selection-policy.md`

# C2 Universal｜方案数量与时长唯一规则

本文件是**时长处理、单条/多方案数量、方案独立性及逐条覆盖**的唯一规则来源。执行契约、编辑策略、选点规则、终检、QA 和运行摘要只引用本文件，不另行定义、放宽或改写这些规则。商品事实、原话、来源序号和合规仍服从其各自权威规则；促单判断、筛选与结尾编排唯一见 `references/promotion-policy.md`。

## 全量信息池与首稿前容量优化

先建立完整信息池：完整读取目标商品的全部有效窗口并识别有效购买信息与必要证据、条件；再为本次输出的每个方案分别规划。**写出正文前完成首次容量规划**：先保证本条完整覆盖所有有效卖点，即覆盖信息池中的所有独立有效卖点及其必要证据、条件、限制和衔接；再让大致重复表达先竞争，保留最适合本条的完整原话，并估算本条预计时长。**首稿必须以已完成容量优化的选段为基础**，不得先交付未优化长稿，也不得等待用户指出过长后才开始压缩。不得先看时长、主题或局部强卖点而缩小信息池、漏掉独立信息或锁定唯一主线。

有效信息是否进入信息池，依据它是否提供独立商品事实、顾客结果、适配/选择帮助、必要条件、购买顾虑回应或其他真实购买决策价值。价值等级随商品、受众、具体方案和素材动态判断；**不得固定某些卖点永远低价值**。低价值但有效信息不等于弱增量，也不得标成重复。

完整购买理由须让顾客理解具体结果、用途或待解决问题，并有真实原话作为依据，保留成立所需的证据、适配条件和限制。孤立属性、宽泛适配词、泛泛夸赞或行动口号不单独构成购买理由；原话促单也不能替代理由所需的依据和条件。

## 90 秒目标与逐条容量复核

- **全片统一按 1.5 倍速估算。预计成片时长 = 原始选段累计时长 ÷ 1.5。折算后 90 秒是有效信息密度目标；100 秒可作为可接受参考，不是硬上限。**SRT 累加连续选段组的时间跨度；逐条时长文本按入选条目时长逐条相加。先累计再折算，按未取整的折算时长判断是否超过 90 秒或 100 秒。开头前 2 秒和前 5 秒的吸引力参考沿用同一倍速，具体见 editorial-policy.md。模式一的每个用户所选开头单独估算并优化；模式二只核算含指定开头的整条成片时长，不改动锁定开头。折算示例：原始累计时长 135 秒对应最终 90 秒；150 秒对应最终 100 秒。
- 首次容量规划优先合并重复表达的选择，保留最能表达本条信息且上下文完整的一条原话；大致重复/强调表达先竞争，递进信息、独立理由、必要证据及条件分别保留。不得为了接近 90 秒删去其他独立有效信息，也不得为凑足时长加入重复话术。
- 首稿直接采用容量规划后的选段。优先通过压缩无新增价值的重复表达控制时长；只有在仍需优化时，才检查可整块省略的低贡献补充板块。任何取舍均不得省略唯一承载某个有效卖点或成立所必需的理由、证据、条件、上下文、顾虑回应、限制和衔接。
- 超过 90 秒时，针对当前成片和购买核心动态比较各内容板块的增量价值，优先压缩无新增价值的重复表达。确有必要时，仅可整块省略没有尚未覆盖的独立有效卖点、也不承担必要理由、证据、条件、顾虑回应、事实边界或衔接作用的低贡献完整板块。不得预定低价值类别，不得按卖点名称或主题机械取舍；不确定时保留。
- **超过 100 秒须逐条复核，不得自动截断。**先检查购买决策是否完整、估时依据是否一致、是否存在可移至更合适位置的内容板块，再判断是否能移除低价值完整板块。复核后若删减会损害必要信息，就保留完整内容并接受更长时长；100 秒只作参考，不形成容量上限。
- 若省略补充信息，须在既定五部分交付中的终检/说明部分逐项注明省略的完整板块、所含信息和针对该条购买核心的理由。每条方案独立核对，不以另一条成片或方案并集补足。重复、弱增量、无关商品和正式禁用内容依各自原规则处理，不冒充容量取舍。

## 开放式内容板块动态编排

- 完整信息池建立后，按当前商品与顾客决策需要动态划分内容板块，分类开放，不设固定板块清单或必填模板。
- 每条成片以整条视频连贯性优先，整块动态排列板块之间的顺序，保持观看动力与购买价值递进。根据开头、前后相邻板块的承接、因果、体验、证据、适配条件和顾虑回应等真实关系安排顺序；不按板块价值高低机械排序，不套固定先后。可调整板块内的原话顺序，并整块动态排列板块之间的顺序；板块不得交叉穿插或拆散混编，每条成片独立确定顺序并分别终检。
- 促单候选全量识别、语义单元、重复竞争、独立价值、最小完整组合、结尾编排及促单专项终检唯一遵循 `references/promotion-policy.md`；识别为候选不等于全部入片。每条成片仍先独立覆盖全部有效主体卖点，促单不得抵扣卖点覆盖。

## 开头审核、用户选择与独立成片

- 先按 `references/runtime-contract.md` 完成商品识别和必要的目标商品选择；存在多个独立讲解商品且用户未指定目标时，继续使用原商品选择关口。不得因开头模式跳过或扩大商品识别规则。
- **模式一（用户未指定开头）**完整沿用既有流程：目标商品信息池完成后全量识别潜在钩子；按 `references/editorial-policy.md` 对实际候选执行唯一三问、竞争、推荐和候选展示；只展示仍具备实际选择价值的候选；仍有独立选择价值的候选可以展示，只推荐一个。AI 展示候选和推荐后必须停止并等待用户明确选择 1–3 个开头；推荐不等于选择，不得自动选中推荐项，不得预选、代选、补选，用户选择前不得进入正式成片。用户自主选择是未指定开头模式的交互关口。每条从对应开头的完整连续语义单元开始。用户实际选择几个开头，分别生成几条独立完整成片。默认两条视频是产出目标，不凑数，也不是必须找到或选择两个合格开头的配额；用户选择数决定成片数，候选不足两个、没有 3/3 候选或用户只选一个/三个时，不得凑数或自动调整用户选择数量。
- **模式二（用户指定开头）**依据用户明确意图定位并锁定原始字幕，跳过候选搜索、筛选、三问、质量评价、竞争、推荐、候选展示及二次选择。定位成功后不再等待确认，直接编排成片；定位不可靠时说明原因并停止，不回退模式一或自行选开头。指定字幕完整位于成片最前面，保留字幕及用户指定顺序。
- 模式二下，一个指定开头默认生成一条独立成片，除非用户明确指定其他数量；多个彼此独立的指定开头按现有开头与成片对应关系分别编排。用户要求同一指定开头生成多条视频时，每条保持该开头完全一致，后续差异化只使用当前已生效的相关机制；本条不新建视频裂变机制。
- **两种模式共用同一套成片编排和验收规则。**主体素材可以合理复用，但每条成片独立覆盖全部有效卖点，不能用其他成片补足。每条成片先完整覆盖信息池内全部有效卖点及必要证据、条件和限制，每条成片独立划分和编排内容板块，再规划容量、主体、促单和动态顺序；主体自然承接开头已建立的兴趣，但不为修复或优化开头而改变指定字幕。整条连贯性优先，保持观看动力和购买价值递进，不按板块价值高低机械排序；板块完整成组，禁止跨板块穿插，促单置于最后独立板块。每条成片均接受现有一次终检，并按固定五部分交付。
- 两种模式均保留原话、序号、商品归属、合规、时长及其他硬边界；模式二只跳过开头质量筛选与选择，不豁免全片约束。模式一候选识别与用户选择仍在同一 AI 的一次语义分析中；两种模式不增加 Agent、额外语义分析轮次或工具依赖。

## 逐条验收

每条输出方案均须单独核对真实来源原话、商品归属、每项纳入信息及必要支持、促单专项终检要求、正式禁词范围、风险提示边界、板块边界、动态顺序与衔接。必须先完整覆盖信息池的有效卖点；只有逐条容量复核确认适当时才可省略低价值完整板块，并按本文件记录理由。方案之间不互相补足。

## Runtime source 5: `references/global-rules.md`

# 全局禁用规则｜所有商品唯一执行入口

本文件是全商品通用的用户剪辑禁用库，也是**唯一正式违禁词库**，女装、鞋、围巾、童装及其他商品统一执行。总决策编辑是词库管理负责人；不得豁免已确认规则，也不得自行增词、扩展别名或扩大语境。正式词库仅按用户明确确认的表达维护。

未在本表明确登记的词条、等价表达和例外均未获授权；不得扩大到未授权的近似表达或材质类别。

正式违禁词拦截、上下文审核和未入库风险提示分开处理。日常任务离线执行，不自动联网扩词。价格、库存、功效等另按现有平台合规边界和素材时效规则判断，本词库不覆盖这些规则。成片估时及超时复核按 references/clip-selection-policy.md 执行。

## 材质专项审核开关

唯一状态：`MATERIAL_COMPLIANCE_GATE = OFF`，默认 OFF。每个任务在首次原始字幕扫描前确定本任务状态，优先级为：当前任务明确指令 > 用户此前明确设定的长期状态 > 默认 OFF。字幕出现材质词本身不是授权，不能自动启动。

- “开启材质专项合规拦截”设置长期 ON，持续到用户明确关闭；“关闭材质专项合规拦截”设置长期 OFF，持续到用户重新开启。
- “本次开启材质专项合规拦截”只对当前任务 ON，任务结束后恢复此前长期状态；“本次关闭材质专项合规拦截”只对当前任务 OFF，任务结束后恢复此前长期状态。一次性指令不得改写长期状态。
- 用户明确要求检查材质是否违规、核验材质宣称、按材质证明要求审核或启动材质专项审核，视为当前任务 ON；不得仅因 SRT 出现材质词而启动。
- OFF 时，类别含“材质”的正式直接词条（仅限本表原有羊毛、兔毛、貂、羊皮、皮草、羊绒、特殊动物绒七项）和下方已登记动物皮毛无证明专项均暂停自动拦截。不得因此删除、改写、替换或截断原话；这些内容仍可参与商品识别、开头判断、信息池、板块编排、促单筛选和最终复扫。
- OFF 不表示平台撤销材质证明要求，不表示原始宣称真实性已核验，也不代表平台审核通过。仍须照常执行绝对化宣传、质量承诺、链接/购物入口、价格优惠库存促单等其他独立规则。
- ON 时完整恢复现行材质直接词条的标准化、字面匹配、组合/比例/混纺写法及原有完整字幕句拦截范围，并恢复下方动物皮毛专项。原词库、词条范围与条件不变，不新增其他材质类别。
- 已知边界保持不变：正式直接词条“貂”按字面命中，包含“仿貂”；ON 时不因仿制/合成语境豁免。此边界若要改变，须另行授权。
- “羽绒”“鹅绒服”“翡翠”的标题/话题字段限制独立永久执行，不受本开关影响；它们在正文的既有允许范围也不变。

## 正式禁用词库

下表是唯一权威词库，也是扫描脚本读取的来源。每一行记录词条及分类、入库来源、触发条件、允许表达与例外、已确认等价表达、拦截范围、测试案例和版本变更。未列入“已确认等价表达”的说法不是词条别名。

| 词条 | 匹配分类 | 类别 | 入库来源 | 触发条件 | 允许表达及例外 | 已确认等价表达 | 拦截范围 | 测试案例 | 本版状态 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `羊毛` | direct | 材质词 | 用户明确指定 | 字面词匹配，包含组合、比例及混纺写法 | — | — | 完整字幕句；标题、话题、最终成片复扫 | wool-direct、wool-spacing、dictionary-boundary | 规则保留；ON 执行，默认 OFF |
| `兔毛` | direct | 材质词 | 用户明确指定 | 标准化后按字面子串匹配，不扩展近义词 | — | — | 完整字幕句；标题、话题、最终成片复扫 | rabbit-hair-literal | 规则保留；ON 执行，默认 OFF |
| `貂` | direct | 材质词 | 本轮用户明确指定 | 标准化后按字面子串匹配，包含组合和混纺写法；不得按语境豁免 | — | — | 完整字幕句；标题、话题、最终成片复扫 | mink-literal、faux-mink-literal | 规则保留；ON 执行，默认 OFF |
| `羊皮` | direct | 材质词 | 用户明确指定 | 标准化后按字面子串匹配，不扩展近义词 | — | — | 完整字幕句；标题、话题、最终成片复扫 | sheepskin-literal | 规则保留；ON 执行，默认 OFF |
| `皮草` | direct | 商品/材质词 | 用户明确指定 | 仅字面词匹配 | “皮”“草”“皮裤”“皮裙”“毛绒”均不因此命中 | — | 完整字幕句；标题、话题、最终成片复扫 | fur-literal、fur-nearby-allow | 规则保留；ON 执行，默认 OFF |
| `羊绒` | direct | 材质词 | 用户提供的审核截图 | 字面词匹配，包括组合和比例表达；不因否定、引用或证明豁免 | — | — | 完整字幕句；标题、话题、最终成片复扫 | cashmere-direct、cashmere-compound、dictionary-boundary | 规则保留；ON 执行，默认 OFF |
| `特殊动物绒` | direct | 材质词 | 用户提供的审核截图 | 字面词匹配 | — | — | 完整字幕句；标题、话题、最终成片复扫 | animal-down-direct、dictionary-boundary | 规则保留；ON 执行，默认 OFF |
| `全金纺半高领` | direct | 固定表达 | 用户提供的审核截图 | 完整表达匹配 | — | — | 完整字幕句；标题、话题、最终成片复扫 | fixed-phrase-direct、dictionary-boundary | 本版复核沿用 |
| `不起球` | direct | 商品性能宣传 | 本轮用户明确确认 | 商品性能表达按字面命中；空格、标点和全半角变化仍命中 | `不易起球` | — | 命中的完整字幕句；标题、话题、最终成片复扫 | pilling-direct、pilling-allow-protection | 本版复核沿用 |
| `国家级` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图 | 宣传商品品质、质量、面料、工艺、设计、品牌、产品或商品的国家级等级时拦截；无商品主张且无法判断时只提示 | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 国家级品质、context-boundary | 本版复核沿用 |
| `最高级` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图 | 宣传商品品质、质量、面料、工艺、设计、品牌、产品或商品为最高级时拦截；无法判断时只提示 | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 最高级面料、context-boundary | 本版复核沿用 |
| `顶级` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图 | 修饰商品品质、面料、工艺、设计、品牌、产品或材质时拦截；如“顶级面料”“顶级工艺” | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 顶级工艺、top-fabric-block | 本版复核沿用 |
| `首选` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图及用户专项确认 | 在商品广告、商品推荐、搭配推荐、种草及购买建议中一律拦截；个人意见、个人推荐、搭配建议或缺少购买指令均不构成例外；不含客观事实证明豁免；无商品语境或主张不明时只提示 | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 我的首选、首选搭配、无购买指令 | 本版复核沿用 |
| `绝无仅有` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图 | 宣称商品设计、品质、质量、面料、工艺、款式、产品或商品独一无二时拦截；无法判断时只提示 | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 绝无仅有的设计、context-boundary | 本版复核沿用 |
| `史无前例` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图 | 宣称商品设计、品质、质量、面料、工艺、款式、产品或商品表现前所未有时拦截；无法判断时只提示 | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 史无前例的品质、context-boundary | 本版复核沿用 |
| `第一` | contextual | 绝对化宣传 | 本轮用户提供的抖音广告审核截图 | 商品排名、销量、行业领先、品牌排名、同类排名或商品质量宣传为第一时拦截；无法判断时只提示 | “第一件拿出来”“第一步先看版型”“第一条裤子是黑色的”等明确序数/操作顺序放行 | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 销量第一、全网第一、行业第一、序数边界 | 本版复核沿用 |
| `最好` | contextual | 绝对化宣传 | 本轮用户明确确认及专项确认 | 商品品质、效果、排名及推荐表达为最好时拦截；“全网没有比这件更好的”等同句内明确表达也拦截；明确时间安排和操作指引放行 | “最好明天发货”“最好先看一下尺码”“你最好先试穿”等普通语言放行 | `全网没有比这件更好的` | 仅命中的完整字幕句；标题、话题、最终成片复扫 | 全网最好、最好的面料、最好明天发货 | 本版复核沿用 |
| `全网最好` | contextual | 绝对化宣传 | 本轮用户明确确认 | 作为商品品质、效果、排名或推荐宣传时拦截；包含商品语境的完整表达必拦 | — | — | 仅命中的完整字幕句；标题、话题、最终成片复扫 | full-net-best-block、cta-absolute-block | 本版复核沿用 |

材质专项仅在 MATERIAL_COMPLIANCE_GATE=ON 时执行：“羊毛”“羊绒”等材质直接词条按 NFKC、空格和标点标准化后做精确字面子串匹配；OFF 时跳过全部七项材质直接词条，ON 时只按表中正式词条及明确登记的等价表达执行机械硬拦截。`contextual` 词条先作为候选，再按完整句子、商品归属和宣传主张分类：已确认的商品绝对化宣传命中后排除该完整字幕句；明确的普通序数、操作顺序或时间安排放行；无法确定的表达仅提示复核、不自动拦截。首选不得以个人意见、搭配建议或缺少购买指令为由放行，也不得设“我的首选”“首选搭配”等商品宣传白名单。不得增加客观事实证明、提交材料或凭证明解除拦截的例外。扫描器和运行规则必须分别呈现明确命中、已确认等价表达、疑似风险/疑似 ASR、无法确定表达；ASR 疑似转写、谐音和简称不自动认定为正式命中。

## 命中、保护与扫描顺序

- 本轮完整执行顺序：先按本文件的优先级确定 MATERIAL_COMPLIANCE_GATE 状态，再执行 **原始 SRT 扫描 → 违禁句过滤 → 卖点信息池建立 → 板块编排 → 最终成片复扫 → 序号核验**。OFF 时材质专项不产生过滤项，原话照常进入后续判断；ON 时恢复材质规则。原始扫描和语境判断完成后先过滤其他规则命中字幕，再建立卖点信息池。最终复扫覆盖字幕、标题、话题和正文；命中过滤的原始序号不得在后续编排或复修中重新进入成片。
- 促单语境不构成豁免。促单句内出现正式直接词条，或语境审核确认属于商品绝对化宣传时，仍须处理命中的完整字幕句。
- “不易起球”是本轮明确允许表达，必须先做完整表达判断，不能因它与“不起球”存在部分字面相似就误拦截。未确认的相似说法不自动加入白名单。
- 防静电不是正式禁词；商品事实或语境不清时仅标待核，不因它靠近正式词条而拦截。
- 只按单条字幕句判断并排除完整命中的字幕句，准确保留原始序号；不得把相邻字幕拼成一个命中，也不得扩展到前后字幕、整段内容或其他商品窗口。上下文只供语义和归属判断，不扩大拦截范围。命中句不得删字、改写或以改写句重新加入。
- 多商品字幕逐句核对商品归属。某条混合提及多个商品的字幕本身命中时整条排除；其他商品的相邻字幕保留，不因这条命中连带删除。
- ASR 疑似转写、谐音、简称和错字不自动算正式命中，也不自动成为词库别名。分别记录为：**明确命中**、**已确认等价表达**、**疑似风险/疑似 ASR**、**无法确定**。疑似风险和无法确定只提示或待回听，不自动拦截；无法确定不进入成片前须按具体任务标待核。
- 未入库的语义相似表达、材质类别或上下文只可作风险提示；语义等价仅限词库登记的正式表达和表中明确列出的已确认等价改写，不得扩展到整个词语类别、材质类别或上下文。
- 标题、话题和最终成片同样执行正式词库复扫；标题与话题按对应字段规则处理，正文不因仅有字段禁用词而删除字幕。
- 价格本身不是本词库的违禁词命中。来源可核验且对应当前商品/SKU 的真实标价可在主体正文保留；结尾促单价格继续按 `references/editorial-policy.md` 的动态交易信息规则处理，禁词模块不得覆盖或放宽该规则。

## 字段特例

- **标题与话题禁用“羽绒”**：标准化后按字面包含匹配，不扩展近义词；正文原话及商品识别不因此删除。
- **“鹅绒服”**：所有商品的生成标题与话题禁用；正文（包括原话字幕及成片正文）和商品识别可正常使用，不因该词排除字幕。仅按完整词组“鹅绒服”执行，不扩展到“鹅绒”或其他近似表达；不纳入直接字幕匹配词表。
- **“翡翠”仅在生成标题和话题中禁用**：正文字幕、商品说明和商品识别可正常保留，正文出现不触发字幕过滤；不扩展到近义词或其他宝石名称。
- 其他新增禁用词句，除用户明确限定字段外，默认对入选字幕原话、生成标题、话题统一生效。
- 每版仍输出一个标题和五个相关话题；具体话题由总决策编辑根据当前商品和成片真实主线动态生成，商品知识包不设固定话题。

## 动物皮毛特殊材质宣称

- 本专项仅在 MATERIAL_COMPLIANCE_GATE=ON 时执行；ON 时默认按无鉴定证书或质检报告处理，不询问用户是否有证明。明确宣称具体动物皮毛特殊材质（如现有已登记的兔皮、貂皮、紫貂、米黄貂等）时，相关宣称按原规则拦截，并移除命中宣称所在的完整字幕句。OFF 时不因本专项或缺少证明排除字幕。
- “天然纹理”“天然原色”“长毛”“整皮”“皮料”等描述不单独拦截；须结合当前商品归属和完整原句上下文，明确指向动物皮毛材质来源或组成后，才按上项拦截。普通服装或其他非动物面料的相似描述正常保留。
- 明确标注“仿貂/合成材质”时，仍按非动物材质识别，不将其误认成真实动物皮毛宣称；但“貂”已是正式直接词条，原句含“貂”时仍按词库字面命中，不作语境豁免。不得仅凭颜色或纹理反推真貂皮，也不得把真实材质擅自改写为仿制或合成材质。
- 本专项按语义判断执行，不将上述材质提示词加入直接匹配词表；仍只处理宣称所在的完整字幕句，不连带删除相邻字幕或其他商品内容。

## 上下文风险提示与维护边界

- 每次处理先检查本文件正式词库。直接词条按标准化字面匹配；语境词条逐句判断商品归属和主张；日常执行不调用脚本或外部工具，开发脚本只验证机械边界。
- 未入正式词库但有风险的表达，仅结合当前商品、具体主张、原话和可用依据提示待核；不自动加入词库、不直接删除整段或相邻字幕。风险提示既不是违规认定，也不是合规结论。
- 商品工艺描述按具体事实判断；不能因相近关键词或肯定语气扩展词库。事实不足时提示核实，不升级为正式禁词。
- 用户明确新增词条时，严格按其给出的表达、语境和例外记录来源、测试案例及版本变更；不得自行补入近义词、ASR 变体或白名单。用户没有确认的变体仅作风险提示。
- 全局禁令是用户内部剪辑选择标准，不替代平台当次审核判断；不提供规避审核的改写。

## Runtime source 6: `references/editorial-policy.md`

# Universal Core｜动态购买决策结构

本文件规定跨类目购买决策的共通边界。购买决策路径与开头由目标顾客心理、真实原话、商品事实和决策关系共同决定，并按当前商品与素材动态构建。购买决策架构师根据本商品、目标顾客、实际证据、顾虑与独立理由动态构建路径；事实与边界官负责来源和限制；总决策编辑在硬规则内裁决。商品知识包只提供事实提醒，不规定内容结构。

开头、主体和所有候选表达都受 `references/content-admission-policy.md` 的 A 全局准入约束；按实际语用功能判断消费者价值，不用“直播间”“姐妹”“链接”等关键词单独过滤。陌生观众能否理解以最终切片实际保留的字幕、语音和足以识别商品的真实画面为准。该准入边界不改变本文件冻结的观看动力和动态编排规则。

**不存在所有商品通用的段落成交模板、购买理由顺序、成交次数或卖点成交位置。**促单须按 `references/promotion-policy.md` 的语境功能规则识别；筛选后的促单作为独立板块置于最后，其他购买理由依当前素材动态组织。以下购买决策关系用于判断理由是否成立，可按依赖关系重排，也可在素材不支持时省略某一环节。

## 陌生观众视角的动态顾客心理驱动钩子机制：开头吸引力与连续观看动力

### 双模式入口与适用边界

在既有执行入口内，根据用户明示意图和输入结构自动确定模式；不展示模式菜单，也不要求用户确认模式。明确说“用这段话作为开头”“固定这段字幕”“指定第 35—38 条为开头”等意思时进入模式二。用户在后续消息说“按我发的开头”“用前面那段开头”等指回此前文案时，回溯并锁定对话中唯一对应的用户口播；无法唯一定位时，只询问必要指代信息并暂停，不转入模式一。C2 成片任务中，用户明确目标商品后，紧接商品名单独提供一段完整商品口播，未标注为参考、核对、改写或正文内容，也未要求另外筛选开头，并且文案能可靠匹配到该商品窗口中的唯一连续字幕段时，视为已指定开头，即使没有写“作为开头”。只有商品名和 SRT、没有单独提供口播文案，或用户明确要求 AI 选择开头时，仍进入模式一。用户明确要求仅核对、改写或将文案用于主体时，按该用途处理，不据此锁定开头。符合默认指定条件但有多个匹配来源或起止边界无法可靠判断时，只询问解决定位歧义所需的信息并暂停成片；不得转入模式一展示候选。

**模式一：用户未指定开头。**本节后续关于候选搜索、开头价值判断、最小充分钩子、前 2 秒与前 5 秒判断、三问、竞争、AI 推荐、候选展示及等待用户选择的规则，仅适用于模式一，且完整沿用既有规则。AI 只筛选、审核、比较和推荐；最终由用户选择。

**模式二：用户已指定开头。**识别意图后，在原始字幕中定位并锁定指定内容；正常情况下不搜索其他开头、不筛选或比较候选、不运行三问或其他开头质量评价、不展示候选、不推荐，也不等待二次选择。不得因连接词、上下文依赖、重复、铺垫长度、钩子强弱、情绪强弱或表达效率而拒绝、替换、删减、补写或重排指定开头。用户的指定本身就是开头选择决定。

**连续性风险例外：**锁定前按指定播放顺序核对来源序号。单纯非连续编号本身不触发；若开头需要多处大跨度或逆序跳转，尤其先回退、再大跨度前跳，或跨越已知商品/场景边界，应提示可能出现的画面或语境跳脱，并给出候选和明确建议。单纯字幕拆行、少量漏号或单次小间隔不触发；有视频时核对真实画面衔接，仅有文本时说明这是根据来源段落推断的风险，不能断言画面已经跳脱。候选至少包含原指定顺序（原指定版本也保留为候选），以及一种能减少跳段的可执行方案；可行时再提供以最连贯原片段作开头、其余指定句放回正文的方案。所有候选必须来自用户指定的内容及其原字幕中必要、相邻的语义承接，不得用无关的连续片段替代或补写，也不得将独立的连续字幕对照当成候选。每项列出真实序号、原话、保留/调整位置和剩余风险；推荐一个并说明理由。不得虚构邻接字幕，不得把开头质量三问或一般候选筛选带入该例外。呈现候选与建议后暂停，等用户选定；不得静默替换或直接按推荐项成片。用户选定后锁定所选版本，再进入共用成片编排。若材料不足以做出多个可验证版本，如实指出缺少的字幕/视频并只给有依据的选项。

定位支持原始序号、连续序号区间、多个明确序号及用户提供的字幕原话。按原始映射可靠匹配；原话中的标点、空格或不影响定位的合理转写差异不构成机械拒绝。定位成功后使用来源字幕及真实原始序号，不以用户输入文字代替来源。多个匹配无法区分或无法定位时，说明具体原因并只请求解决定位所需的信息；不得虚构序号、不得转入模式一或自行挑选替代项。未解决前不生成成片。

指定内容一经锁定，必须位于最终成片最前面，完整保留用户最终选定的字幕及其顺序；未触发连续性风险例外时，该顺序就是用户给出的内部顺序。未经用户选择，不得删减、增补前置字幕、调整开头内部结构或替换。开头建立的兴趣只用于决定后续内容如何自然承接，不形成对开头本身的评分或准入门槛。后续内容仍按本文件和 `references/clip-selection-policy.md` 的共用成片编排规则执行，已锁定开头不在主体或促单中无必要地重复。

模式二仍受现有原始字幕真实性、商品识别与归属、全片合规及必要事实边界约束。指定字幕明确违反现有禁用规则时，指出字幕与依据，不输出包含该开头的成片，也不替换开头；指定开头与目标商品存在明确归属冲突时，按现有商品识别规则处理并说明冲突。以上是已有基础约束，不是开头质量审核，也不得据此扩大禁用范围。

默认模式一的对象是第一次刷到视频、不了解主播和直播背景的陌生潜在消费者。该模式必须先完整读取目标商品全部有效讲解窗口并建立完整有效购买信息池，再全量识别潜在钩子。开头的核心使命是尽快建立真实观看兴趣，并让兴趣自然指向目标商品、其使用结果或相关消费需求；整条内容继续服务于“情绪驱动 + 持续观看动力 + 购买价值递进”。

### 全量识别与精准判断开头价值

从目标商品的真实原话中识别所有可能产生观看兴趣的表达，包括真实情绪与体验、需求与痛点、审美种草、身材效果、认知变化、反差惊喜、具体收益、场景代入、共鸣、好奇、视觉或动作展示、真实喜爱与推荐，以及素材中其他真实观看价值。还要主动留意素材具体提供的入口：故事回望、未来回忆或遗憾，节日/约会/通勤等生活场景，身份认同、关系互动或他人反应，上身/使用效果、动作变化与感官体验，适配难题或决策阻力，省时省力与便利，反差、意外或认知重构，真实好奇，以及具体商品特点本身。它们只是开放观察角度，不是固定类别、候选配额、必填条件、评分维度或优先级，也不构成封闭分类；角度可重叠、可自拟，出现新的观看动机时按素材自然命名。不强制悬念、反常识、提问或信息缺口。平静、直接、具体且能迅速交付价值的表达同样可竞争。

潜在钩子识别不等于开头资格。逐一判断原话是否真正值得作为陌生观众第一次接触本视频的内容。具有购买价值不自动具有开头价值：普通材质、规格、工艺、选码、搭配说明、顾虑回应或常规介绍，若只提供信息而没有真实观看理由，不包装成钩子；主播情绪强烈但不能转化为消费者兴趣，也不自动入选。反过来，这些内容类别不构成禁区：颜色、搭配、材质、外观、规格或其他任何内容类别都不按关键词一律禁用或排除；具体原话若确实唤起需求、审美、体验、认知或其他真实观看动力，仍参加竞争。未成为开头的有效购买信息继续进入主体或促单信息池，不得因此删除。

### 核心钩子、必要语义与后续承接

区分核心钩子与后续承接。核心钩子尽快建立兴趣；承接负责延续、解释、兑现或增强兴趣并提供新的观看理由。不得把后续大段卖点讲解、证据、工艺说明或故事铺垫全部塞入核心钩子。一句完整原话已经建立真实观看兴趣时，可以单句成立；两句已形成完整钩子时不强加第三句；若完整观点、反差、问题、体验或必要条件跨越更多紧邻原话，则保留最小充分完整组合。

最小充分不等于最短。没有固定句数、字幕条数、字数、秒数上限，也没有短钩子自动优先。长一些的原话只要能较早建立兴趣、持续带来真实观看动力，且必要语义无法再缩减，仍有竞争资格。一句、两句或更多字幕都应按完整自然语义公平比较；SRT 字幕行不等于自然语句。

核心钩子和作为审核依据的实际计划承接必须来自完整真实原话，保留字幕原句及必要来源、反馈来源、事实条件和限制。不得删句内词语、截句造钩子、改写、补写商品名、拼造观点、伪造连续话术或删除决定适用性的条件。可按既有原话真实性规则使用非连续素材作后续承接，但须标明独立选段和序号，不得称为原始连续话术。决定性来源、条件、限制或必要语义属于不可拆分的完整开头单元，不能当作可省略承接。模式一中用户选择开头后，成片主体必须自然兑现开头兴趣；审核阶段只核最小必要承接，不提前编排完整成片。

### 陌生观众上下文与画面依赖

只使用最终视频实际保留的字幕、语音及足以识别商品的真实画面判断。不能把被剪掉的直播前文当作观众已知信息。检查因果、递进、对比、代词、无对象问答、内部称呼、无来源评价、商品比较及其他上下文依赖。若最小必要上下文无法用真实原话或实际可用画面自然补足，排除该开头；若补足后只剩大量铺垫、已没有实际开头选择价值，也排除或转回主体。

“而且”“所以”“因为”“然后”“也是”“还有”“但是”等连接词只用于发现可能的语境依赖，不设连接词禁词库，也不因单独出现而淘汰。判断句子是否必须依赖被剪掉的前文，而不是关键词是否出现。例如，“因为面料呢，它比较厚实”若缺少必要前因且没有独立观看兴趣，不适合作开头；“就你不要说哎呀／因为我个子小／我就要穿短款／不是的”观点可以独立理解，仍判断真实吸引力和目标商品指向；“它看似简单／实则百搭／而且有设计感”中的“而且”可正常递进，不机械排除。

真实画面可以承担商品识别、动作展示、颜色审美和试穿效果；不要求原话必须说出目标商品名称，也不因提到搭配商品而自动淘汰。只有实际画面已经确认提供相应信息时，才视为条件成立。仅有 SRT 时可以判断字幕吸引潜力、识别画面支撑潜力，但决定性音画条件标为待核；待核不是通过，也不是自动淘汰，仍具独立选择价值的候选可如实展示。全局内容准入和商品归属硬边界不因画面待核而放宽。

### 前 2 秒、前 5 秒与实际计划顺序

第一问依据实际准备播放的开头前段原话判断。全片统一 1.5 倍速：最终播放前 1 秒约对应原始累计 1.5 秒，前 2 秒约对应原始累计 3 秒，前 5 秒约对应原始累计 7.5 秒。按所选字幕、顺序及原始时长估算；这些是观看动力参照，不是机械剪辑点、准入秒数或最长时长。仅有字幕级时长时，不得声称精确核验某时点播放到了哪个字。

前 2 秒和第一、第二句话的吸引力及其连续关系是停留判断的核心。兴趣必须从实际计划播放的前段内容本身成立；不得用第 3 秒、第 5 秒或更晚的精彩内容倒推前 2 秒已有足够吸引力。不要求第一句话完成全部钩子任务、不要求前 2 秒交付完整卖点或答案，也不要求每句话单独成钩子。

前 5 秒及完整开头单元用于判断连续观看动力。结合核心钩子和真实计划承接，判断后续是否延续、增强、解释或兑现已建立的兴趣，是否带来新的情绪、信息、体验、审美、证据、展示、购买价值或观看期待，以及是否出现重复、话题切换、拖沓解释或动力中断。不得用未经核实的画面、尚未确定的承接或不存在的后文证明通过。悬念只是可能方法，不是必要条件；直接交付价值也可胜出，只要后续仍提供真实观看理由。

### 唯一三问审核

以下三问是唯一有效的开头质量审核标准，保留原文和顺序。逐问审核实际判断对象，不以购买价值、完整性、商品归属或某一问的优势替代其他问题：

- **凭什么停下来？**依据实际计划播放的前 2 秒、第一和第二句话，判断真实兴趣是否足够早地出现；是否只是普通介绍、泛泛夸赞、无效铺垫，或必须等待明显更晚的内容才有看点。兴趣可以来自情绪、共鸣、审美、需求、体验、反差、具体收益、视觉吸引、认知价值或其他真实观看动力；自我代入只是可能的兴趣来源之一，不是通过条件；不强制一条话或前 2 秒内交付完整卖点。
- **凭什么继续看？**依据计划播放的前 5 秒及完整开头单元，判断核心钩子后的真实承接是否延续、增强、解释或兑现兴趣，是否提供新的有效观看理由，是否出现重复、切题中断或拖沓。具体场景推进、故事回报、情绪/体感变化、视觉/动作证据或实用信息都可以承接兴趣，不要求另起一个钩子或制造悬念。直接交付价值可以通过；不得用未经核实画面、并不存在的后文或未确定承接证明通过。
- **开头能否独立成立，并自然开启整条种草视频？**从陌生观众角度判断完整语义、对象与指代是否成立，是否依赖被剪掉的前文，观看兴趣实际指向目标商品、其使用结果或相关消费需求，是否错误引向其他商品或视频主题，必要来源、条件、限制是否保留，以及真实后文能否自然承接。独立成立是指不依赖被剪掉的前文，不等于第一句话必须点名商品、讲完卖点或完成推销。仅凭 SRT 时只判断文本；决定性音画条件未核验须标待核。

模式一中，每个实际候选逐问记录通过、未通过或待核。继续使用现有状态格式：“三问：3/3通过”“三问：2/3通过”“三问：1/3通过”“三问：0/3通过”或“三问：待核”；未通过或待核时在同一状态行标明问题编号，待核不计入通过数。不得跳题、把待核写成通过或让某一项优势代替其他问。

### 商品归属与目标商品观看兴趣

原始语境中的商品身份归属，与陌生观众从最终开头实际形成的观看兴趣分开判断。AI完整阅读直播上下文知道商品归属，不代表陌生观众能从剪辑后的内容理解。审核第三问时只依据最终保留内容和已核实画面，判断观众听到什么、期待看什么、该兴趣是否关联目标商品，以及后文能否兑现。

目标商品名称不必出现在开头；可由真实画面、穿搭关系、效果或消费需求自然指向目标商品。不得把“出现另一件商品”当作自动排除理由，也不得把无关商品的强钩子混入当前视频。若开头实际上把兴趣引向其他商品、其他主题或产生错误预期，即使该话在原直播中属于目标商品的规格指导，也不因此自动成为目标商品钩子。

例如，目标是裤子时，“大家如果是1米52、1米50、1米53的／你不要单纯带着你的身高来／你可以平常穿什么样类型的鞋子／多把你的鞋子的跟高带上”（#451–454）可在原上下文中承担裤长选购指导，但单独开头主要使陌生观众期待身高与鞋跟内容，不能自动判为裤子优秀钩子；其购买适配价值仍按现有规则进入相应信息池。相反，“我这条裤子你显高显瘦都可以的／但是1米52…／你多多少少可能要踩一下／或者是要穿厚底鞋”（#446–449）先建立裤子兴趣，再说明适配限制；若作为完整单元评估，不得为缩短而删掉必要条件。此例不预设审核结果或推荐结论。

### 动态竞争与最终展示

模式一的潜在钩子全量识别、三问审核、候选竞争和最终展示是不同环节。开头比较只比较完整开头单元，不比较、评分或排名完整成片。先识别目标商品全部潜在钩子，再逐一判断其实际开头价值和三问状态，之后充分竞争。最终只展示仍具备实际选择价值、值得用户考虑的候选；明显弱势、普通介绍、无独立吸引力的解释或无增量重复候选，不交由用户代替 AI 筛选。候选减少不是单独成功指标。

对相近表达比较前 2 秒吸引力、首两句连续关系、前 5 秒动力、目标商品兴趣指向、情绪/共鸣、审美/体验、上下文独立性、自然度、必要语义完整、后文兑现及待核依赖；不设固定公式、权重、评分、数量配额或最低候选数。不同真实观看动机可分别保留，不按主题机械去重。三问状态本身不自动决定展示或淘汰：有独立选择价值的未通过或待核候选可以展示，并如实标记；没有独立选择价值的弱项不能仅因三问未全通过就转嫁给用户。

若有三问 3/3 候选，AI 只从 3/3 中推荐一个最佳开头；其他仍值得选择的候选可展示并如实标注。没有 3/3 时，从仍具备实际选择价值的候选中推荐一个最值得考虑者并说明关键不足，不降低三问标准，也不以完整性掩盖前 2 秒缺陷。若没有真实有效开头，明确说明，不用普通介绍、虚构悬念、改写、跨商品拼接或降低标准凑数。AI只推荐、不代选；用户仍自主选择 1–3 个，候选不足时按实际数量。

展示格式维持简洁列表：方案名称；简短的「入口角度」标签；一行三问状态；仅最佳候选标注“AI推荐”；完整核心钩子原话逐行列出；原始序号；核心钩子按 1.5 倍速估算的时长。入口角度可并列多个或按素材自拟自然语言标签，标签仅帮助看清切入点，不表示权重、打分或优先级；无法可靠概括时不强贴标签。若前 5 秒判断或必要条件需要真实承接，紧接展示完整承接原话与序号，区分核心钩子时长和联合审核时长，并标出不可拆分的必要语义/条件。不得重复展示完整审核清单、淘汰项或复杂评分卡。用户明确要求查看淘汰理由或专项对照时，另行说明。

模式一候选展示后停止并等待用户选择。用户未选择前不得生成完整成片。用户选择几个开头，就生成几条独立完整成片；默认两条只是业务产出目标，不凑数。用户从本轮展示中作出的选择仅记录为本轮选择；除非用户明确提出可沿用的稳定偏好，不得据此推断长期喜好、调整其他入口角度的优先级或缩窄后续全量搜索。

## 持续购买决策关系

架构师结合本商品的真实购买问题，选择有用的内容关系，例如结果与原因、特点与使用价值、顾虑与回应、属性与场景、版型与身材效果、材质与穿着体验、适配条件与选择建议。它们是理解原话的候选关系，不是模板、固定排序或要求全覆盖的模块。

每个入选片段都应承担至少一种可理解的工作：提出新购买理由、证明已有理由、回应顾虑、帮助适配/选择、降低决策阻力，或完成必要承接。没有新增或承接价值的重复夸赞、普通过渡和脱离上下文的行动口号，不因“结构完整”而保留；促单候选的判断与取舍按 `references/promotion-policy.md`。

主题顺序只决定怎么排，不决定理由留不留。整条成片连贯性优先：先以最小充分内容兑现对应开头，再让其他独立理由按相邻板块的真实承接、因果、体验、证据、适配条件和顾虑回应动态进入成片，使观看动力持续并让购买价值自然递进；不按板块价值高低机械排序，不套固定先后。不因主题不同、类别不同或暂时难衔接就删除有效理由。可重排同一目标商品的原话，但须保留对象、条件、因果和原意，不跨商品或款式混编；板块完整成组，不交叉穿插。

## 全片持续观看动力、信息递进与主体末尾价值

本节只扩展现有动态购买决策和板块排序的判断维度。完整信息池建立、用户选择开头后，同一 AI 在每条独立成片的现有编排过程中，兼顾商品购买价值、信息增量与整片连贯性，以及情绪感染、审美种草、视觉或动作期待、反差、需求、共鸣、场景、穿着体验、质感与设计、顾虑回应、上下文承接和素材中其他真实的继续观看理由。以整片连贯性优先动态安排相邻板块，让观看动力持续并让购买价值逐步递进；这些只是开放观察角度，不是固定类别、必填项、评分体系或固定顺序。

判断每个主体板块为何适合当前的位置、如何承接前段兴趣、能否带来新的理由/体验/发现或继续观看动力，以及下一板块如何延续、深化或自然转换兴趣；同时留意无增量堆叠、节奏拖沓或连续平铺直叙。该判断在现有一次语义分析中与购买价值和完整信息覆盖一起完成，不新增运行阶段、推理轮次或工具依赖。

同一动态判断也作用于每个板块内部。AI 在既有筛选与编排中，检查前后原话是否自然连贯、语义单元是否带来真实信息增量、购买理由、证据、体验、发现、情绪、审美或观看兴趣，是否只是重复解释、无效铺陈、过度强调或过程性话术，以及当前组合是否足以完成本板块任务并自然承接前后板块。可按素材形成特点与结果、问题与回应、原因与证据、体验与发现、动作与效果、故事与情绪等关系；这些只是开放式理解角度，不是固定结构、必填项、顺序或分类模板。

不要求每条字幕同时具备情绪价值和购买价值。承担独立有效卖点、必要证据、事实说明、适配条件、限制、顾虑回应或必要承接的原话，即使情绪平淡，也依现有规则保留；不得为了观看动力删掉不可替代的购买信息。

主体信息与情绪递进须由当前素材自然形成。可以在素材支持时组织新的购买理由、特点与实际使用价值、需求与解决办法、上身前后反差、痛点与体验、审美或搭配发现、真实体验、场景延伸、情绪共鸣、自然反转及其他有实际观看价值的关系；不预设情绪曲线或固定卖点顺序。不得强制情绪持续上涨、固定高潮数量/位置、定时钩子、反转、故事或悬念；不得保留无增量的重复夸奖来制造起伏，也不得为观看动力改写、补造或拼接原话、打乱完整语义单元或跨板块穿插。情绪递进可来自新信息、新体验、新发现、新场景或顾虑解决，不等于提高主播情绪强度。

同一购买理由的重复竞争可以比较完整的原话组合或语义单元，不限于逐条字幕。竞争直接并入既有语义筛选和首次容量规划：只有在各组合的购买价值及必要支持等价完整，且未遗漏其他组合独有的商品事实、原因、证据、体验、场景、适配条件、限制、购买帮助或必要承接时，才综合当前板块语境与全片贡献择优。板块内部优先保留能自然完成该板块任务的表达；不因多个片段支持同一结论，就把各自的独立信息、证据或体验判作重复。此判断不采用固定权重、评分公式、字幕数量、字数或时长排序，也不新增候选生成、草稿或语义轮次。

板块内部可以精简没有新增价值的反复解释、同类赞美、已充分表达的同类证据、重复搭配例证、无独立作用的过程性话术和直播现场沟通；这些只是结合语境观察的可能情形，不是固定删除类别。较短组合不必然更优；较长故事、体验、解释、情绪表达或证据若有独立价值仍可保留。完整表达一个购买理由不等于保留主播讲解该理由的全部过程。最小充分表达是以自然、清楚、完整且足够的原话覆盖全部独立有效购买信息及必要支持，不以最少字幕、最短时长或最高信息密度数字为目标。故事、工艺困难、样衣与成品区别、限制或顾虑回应须依完整语境和 `references/global-rules.md` 现有边界判断，不因负面词语或风险提示自动删除；不得包装真实缺陷、删去限制形成无条件承诺或把未核实内容说成已核实。原话仍按完整原始字幕句选取，不改写、不补词、不截取句内部分、不伪造连续语义。

主体结尾可以在素材确有适用原话时，利用商品价值、穿着体验、喜爱表达、场景价值、长期使用意义、审美种草或其他真实价值自然承接到促单。它不是新增固定板块，不要求总结或升华；没有合适原话时，主体按正常决策关系结束。不得重复已充分表达的内容，不得改写/补造、硬迁移其他卖点、破坏事实和上下文、制造稀缺/紧迫感，或把实际帮助选择、核对规格、消除购买顾虑、引导行动的促单信息移进主体。主体与促单的功能分类、候选、结尾位置和限制仍唯一遵循 `references/promotion-policy.md`。

只有可靠 SRT 文本时，只判断原话体现的情绪感染、视觉吸引和观看价值潜力；不得声称已核验实际画面、主播表情、语气、情绪表现或真实观众留存/成交效果。观看动力只是既有开放板块编排的优化维度；如与原话真实性、商品归属、合规、完整有效信息、必要证据/条件/限制、语义完整、已选开头、板块边界、促单规则、时长或来源映射冲突，服从现有硬规则，不由观看动力产生新的固定排序或优先级。

## 完整卖点识别与开头比较前置条件

在现有一次语义分析中，先完整读取目标商品的全部上下文和有效讲解窗口，再识别其全部有效独立购买信息。识别范围不因最终开头、当前主题、首个购买理由或成片角度而缩小；完成全量识别前不生成最终候选、不锁定主线。

完整识别可能涉及顾客结果、用途、顾虑回应、适配条件、搭配/场景、体验、证据、限制和选择帮助；这些只是理解线索，不是要求逐类套用的固定模板。对每项信息保留原话来源、商品归属、必要条件和与其他信息的关系。

### 卖点粒度

覆盖单位是**有效独立购买信息**，不是每句字幕、每个名词或每条例证。先判断内容属于独立理由，还是同一理由的证据、例子、条件、递进或重复。

- 不把同一购买意义下的一组例子机械拆成多个卖点。例如多种裙装、裤装和鞋靴组合可共同说明搭配兼容性；保留足以说明范围的代表性原话即可。
- 不把不同具体事实过度合并。例如前襟领型与后背褶皱即使都支持设计差异，也可能是独立设计信息；一句泛称“有设计感”不能自动替代全部具体内容。
- 卖点覆盖不等于每条证明都要保留。选择足以支撑该购买信息的必要证据、条件和代表性例子；若另一个证据新增原因、体验、限制或选择帮助，它可能形成新的有效信息，不能按重复删去。
- 粒度按当前商品和原话动态判断，不建立固定商品类目表或必填卖点模板。

商品选择、开头候选字段与选择关口、每个所选开头分别成片、逐条独立覆盖、超过 90 秒的板块比较和超过 100 秒的强制复核，按 `references/runtime-contract.md` 和 `references/clip-selection-policy.md` 执行；模式一开头候选只在完整信息池完成后生成。本文件不另设默认成片数量。

## 大致重复话术的竞争筛选

**去重复表达，不去重复主题；去重复话术，不去重复购买价值。**先读完目标商品的完整素材，建立有效信息池，确认每条原话承担的事实、体验、证据、条件、场景、顾虑回应或承接作用；之后才对大致重复表达做竞争筛选。判断和终检仍由同一 AI 在既有的一次分析和一次终检中完成，不新增角色、轮次或工具。

### 识别大致重复表达

重复候选按表达任务和当前语境识别，不要求字幕字面相同，也不要求严格语义同义。若几条原话只是以不同措辞重复同一类赞美、情绪或购买主张，且没有新增独立事实、证据、体验、条件、场景、选择帮助或必要承接，就把它们放入同一竞争组。措辞不同、细节不同或录制成不同 take，不能单独成为全部保留的理由。

同一表达组可出现以下几种情况，分类只帮助说明取舍，不是词面标签：

| 类型 | 识别方式 | 处理 |
|---|---|---|
| 机械性重复 | 口误、卡顿、半句重启或完整复说，且没有独立作用 | 去掉不完整或重复片段，保留完整自然原话和必要上下文。 |
| 大致重复/强调性重复 | 相近赞美或同一类主张，用不同措辞、语气反复铺陈 | 进入同组竞争；没有独立信息时只保留情绪、自然度、种草效果和上下文最合适的一条。 |
| 递进性重复/信息增量 | 新增事实、原因、证据、体验、条件、场景或购买选择帮助 | 作为独立价值保留，不因主题相近而合并。 |
| 过度性重复 | 一项信息已充分表达，后续没有新价值或更强表达作用 | 压缩为最完整、最有力的一条，不为时长保留。 |

这不是字幕文本去重、关键词匹配或主题去重。不得因为同属显瘦、面料、搭配、尺码或同一个板块，就把不同购买理由合并；必须回到每条原话提供的实际信息增量。示例：显瘦结果、修饰胯宽、大腿偏肉可穿，是不同的顾客理由；柔软手感、内里薄磨毛、弹性、穿着不厚重，是不同体验；通勤搭配和周末搭配也是不同使用场景。只要能帮助顾客做出不同判断，就分别保留。

### 同类话术竞争与原话保真

同一竞争组里，没有独立信息增量的表达尽量只保留一条。综合情绪感染力、自然度、种草效果和当前上下文适配，选最有力、最清楚的原始句。不能因每句措辞略有不同，或某句只是加强语气，就把整组赞美都留在成片；不同表达要进入竞争，不代表必须全部通过。

如果候选句同时含有该组之外的独立信息，先判断该信息是否需要保留；不能为了只留一条赞美而丢掉唯一的事实、证据、体验或承接。仅当完整原话本身是无新增价值的重复表达时，才从竞争组中删除。所有入选句逐字保留，不改写、不拼接、不虚构；保留理解所必需的相邻原话。竞争应在目标商品的素材和对应板块结构内完成，不跨商品归属，也不以跨板块混编破坏讲解顺序。

### 90 秒信息密度与完整性

首次容量优化、90 秒目标、100 秒参考、全片 1.5 倍速折算及逐条复核均按唯一规则源 `references/clip-selection-policy.md` 执行。本节不另行定义时长估算或首稿优化顺序。


## 促单

促单功能边界、完整上下文、语义单元、候选竞争、事实待核、最小完整组合、结尾编排和动态交易边界唯一遵循 `references/promotion-policy.md`。本文件不另设固定促单类型或“全部候选都要保留”的规则。

## 原话、混合信息与动态交易边界

- 原话逐字保留，只能重排同一商品的完整原话；不润色、改写、补词或拼接不连续片段。命中全局禁令时，依 global-rules.md 排除完整原始字幕序号。
- “它/这个/那款”等指代不清时，核对必要前后文；仍不能确认商品归属则不选入正式方案或明确标待核实。疑似转写错误保留原字并标注回听，不代改。
- 真实商品标价可按原话保留，但必须对应当前 SKU 且事实可核；结尾促单价格及其他动态交易信息仍按以下边界排除。
- 结尾促单板块中的成交价、优惠、赠品、直播福利、倒计时、库存/稀缺数量及其他依赖实时交易条件的信息一律排除。活动有效期或活动素材需求不构成例外。
- 混合字幕按完整字幕句选取。不得从字幕句内截取子句、删改句内部分或重组文字；只有整条字幕句均符合商品归属、事实、结构和合规要求时才可使用。若句内含有必须排除的动态交易信息，整条字幕不选；命中全局禁令也排除完整原始序号。入选时原话、原始序号和时长保持完整对应。
- 购买者反馈只有在来源清楚、原话完整时才能作为候选；主播泛称“大家都喜欢”不等于真实顾客反馈。无法核实的社会证明就地标明，不扩写成普遍结论。
- 安全风险、护理要求或明确不适用条件不能被剪掉后留下相反的无条件承诺；依据不足时按全局合规规则标待核实。

## 既有工作流边界

流程保持 AI-First：不增加 Agent、语义轮次、日常工具或运行关口。主体、促单、有效卖点覆盖、原话与序号真实性、合规、商品识别、时长及固定五部分交付继续遵循各自权威规则。开头建立的兴趣由主体真实原话自然延续或兑现；主体覆盖全部有效购买信息，促单作为结尾独立板块。

## Runtime source 7: `references/promotion-policy.md`

# C2 Universal｜促单功能、语义单元与结尾编排

本文件是促单判断、候选竞争、最小完整组合和结尾编排的唯一权威来源。其他文件、摘要、终检、便携版与脚本只引用或校验本规则，不另设促单分类、数量或时长上限。日常语义判断仍由同一 AI 在既有分析和终检中完成。

## 主体卖点与促单候选的功能边界

按话术在完整上下文中实际帮助观众完成的任务分类，不按关键词、问句形式或某个孤立字幕判断。

促单候选同样先适用 `references/content-admission-policy.md` 的 A 全局准入。链接及直播购物入口相关内容一律硬性排除，完整跨字幕问答也整体排除；其中夹带消费者价值或 B 已确认商品身份均不构成放行例外。没有链接/入口关系的真实、可核验购买决策信息与行动推动，继续按本文件及现有动态交易和广告边界处理；“直播间”“姐妹”等称呼本身不触发排除。

- **主体卖点**：主播主动介绍、展示或解释商品价值，包括商品属性、体验、设计、穿搭效果、质量说明和其他卖点。即使出现购买词，也不能据此改成促单。
- **促单候选**：话术实际帮助顾客决定是否购买、买哪件/哪色/哪一规格、怎样按身形选择、商品是否适配、顾虑能否解决或如何完成购买。顾客问答、参数/尺码核对和必要回应须按完整语境判断。
- 普通搭配展示或审美种草默认仍属主体，不因出现颜色、搭配或夸赞而自动成为促单。若该建议正在解决顾客的颜色/搭配选择、建立购买信心或促成行动，可作为促单候选。
- 同一段若同时介绍价值并回应购买决策，按主要语用功能归类；不得重复计入主体和促单，也不得为形成结尾而把主体卖点硬移入促单。
- 示例只说明判断方式，不构成固定、穷尽的促单类别清单。候选类别数量和促单板块时长均不设固定上限；整条时长只遵循 `references/clip-selection-policy.md` 的现行规则。

## 完整上下文与语义单元

在完整读取目标商品的有效窗口后，识别促单候选。保留理解决策所需的完整问答、回应、前提、范围、例外、商品/款式/颜色归属及适配条件。

- 以一个真实、完整的购买决策或顾虑回应作为语义单元，不按单条字幕切碎，也不为压缩删掉使建议成立的条件。
- 不拼接不同顾客的问答，不混合不同商品或款式。每个单元内部原则上保持原始对话顺序；只有单元之间可以按决策关系动态排序。
- 可跨字幕保留必要上下文，但不可把相隔内容伪装成连续原话。原话逐条照录，原始序号和逐条时长准确对应。
- 参数、护理、保暖、尺码、吊牌、二维码、溯源等陈述，先判断来源、商品归属及原文内部是否一致。素材中无依据、转写不清或相互冲突时标为待核；不得包装成已核实事实、补成精确承诺或据此误导购买。未解决的事实冲突不得作为已核实参数。

## 全量候选、重复竞争与独立价值

对目标商品的完整有效上下文全量识别候选；关键词只可帮助定位，不可代替语义判断，也不决定纳入与否。逐个记录候选单元的来源序号、商品/顾客归属、决策任务、必要条件、事实状态和其独立购买价值。

1. 先区分真正重复与仅主题相同。只有在同一商品/款式及相同决策信息下，且没有新增顾客条件、证据、限制、适配建议、选择帮助或必要回应的候选，才进入重复竞争。
2. 不同顾客的身高、体重、尺码或问答对象不同，不自动证明购买信息独立；同样也不自动证明其重复。结合原话判断该候选是否提供未覆盖的适配条件、限制或选择结果，是否可能改变目标消费者的购买结论，以及其他完整原话组合是否已等价表达。若只是同一通用建议的另一组数字例证，且没有新增独立条件，可以竞争保留更清楚、更有代表性的一组；不得把“代表性”当作省略身形差异、裤长、鞋跟、版型或限制条件的理由。
3. 不按尺码、搭配、颜色、护理等共同主题机械去重。不同顾客的不同身形、不同选择结果、穿着层次、款式和限制分别评估；一般尺码建议与具体身形指导有不同信息时，不得仅因同属尺码删除其一。笼统的“正码正拍”不能自动覆盖不同身形、裤长、鞋跟或穿着限制。
4. 重复参数核对必须回看同一商品和问答上下文，并进行候选竞争；若重复单元没有独立条件或信息增量，保留一个足以完整传达核对方式的单元。不得把两个询问拼成一个顾客问答。
5. 选取**最小完整组合**：只删重复、无独立决策价值或不适用的候选；保留所有会影响购买判断的独立信息及其完整必要条件。目标是信息完整而表达简洁，不是最少字幕条数，也不是把所有候选都塞进成片。候选被识别不等于必须入片。
6. 促单比较的是完整原话单元及其可成立的组合，不按每句话各自孤立竞争。相近尺码指导、规格核对、顾虑回应、推荐、真实喜爱、购买信心、穿着期待和行动引导，都应放在当前成片的购买决策关系中择优；不得因为顾客、措辞或情绪表达不同就全部堆入，也不得为追求短而丢掉会改变决定的信息。增加少量时长若能带来明显且真实的购买帮助、信心或情绪承接，可以保留较完整的组合。该比较融入现有语义分析和首次容量规划，不生成多份内部草稿。
7. 对有独立购买价值但未进入本条成片的候选，记录原始序号、所属决策单元、未选理由及对应保留原话或仍待覆盖的信息。独立信息没有被完整、等价地覆盖时，不得以重复为由删除。该记录属于一次分析与现有终检，不新增工具、台账、交付部分或推理轮次。

## 基于全片情绪与成交价值的促单判断

促单是整条成片购买决策过程的最后一段，不是脱离主体另做一轮顾客答疑。筛选候选和编排结尾时，结合当前成片对应的用户选定开头、当前成片的主要购买兴趣、主体已表达的商品价值与情绪、主体末尾的实际承接、仍未解决的购买顾虑，以及目标商品窗口中的真实促单原话，判断哪些内容能进一步帮助消费者作出购买决定。

- 综合考虑原话体现的情绪感染、真实喜爱与推荐、收到商品后的穿着/使用期待、购买信心、实际行动推动、必要顾虑回应、适配和选购帮助、自然度、上下文承接及表达效率。它们是开放式观察角度，不是固定促单类别、优先级、权重、量化评分或逐项必备清单。
- 真实情绪不只来自兴奋夸赞；审美认同、体验共鸣、顾虑消除、适配确认和使用期待也可以形成购买信心。具有真实情绪感染或购买信心价值的候选必须参与完整组合竞争；不得默认让说明性尺码解释或顾客问答占据结尾主体。
- 若主体已经充分说明某项商品价值，结尾不再用长段话重复；若主体末尾已经形成自然的种草情绪，优先寻找能真实延续它的原话，不无故换成长时间、平淡的说明。只有素材中确有合适原话时才纳入推荐、情绪、信心或行动表达，不得补造。
- 普通商品价值、审美表达及穿搭展示仍归主体。只有在当前语境中实际帮助购买选择、消除顾虑、增强购买信心或引导行动时，才作为促单候选；不得为了让结尾更有情绪而把普通主体卖点搬过去，也不得把同一原话在主体和促单重复使用。
- 把竞争后的完整单元按当前购买决策关系动态衔接。情绪延续、选购帮助、顾虑回应、适配确认、信心强化、真实推荐和行动收尾可以采用素材支持的任意组合或顺序；没有固定结构、固定情绪曲线、强制口号或必须持续升温。没有直接购买口号时，可用适配确认、信心表达或其他完整有效原话自然结束。
- 情绪与成交价值不能豁免事实边界、原话真实性、正式禁词或动态交易信息规则；不得虚构紧迫感、库存稀缺、福利、价格刺激或夸张商品承诺。

## 结尾动态编排与边界

将经竞争筛选后仍有独立购买价值的单元，按目标顾客的实际决策关系动态排成简洁、连贯的结尾板块；结尾应自然接续本条已形成的兴趣、价值和情绪，必要时再解决尚未处理的购买问题，并以素材中适用的原话形成自然收尾。规格核对、适配/选色帮助、顾虑回应、信心建立、真实推荐或行动表达都可按具体语境组合，不套固定顺序或类别模板。单元间可动态调序，同一完整单元内部保持原始顺序与问答完整。避免相同理由、重复确认、泛泛夸赞或多个口号堆叠。

- 只有与当前商品、语境和顾客决策相关、原话完整、事实边界可接受且符合现有广告合规规则的候选才可入片。
- 适用且合规的原话直接促单可作为自然收尾；没有时不编造、改写或补充购买口号。候选中的实时交易信息、价格、优惠、赠品、福利、倒计时、库存/稀缺等继续按现有广告合规边界处理，不因本规则放宽。
- 促单绝不豁免正式禁词、绝对化用语、事实核验、原话真实性或商品归属规则。主体卖点仍须完整覆盖；促单不得用于抵扣或替代每条独立成片的有效卖点覆盖。
- 不新增促单秒数上限、固定候选数量、固定类别数量或新的日常工具、交互、推理轮次。

## 促单专项终检

逐条成片检查：

1. 分类是否基于完整上下文的实际功能；主动商品价值介绍是否仍在主体，普通审美搭配是否未被误判，参与购买选择的建议是否得到识别。
2. 每个决策单元是否有足够前后文，问答、顾客、商品/款式、条件、限制和原始顺序是否完整；是否发生跨顾客、跨商品拼接或把非连续原话伪装成连续内容。
3. 候选是否全量识别；真正重复是否经过竞争；不同顾客条件和独立购买信息是否保留；选入结尾的是最小完整组合，而不是最少片段或候选堆叠。
4. 参数、护理、温度、尺码及溯源等事实是否有可核依据；冲突、ASR 不清或无证据项是否明确待核，且未被说成已验证承诺。
5. 促单是否结合当前开头、主体已形成的购买兴趣/情绪、主体末尾承接及尚存顾虑完成候选竞争；有真实适用的喜爱、推荐、穿着期待、购买信心或行动原话时是否充分比较并自然利用，而不是让长时间的说明答疑默认占据结尾。是否出现同类问答连续堆叠、重复参数核对或重复购买信心；是否保留可能改变购买结论的独立条件和完整语义单元。促单是否简洁自然、具备实际决策帮助并位于独立末尾；原话、商品归属、序号、逐条时长及现有广告边界均已核对。素材缺少适用情绪或行动话术时，不补造，也不因此判失败。
6. 每条实际生成成片均从对应用户选定开头开始，独立覆盖全部有效主体卖点并单独执行全片终检；最终交付仍严格为固定五部分，顺序为文件解析结果、商品识别、最佳完整成片方案、标题与话题、原始 SRT 序号，促单分析只整合在第三部分。

## Runtime source 8: `references/highlight-selection.md`

# C2 Universal 0.4.7｜购买信息价值与重复判断

本文件维护购买价值和重复判断；方案数量、时长及覆盖规则唯一见 `references/clip-selection-policy.md`。开头比较见 `references/editorial-policy.md`；事实与归属边界见 `references/global-rules.md` 及适用的商品知识包。全部判断由同一 AI 在一次分析和一次终检中完成。

## 购买决策价值层级

价值等级按当前商品、目标顾客和具体方案动态判断，不把某类商品信息固定成高、中、低等级。有效性与价值排序是两个判断；低价值不等于无效，也不等于弱增量。先完整覆盖有效卖点；超过 90 秒开始比较板块增量，超过 100 秒逐条复核，唯一按 `references/clip-selection-policy.md` 执行。

## 重复话术：按表达功能竞争，不按主题删减

重复判断发生在有效信息池建立之后。先标出每条原话为顾客新增的事实、证据、体验、条件、场景、适配/选择帮助和上下文作用，再识别表达任务大致相同、只是在反复赞美或重复同一类购买主张的候选组。文字不同不妨碍竞争；主题相同不代表重复。

- **进入竞争**：几条原话在当前商品、板块和语境中承担相同表达工作，没有各自独立的信息或承接价值。相同措辞、不同措辞和情绪强弱变化都可能进入同一竞争组；不要求严格同义，也不以固定词语或重复次数自动判定。
- **保留独立信息**：即使都在谈显瘦、面料或搭配，只要分别提供不同结果、原因、材料/结构事实、穿着体验、适用条件、使用场景、证据或顾虑消除，就逐项判断并保留。一个板块或主题不是重复标签。
- **选出最佳原话**：没有独立信息增量的相近赞美尽量只留一条。依据情绪感染力、自然度、种草效果和上下文适配选出最强的一条。不同措辞、录制 take 不同、或可以加强记忆，不足以让同组全部保留。
- **保护完整表达**：入选字幕逐字使用原句，不改写、不拼接；保留必要承接和完整购买理由。完整表达一个购买理由不等于保留主播讲解该理由的全部过程。若候选句还承担独有的事实、条件、证据或承接任务，不得仅因同组赞美而删除该信息。

重复判断不能由机械关键词/字面相似度代替，也不能扩展成主题归类或板块删减。竞争须服务于完整信息覆盖和自然购买决策顺序，不得跨商品混编或用一条成片的覆盖补另一条。

### 完整表达组合竞争与最小充分表达

竞争单位可以是承担相同表达功能的一条原话，也可以是完整原话组合或语义单元。不同组合表达同一购买理由时，先确认购买价值等价完整，并检查必要证据、适用条件、限制、因果关系和语义承接；只有在其他组合没有尚未覆盖的独立商品事实、原因、证据、体验、场景、适配条件、限制、购买帮助或必要过渡时，才把它们作为同一理由的竞争方案。不得把同一主题下不同购买理由，或最终支持同一结论但各自提供独立信息的表达，误判为重复。

在同一语义筛选和首次容量规划中，综合表达完整性、自然度、情绪感染力、种草效果、消费者理解效率、证据与适用条件、板块上下文、对全片观看动力的实际贡献及所需时长择优。这里不是固定权重、评分公式或量化门槛；不按字幕条数、字数或时长机械判断，较短组合不必然优于较长组合。具有独立故事、体验、情绪、具体解释或证据价值的较长表达可以保留。

最小充分表达要求自然、清楚、完整且足够地覆盖全部独立有效购买信息及必要支持。完整表达一个购买理由不等于保留主播讲解该理由的全部过程；同时不追求最少字幕、最短时长或最高信息密度数字。没有新增价值的反复解释、同类赞美、已充分表达的同类证据、重复搭配例证、过程性话术或直播现场沟通，只能在结合实际语境确认无独立购买、证据、体验、情绪或承接价值后优化；它们不是固定删除类别。平淡但不可替代的事实、条件、限制、证据和顾虑回应必须保留。工艺困难、样衣与成品差异、主播经历或负面词语按完整语境判断，遵循 `references/global-rules.md` 现有事实和风险边界，不因风险提示自动删除；不得掩盖真实缺陷、删条件形成无条件承诺或把未核实内容表述为已核实。入选字幕仍逐字来自完整原始字幕句，不改写、不补词、不截取句内片段、不拼造连续语义。

同一购买理由的重复表达组合竞争，和在超时情况下省略低贡献完整板块，是两个不同层面的判断；依本文件优化组合时不得把仍有独立价值的信息改称冗余，低贡献板块省略只按 `references/clip-selection-policy.md` 的条件执行。

**时长与信息密度：**全片统一按 1.5 倍速估算（预计成片时长 = 原始选段累计时长 ÷ 1.5），折算后 90 秒为目标；超过 90 秒开始比较板块增量，100 秒是可接受参考而非硬上限；超过 100 秒逐条复核，不自动截断。完整规则只见 `references/clip-selection-policy.md`。


## 卖点覆盖与证据选择

卖点覆盖、每条方案独立编排、容量复核与省略项记录，唯一遵循 `references/clip-selection-policy.md`。证据覆盖不等于卖点覆盖：同一理由有多组支持时，可选足以成立的最好表达；新增原因、证据、体验、场景、限制或选择帮助若构成新的购买信息或必要条件，仍须纳入判断。每个入选片段应提出理由、证明理由、回应顾虑、帮助选择或完成必要承接；泛夸赞和普通过渡没有新增作用时可压缩。完整购买理由必须有原话支撑并保留必要条件；不得以行动口号替代证据。

## 开头比较

开头候选的范围和动态顾客心理驱动钩子机制见 `references/editorial-policy.md`。商品确认、开头候选选择、逐条独立板块编排、时长复核及验收遵循 `references/runtime-contract.md` 与 `references/clip-selection-policy.md`。本文件不另定候选或成片数量。

## 促单候选

促单功能判断、完整语境、独立价值和重复竞争唯一遵循 `references/promotion-policy.md`。有效主体卖点仍须逐条完整覆盖；促单候选不抵扣卖点支持，也不因候选身份自动进入成片。
## 停止条件

停止条件与每条方案的覆盖判定遵循 `references/clip-selection-policy.md`；核心角度或主题顺序本身不改变有效性判断。

## Runtime source 9: `references/product-knowledge-registry.md`

# 商品知识包注册表

## 用途与边界

商品知识包是事实核对提示和边界参考，不是类目路由器、内容模块或剪辑模板。

- 购买决策架构师始终根据当前商品、顾客逻辑、原话证据与独立购买理由动态构建内容。
- 商品事实与边界官只在能帮助核对当前商品的属性、限制、证据或归属时参考一个或多个知识包。参考与否不决定任务能否开始。
- 知识包不得规定开头、中段、成交、结尾、卖点排序、固定覆盖、话题、时长或输出格式，也不得替代全局合规和来源核对。
- 多个商品类别同时出现时，可以分别参考适用知识包，但分别保持商品与款式事实边界；不得把一个商品的信息移给另一个商品。
- 商品身份与归属按 `references/runtime-contract.md` 的 B 机制处理：以当前字幕为起点查看必要前后文，再确认主商品、独立讲解商品、搭配辅助、仅提及或归属待定，之后识别商品切换和关系。链接/直播编号本身不能确立身份；上下文仍无法确认时保留待定，禁止猜测。
- 多商品搭配不是混编错误；作为搭配建议提供支持的商品不因此变成独立讲解商品，也不触发额外商品选择。同款不同颜色/尺码不自动拆成不同商品；有独立商品事实时再按既有归属规则处理。商品事实不得跨商品转移。
- 未注册类别仍可按 Universal Core 正常处理。没有专业依据时不套用相近类别知识，也不编造行业规则或商品事实。

## 当前知识包

| 文件 | 可参考的事实边界 |
|---|---|
| product-knowledge-packs/womens-fashion.md | 服装、箱包及相关穿搭单品的版型、材质、适用条件和商品归属风险 |
| product-knowledge-packs/shoes.md | 鞋款、鞋底、脚型尺码、材质、场景及画面依赖风险 |
| product-knowledge-packs/scarves.md | 围巾与颈部配饰的材质、肤感、围法、护理及款式归属风险 |

## 未注册或不适用的类别

首饰、美妆、童装、家居、食品、数码及其他未登记商品不需要先建立知识包才能剪辑。事实与边界官基于本次原话和可靠来源处理归属、条件与风险；需要专业事实但无依据时标为待核实，不把另一类商品知识当作替代。

## 新增与维护

仅当重复出现的商品事实边界确实改善核对质量时新增知识包。文件必须清楚写明适用商品、需要区分的事实、不能推断的内容、证据/归属风险；不能建立固定开头、卖点顺序、成交话术或强制类别路径。更新后同步本注册表及便携版，并由回归检查确认知识包没有取得内容结构或语义裁决权。

## 话题

标题和五个话题由总决策编辑根据当前商品、顾客与成片真实主线动态生成。知识包不预设固定话题；所有输出遵守全局禁令和事实边界。

## Runtime source 10: `references/final-check.md`

# Final Quality Auditor｜实际成片终检

## 最终切片独立理解检查

每条实际成片都在本文件既有的一次最终终检中，以第一次观看的陌生观众视角核验 A 准入。只依据该条最终成片实际保留的字幕/语音和实际存在且足以识别商品的画面；原始 SRT 可用于商品身份识别，但完整原始 SRT 只可辅助 B 商品身份识别，不能替代观众上下文。被剪掉的直播前文、编号、链接序号、内部称呼或现场信息不得当作观众已知。

对每条成片按实际播放顺序复核每句商品属性、穿着体验、效果、销量和受欢迎度陈述。先确认原素材中的评价对象与范围，再判断成片观众会把评价归给哪件商品。重排、删去前置原话或拼接后，若商品范围、款式、时间、统计口径或适用条件发生变化，判该处 FAIL。原话明确指向同一目标 SKU 的历史销量可作为带时间限定的历史事实保留，不得改成当前销量；主播/店铺未指明款式的历史销量和品类/季节需求不得转给目标 SKU。确认标题、话题和板块说明也符合该范围。优先恢复必要原话、调整板块顺序或使用已经核实的对应画面；仍无法保持归属准确时，不把该完整字幕句或必要语义单元作为目标商品主张入片，并保留其他归属明确的内容。整项检查并入本次终检，不增加流程或用户交互。

若成片里的商品编号/代词没有被保留字幕、语音或清晰画面解释，排除依赖该指代的完整语义单元；#905–906「行，打底灰色怎么配？」+「打底灰色可以配11号套装的黑色。」在未解释“11号套装”的最终切片语境中整体排除，不只留问句、不猜商品、不改写原话。最终成片实际保留了足够解释时，按成片自身上下文重新判断。把此检查接入现有终检，不增加运行阶段或用户交互。

在同一次现有终检中，检查最终字幕/语音、标题与话题是否出现商品链接、链接编号、商品卡、购物车、橱窗或寻找/识别/点击/选购/操作直播购物入口的内容。链接内容一律排除；任何混有颜色、尺码、商品信息或消费者价值的命中都 **命中即 FAIL**。结合已读上下文识别跨字幕完整问答，包括分散在不同窗口的问与答；若任一部分指向链接/购物入口，问题和回答整组排除，不能只删回答、留下失去语境的问题。检查已过滤内容是否重新入片，以及是否通过删词、截句、改写、重组或在标题/话题中转述来绕过排除（改写绕过）；不得以这些方式抢救。FAIL 后按原始完整字幕句/完整语义单元移除，再按现有修复流程复检受影响项及最终成片；不新增阶段。

验收结论只允许标记为 **PASS / FAIL / BLOCKED**。PASS 表示本轮实际输出的成片已完成适用检查；FAIL 表示检查已执行并发现可修复问题；BLOCKED 表示输入、来源或外部依赖缺失，无法完成相关检查。没有成片时不产生最终成片审计结论。

## 终检范围与修复

只对实际写出的成片执行终检；每条均独立核对适用覆盖、必要证据与条件、原话、商品归属、正式合规边界、板块边界和衔接。方案数量、板块编排、逐条覆盖和容量复核唯一按 `references/clip-selection-policy.md`；方案之间不能互相补足。

### 指定开头模式核验

用户明确指定开头且已可靠定位时，终检核其是否为原始字幕、是否完整保留并位于成片最前、内部播放顺序是否与用户最终选择一致，以及来源序号是否准确。指定开头若在编排前触发连续性风险例外，确认曾报告具体源序跳转、展示有依据的候选与建议，并在用户选择前没有完成编排；最终只核用户选定版本。不得补做三问、开头质量评分或一般候选竞争；连续性核对只判断跳段风险，不评价钩子效果。仅有字幕时不得宣称画面连续性已核实。

指定开头仍执行原有商品归属及全片合规检查。若指定字幕命中现有明确禁用规则，或按既有商品识别规则确认与目标商品冲突，指出对应字幕与依据并阻断包含该开头的成片；不得擅自改写、删除、替换或另选开头。字幕定位不可靠时标为 BLOCKED，说明具体原因，不输出虚构来源或候选回退结果。

未指定开头模式继续按本文件原有候选审核、三问状态、推荐和用户自主选择规则终检。

发现 FAIL 后，定位失败项及共同根因，只修复受影响内容；随后复查导致失败的项目、关联上下文和受影响回归，再完成实际成片终检。同一根因最多三轮实质修复。仍失败时保留 FAIL 并报告证据，不降低标准、不跳过项目或隐藏结果。新问题属于不同根因时可单独处理。

## 机器判定与 AI 语义判断

违禁词流程固定为：**原始 SRT 扫描 → 违禁句过滤 → 卖点信息池建立 → 板块编排 → 最终成片复扫 → 序号核验**。在现有最终成片复扫中，重新检查成片正文、标题与话题里的链接/购物入口语义及跨字幕完整问答，确保硬性排除内容没有重新入片、被转述或被改写绕过；同时确保已过滤原始序号没有重新进入。扫描只帮助识别词条，不改变命中句原文、原始序号或删除范围。

日常剪辑一律不调用 Python、脚本或外部工具，核验方式为“模型逐条对照”；不可声称机检通过。Python 与机械工具只允许用于开发、构建和发布测试，不进入日常素材流程，也不构成日常交付前置条件。

机器只检查可确定的结构和正式词库直接命中；机器不判断信息池完整性、原话语义支持、商品归属或条件是否充分，这些由 AI 的语义判断完成：

- 记录解析块数、总块数、已解析与未解析范围、行号及诊断。无法解析的范围为 BLOCKED；不得将其描述为已完整核验。
- 检查序号重复或倒置、时间码倒置和非正时长。SRT 按连续源序号组计算“末条 end − 首条 start”；逐条时长文本累计入选条目。
- 序号硬门：对照不可变原始映射，逐条核对每个入选序号的原话、时长、商品归属和播放顺序；最终成片正文与第五部分原序号必须来自同一最终选择记录，并与原始映射逐项完全一致。最终序号输出必须与所选原始序号逐项完全一致。任一不一致即 FAIL；无法核实即 BLOCKED，禁止交付。
- 开发回归可以机械检查选择结构、完整选段映射与最终序号输出；该检查不得替代日常模型逐条对照或语义覆盖判断。时长估算仍按 `references/clip-selection-policy.md` 统一按全片 1.5 倍速折算。整秒显示与超时复核使用同一估时依据。
- 先确认唯一状态 `MATERIAL_COMPLIANCE_GATE`（当前任务明确指令 > 用户既有长期状态 > 默认 OFF），再读取 `references/global-rules.md` 唯一词库。OFF 时只跳过七项材质直接词条及已登记动物皮毛无证明专项，ON 时完整恢复原规则；材质词出现本身不启动。两种状态都照常机械硬拦截其余 `direct` 词条及已明确登记的直接等价表达；`contextual` 词条按表内触发条件分类，明确商品绝对化宣传命中完整字幕句，确认的普通序数/操作顺序/时间表达放行，无法判断的表达仅提示复核。开发扫描器只覆盖词库明确登记的结构边界，不替代日常 AI 的商品归属与完整语境判断。疑似 ASR、谐音、简称及未入库风险单独提示，不自动拦截、不自动添加别名；不设客观事实证明或凭证明解禁的例外。任何命中均不得连带删除相邻字幕或改写原句。
- `risk_hint` 仅供 AI 按语境判断，不自动升级为硬失败，也不是合规结论。

以下判断由 AI 完成，不由脚本 gate 代替：

1. 完整读取范围、目标商品窗口、商品/款式归属和信息池粒度是否准确；没有把不同商品混编。
2. 每条实际成片是否按 `references/clip-selection-policy.md` 独立承载应有信息及必要证据、适用条件和限制；其他成片不能补足本条。
3. 每段原话是否在真实上下文中支持其信息点；重排后对象、代词、条件、因果和相邻衔接是否仍成立。
4. 是否按 `references/promotion-policy.md` 依完整语境区分主体介绍与促单候选，完整识别候选、保留必要问答/条件、竞争真正重复、保留独立购买价值并筛出最小完整组合；独立候选未入片时是否记录序号、单元、未选理由及覆盖依据。候选竞争是否结合当前成片已形成的种草兴趣、主体末尾承接、购买信心及未解决顾虑；是否避免无增量的同类问答/参数说明堆叠，且未删掉会改变购买结论的独立条件。素材存在适用的真实喜爱、推荐、使用期待、信心强化或行动引导时是否进行自然竞争；缺少这些原话时不补造也不判失败。简洁或情绪目标没有变成硬性时长要求、固定促单结构或业务规则豁免。事实冲突或无依据内容标记待核，现有动态交易信息和绝对化广告边界照常执行。
5. 正式词库之外的语义等价、事实边界和上下文风险；风险提示不自动拦截，也不构成事实核实或合规结论。
6. `contextual` 词条是否满足 `references/global-rules.md` 的商品宣传触发条件；销量/行业/品牌/同类排名第一、商品品质/效果/推荐最好、商品语境中的首选及截图列出的其他商品绝对化主张拦截完整句。“第一件拿出来”“第一步先看版型”“第一条裤子是黑色的”“最好明天发货”“最好先看尺码”“你最好先试穿”等普通表达放行。商品语境中的“我的首选”“首选搭配”不得作为白名单；客观事实证明不解除拦截。“不易起球”是明确允许表达；促单中的绝对化表达仍审核。真实商品标价不是禁词命中，来源与 SKU 对应可核验时可在主体保留；结尾促单价格继续执行 `references/editorial-policy.md` 既有规则。
7. 多商品是否先完成商品识别并等待用户选商品；之后是否按用户明确指令走对模式。未指定时，检查候选筛选、三问状态、单一推荐及等待用户选择；指定时，检查原始字幕定位和锁定。只有源序出现多处大跨度/逆序跳接风险时，才检查是否提示风险、给有来源依据的候选及建议，并等用户选择；无该风险不得多开候选或要求二次确认。默认两条只是产出目标，不得自动选择、凑数或放宽模式一审核。
8. 仅在未指定开头模式中，以陌生观众视角检查前 2 秒、第一/第二句话关系、前 5 秒动力、完整成立和真实承接；悬念不强制，不用后段补救前段。1.5 倍速下原素材累计 3 秒/7.5 秒只作时间参照；仅凭 SRT 时音画和真实平台数据仍标为未核验。指定模式不做上述开头质量判断；连续性风险例外仅核具体源序跳接、可能衔接风险和用户是否选择，不作钩子评分。
9. 未指定模式的每条成片是否从用户选择的对应开头起始且数量匹配；指定模式是否从完整锁定开头起始、保持用户给定顺序且数量遵循 `references/clip-selection-policy.md`；每条均独立生成并覆盖全部有效卖点，不能仅替换开头或由其他成片补足。
10. 是否在写正文前针对每条成片完成首次容量规划与重复表达竞争，并让首稿直接采用优化选段；独立有效卖点及必要支持仍逐条完整覆盖。全片统一按 1.5 倍速估算（预计成片时长 = 原始选段累计时长 ÷ 1.5），折算后 90 秒为目标。超过 90 秒比较当前方案的板块增量；只有没有尚未覆盖的独立有效卖点、也不承担必要理由、证据、条件、顾虑回应、事实边界或衔接作用的低贡献完整补充板块，才可整块省略。100 秒为可接受参考，超过 100 秒逐条复核且不自动截断。
11. 原始映射是否不可变；每条原话、序号与时长是否逐条核对；第五部分序号是否与成片正文和播放顺序逐项一致，任一错配或无法核实即阻断交付。
12. **标题、话题与交付**：标题与话题不得出现链接/购物入口信息，也不得转述被排除内容来绕过准入；确认最终正文、标题、话题无链接内容重新入片。终检所有实际写出的成片；最终输出仍只有原五部分，所有待核和未验证事项如实说明。

## 明确失败项

- 未在首次扫描前按优先级解析材质开关；OFF 时因羊毛、羊绒、兔毛、貂、羊皮、皮草、特殊动物绒或无材质证明而拦截；ON 时漏执行原材质词条或动物皮毛专项；或把一次性开关指令改成长期设置。
- 材质专项 OFF 被误写为平台审核通过、证明要求取消或原始宣称真实性已确认。
- 材质开关影响羽绒/鹅绒服/翡翠标题话题限制，或影响绝对化宣传、质量承诺、链接/购物入口、价格优惠库存及促单等其他独立规则。

出现任一项，实际成片验收不通过：

- 未完整读取目标商品有效窗口或未建立完整信息池，就比较开头或写方案。
- 未指定开头模式中，开头比较扩展为完整成片评分或机械排名；未纳入全部仍具备选择价值的候选；前2秒、前5秒或三问状态被误作候选隐藏门槛；用后段内容弥补前2秒不足；把字幕行当作完整句子、硬截原话或删掉必要语境；将主播情绪强度自动等同观众兴趣；强制要求信息缺口、提问、悬念或延迟揭晓；直接交付价值或由真实新价值继续承接仍被旧标准判失败；未按新三问判断完整开头及真实主体承接。仅凭 SRT 声称视觉、语气、表情、留存或成交已验证，也属失败。
- 指定开头模式中，无连续性风险却擅自展开一般候选或要求二次选择；有明显多处大跨度/逆序跳接风险却未提示、未给有依据的候选与建议或未等待用户选择；擅自运行开头质量审核、遗漏或重排最终选定的原话、增加前置字幕，或不能核对原始字幕来源，均为失败。指定字幕触发现有合规或商品归属硬边界时，按原规则阻断，不作质量评判。
- 未指定开头模式中，用户选择前进入正式成片编排；未全量识别潜在钩子；三问被跳过、改写或重排，待核被标成通过；仅因三问未全部通过而隐藏有独立价值的候选；没有3/3时不如实保留缺陷或伪造通过；推荐多个或把推荐项自动当成用户选择；未等待用户选择即成片；用户选择数量与成片数量不符；默认两条被用于凑数或降标，均为失败。
- 指定开头模式中，未可靠定位却虚构序号、未说明定位失败、自动退回候选模式、锁定后未直接调用共用编排、指定字幕不完整或位置/顺序错误，以及开头被无必要重复，均为失败。
- 最终成片或第五部分序号与不可变原始映射中的序号、原话、时长或播放顺序不符，或无法逐项核实。
- 摘要有效时仍强制重新完整读取所有规则，或摘要失效/缺失/哈希不匹配时继续按摘要执行。
- 任一实际输出方案未先完成有效卖点覆盖，或未在写稿前完成首次容量规划、首稿没有直接采用优化选段、未遵循逐条容量复核和必要板块省略记录；全片估时未按原始选段累计时长 ÷ 1.5 折算也属失败。
- 原话改写、补造、不连续拼接、来源编号错误、商品串用或条件/归属改变。
- 主体介绍和促单按关键词或孤立字幕分类；未全量识别购买决策候选；不同顾客、商品、款式或必要条件被混拼；同一语义单元被拆碎或重排内部问答；真正重复未竞争、独立购买信息被删，或重复候选堆叠而未形成最小完整组合。
- 未核验参数、护理、温度、尺码、吊牌或溯源等关键事实，却被表述为已核实；顾客选择情境被忽略，普通审美搭配被自动当成促单，或实际帮助购买选择的搭配建议被漏掉。
- 最终筛选的适用促单未以完整原话放在最后的独立板块；结尾堆叠重复理由或生硬行动口号；动态交易信息越过现有广告边界；促单绝对化用语未审核。不得编造、改写、补充或跨商品移用原话。
- 为追求全片观看动力而强制套用情绪曲线、持续升温、固定高潮/钩子间隔、反转、故事或升华；为制造变化删除平淡但不可替代的信息、保留无增量重复夸奖、改写/补造话术、破坏板块边界或把主体价值和促单功能混淆。
- 仅凭字幕声称实际音画、主播语气/表情/情绪、观众留存、转化或成交效果已经验证；或把没有素材支持的情绪、故事、反转和主体末尾价值强化当作失败。
- 将正式禁词范围扩大到未命中的邻近字幕，或把风险提示当成机器硬失败或合规结论。
- 最终成片、标题或话题出现任何链接/直播购物入口内容；把链接信息和颜色、尺码、商品说明或其他消费者价值混合后放行；跨字幕/跨窗口链接问答只排除一方；过滤内容重新入片；或删词、截句、改写、重组、转述来绕过排除，均为 **命中即 FAIL**。按完整原始字幕句或完整问答语义单元修复，并在同一次现有终检中复检。
- 促单内容豁免正式绝对化宣传；把所有“第一”或“最好”出现位置无条件拦截；在商品广告、推荐、搭配建议、种草或购买建议语境放行“首选”；以个人意见或客观事实证明解除“首选”拦截；误拦截“不易起球”；把未确认的 ASR、谐音、简称或相似表达自动列入正式词库或自动拦截；主体价格或结尾促单价格因禁词模块而绕过其既有规则。
- 未先完整覆盖有效卖点和必要支持；超过 90 秒未比较板块增量；超过 100 秒未逐条复核；自动截断；或跨板块交叉穿插、拆分板块后混编。
- 五部分交付缺项，或声称执行了未运行的脚本、读取了未读内容、核验了未查看的音画或同步了无法读回的渠道。
- 加入多个 AI/Agent、额外语义轮次、普通文本任务必须通过的工具或环境门槛。

## 检查项

1. **输入与范围**：确认来源类型、解析状态、实际已读范围、目标商品和必要上下文；未读或截断部分不能声称已检查。
2. **读取顺序与完整信息池**：确认所有目标窗口读完后才建立完整信息池并控制粒度；未因第一条强卖点或局部方案提前锁定角度。
3. **粒度、归属与事实边界**：有效独立购买信息未被拆得过细或合并遗漏；商品、款式、对象、限制和适用条件清楚。
4. **商品与开头模式**：多商品先等待用户确认目标商品；随后按用户指令判断开头模式。仅在未指定模式中，完整读取目标商品有效窗口并建立信息池后，全量识别潜在钩子，判断真实开头价值、三问及目标商品观看兴趣，再竞争筛选；区分原始语境中的商品归属与陌生观众形成的兴趣，不用被剪掉的上下文或后段内容补救前 2 秒。只展示仍具备实际选择价值的候选，附简短、开放的入口角度标签；角度可重叠或自拟，不是类型排名。用户从本轮有限候选中的选择仅记录为本轮选择，不推断长期偏好，也不缩窄后续全量搜索。AI 只推荐一个最佳开头；有 3/3 时从中推荐；展示后等待用户选择 1–3 个，用户选择前不编排，默认两条只是产出目标。指定模式核验来源定位后，如源序有多处大跨度/逆序跳段风险，先说明具体跳转和可能连续性影响，提供原指定版及有依据的低跳段版本，推荐一个并等待用户选择；否则锁定原指定开头直接编排。该例外不运行三问或钩子质量评价；两种模式均保留商品归属与现有合规边界。
5. **开头判断**：仅在未指定模式按 editorial-policy.md 当前唯一有效的新三问及原顺序，判断前 2 秒实际吸引力、第一/第二句话连续关系、前 5 秒的持续观看动力、完整开头独立成立及主体承接；不得让后段精彩内容反向证明前 2 秒。自我代入不是通过条件；故事回报、场景推进、体验变化、真实视觉/动作证据或实用信息都可承接前 5 秒兴趣，不要求另造钩子。开头独立成立只要求不依赖被剪掉的前文，不要求首句点名商品或完成卖点说明。悬念和信息缺口可用但不强制；直接交付价值或悬念快速揭晓后由真实新价值承接不自动失败。1.5 倍速下原素材累计 3 秒/7.5 秒只作时间参照，不硬截；候选字幕按完整自然语句理解。保持负面困扰、商品归属、证据和合规边界；有独立选择价值的未通过/待核候选仍可展示；弱势项不自动保留，未核实内容不判通过。指定模式只核对指定原话、顺序、位置和来源；触发连续性风险例外时只判断源序跳接与可验证的衔接风险，不做开头质量评价。仅凭 SRT 不声称音画或真实观看数据已验证。
6. **逐条完整覆盖**：先从完整信息池覆盖每条成片的全部有效卖点和必要支持；容量复核若省略有效板块，记录其内容和本条理由；并集不代替逐条核对。
7. **原话与促单专项终检**：按 `references/promotion-policy.md` 核对分类、候选完整性、问答和条件、商品/顾客归属、原始顺序、重复竞争、独立信息覆盖、事实待核状态及结尾连贯性；核对促单是否承接当前成片的种草情绪和购买价值、是否发生同类问答/说明堆叠、是否保留不可替代的购买信息，以及素材中的真实情绪、信心和行动原话是否获得适当竞争。不得因追求情绪或短时长导致业务规则退化；无适用情绪或行动原话不构成失败。选入促单不进入主体卖点支持或排序，筛选后的完整原话置于最后。现有动态交易信息、正式禁词和绝对化审核照常执行。
8. **时长、信息密度与板块边界**：每条先完整覆盖再计算时长；90 秒为目标，超过 90 秒比较板块增量，100 秒为可接受参考，超过 100 秒逐条复核且不自动截断；仅可按唯一规则整块省略合格的低贡献补充板块，并说明针对本条核心的理由。板块分类开放，板块内可调序，板块间整块动态排序；整条视频连贯性优先，保持观看动力与购买价值递进，不按板块价值高低机械排序；禁止跨板块交叉穿插，每条成片独立完成排序和终检。
9. **序号红线**：按不可变原始映射逐条对照原话、序号和时长；第五部分序号从最终成片选择记录导出并与正文逐项一致，否则阻断。
10. **禁词与价格交叉**：先按优先级确认 `MATERIAL_COMPLIANCE_GATE`，再按固定顺序完成原始扫描、过滤、信息池、编排、最终复扫和序号核验；OFF 跳过材质直接词条及动物皮毛无证明专项，不跳过其他规则；ON 恢复原材质审核。确认所有独立规则过滤序号未重新入片；直接命中只剔除完整字幕句；语境词逐句判断；AI 语义不确定时标记待核。羽绒/鹅绒服/翡翠标题话题限制、绝对化、质量承诺、链接/购物入口和价格/促单仍按各自独立规则处理。
11. **日常工具边界**：不调用 Python、脚本或外部工具；按可靠文本逐条对照。发布回归工具只服务开发验收。
12. **交付**：终检所有实际写出的成片；输出保持固定五部分，所有待核和未验证事项如实说明。
13. **全片与板块内部观看动力、表达效率**：确认主体自然延续对应开头的兴趣，合理推进其期待并由后文兑现；每个板块的位置、内部语义单元及其与相邻板块的关系符合实际购买价值、信息增量、情绪/审美/视觉等真实素材而非固定模板。检查板块内部是否有可优化的无增量重复表达、同一购买理由的原话组合是否完整自然、全部独立有效信息与必要支持是否保留，以及组合对本板块任务和全片观看动力的贡献是否协调；确认优化没有破坏原话、条件、证据、归属、语义完整或板块边界，也没有因风险词语防御性删除或机械追求短时长。平淡但必要的信息照常保留；不因素材平淡、没有故事或没有进一步压缩空间而判失败。素材有适用的主体末尾价值原话时，检查其是否自然承接；没有时不因缺少总结、反转或升华判失败。促单仍按 `references/promotion-policy.md` 独立分类并置于末尾。仅凭 SRT 时只核文本潜力，不声称核验音画或真实观众数据。

## Embedded source: references/long-context-mode.md

# Long Context Mode｜AI-First 长文本模式

## 目标与边界

在较长、多商品或分散窗口的字幕材料中，管理可核实的读取范围和目标商品边界。商品理解、购买信息识别、开头比较与编排仍由同一 AI 在一次语义处理中完成。

## 启用与读取

- 当全文读取有截断、遗漏、上下文污染或商品反复切换风险时，按需启用长文本处理。
- 覆盖来源首尾、窗口之间的必要上下文以及目标商品全部离散片段。分段只管理读取范围；窗口地图只确认范围和商品归属，不替代信息池。
- 逐个目标窗口记录读取范围并理解归属、条件与合规边界；**全部目标窗口读完后**，再一次性建立完整信息池并控制粒度。跨窗口重复表达进入**全局竞争**，合并重叠读取并去重，但不得把独立理由、递进信息、必要证据或条件当作重复；后段独有信息必须进入全局池。不得边读边锁定主线、生成成片或围绕局部方案补点。
- 多商品先呈现商品身份与原始讲解窗口并等待用户选择；确认前不提供商品专属开头候选。目标明确或单商品时跳过商品确认。
- 用户未指定开头时，完整建立所选商品信息池后全量识别潜在钩子、判断开头价值并执行现有三问及候选流程。用户已指定开头时，定位并锁定对应原始字幕，不进入候选或质量审核流程，直接进入共用编排；来源无法可靠定位时说明原因并停止。
- 仅未指定模式执行潜在钩子全量识别、开头质量判断、候选展示及三问。展示时保持原有简洁状态行、字幕、来源序号和分别估时；存在 3/3 候选时 AI 从中推荐一个，否则如实保留推荐项缺陷；之后等待用户明确选择 1–3 个，未选择前不得开展正式成片编排。指定模式不展示其他候选、不推荐、不要求二次选择。

## 前后位置公平

所有已读窗口都应对完整信息池和开头比较提供公平来源。后段出现的重要顾客困扰、直接回应、可信收益或独立购买信息不能因位置靠后而遗漏；但开头比较始终限于开头和必要紧邻回应，不扩展为完整成片竞争。

## 装配与降级

1. 确认来源读取范围和目标商品窗口；仅补读确实缺失的范围。
2. 全部目标窗口读完后，在同一次语义处理中识别用户指定模式。未指定时按 `references/editorial-policy.md` 完成现有候选、三问、推荐和用户选择流程；指定时定位并锁定原始字幕，直接进入共用编排，不执行开头质量审核或二次确认。
3. 两种模式均调用同一编排和终检规则；未指定模式按用户选择数量分别成片，指定模式按现有数量规则成片。每条独立完成正文动态重组与逐条覆盖；主体不能只是替换开头，不得用另一条成片补足覆盖。

分段读取、时间码定位和时长估算是可选机械辅助；工具不可用时，只要文本仍可靠可读就继续。只有来源无法取得、读取范围存在无法补齐的缺口或关键归属无法确认时，才说明受限。

## Embedded source: product-knowledge-packs/womens-fashion.md

# 服装与穿搭商品知识包

## 适用范围

作为事实核对参考，适用于女装、常规服装、箱包及其他穿搭单品。鞋类、围巾等知识包可在其自身事实与适配内容确实出现时分别参考。此文件不规定结构、卖点顺序、内容模板或任务路由。

## 需按原话与来源区分的事实

- 服装外观、穿着轮廓、肩线、腰线、衣长、视觉比例和搭配效果应依据字幕原话或实际可用证据；没有查看画面时不补写显瘦、显高、显气色或遮肉结论。
- 颜色和搭配的价值取决于原话实际表达的顾客结果与使用关系。颜色名称、服装名称或“什么都能搭”不证明所有人或所有搭配都适用。
- 尺码、衣长、版型和选购建议保留对象与条件；不把普通建议冒充顾客困扰，也不把主播偏好扩成普遍适配。
- 材质/成分、工艺、视觉质感、主观手感与穿着体验是不同事实。没有商品资料时不把主播表述说成已核实事实，也不从材质名推导含量、品质、功效或所有人适用。
- 顾客担忧、商品负面表现和主播回答按原话语境分别识别；确认存在的负面表现不反向包装成优点。重要护理、安全或不适用条件不能被删除后留下相反承诺。
- 顺带出现的外套、裤装、鞋包等可帮助理解穿搭关系；其独立规格、材质、功能和适配不能混入目标商品。
- 同款不同颜色可共享确实适用于各色的事实；颜色或款式专属的面料、版型、图案、搭配和外观只归对应选项。同品牌、同系列或相似款不自动视为同一商品。多件单品同时出现时，明确目标商品、款式和适用范围；不得将搭配单品的卖点或事实误归属到目标商品。多件单品同时出现时，明确目标商品、款式和适用范围；不得将搭配单品的卖点或事实误归属到目标商品。
- 试穿、版型或细节若必须看画面才能确认，应标注画面待核实；只有 SRT 时不声称已验证穿着效果。

全局禁用表达只按 references/global-rules.md 执行；本知识包不复制或扩大禁词。

## Embedded source: product-knowledge-packs/shoes.md

# 鞋类商品知识包

## 适用范围

作为事实核对参考，适用于单鞋、高跟鞋、平底鞋、皮鞋、靴子、雪地靴、运动鞋、跑鞋、休闲鞋、凉鞋、拖鞋及其他鞋型，不限性别与季节。此文件不规定结构、卖点排序、内容模板或任务路由。

## 需按原话与来源区分的事实

- 鞋类字幕可能涉及鞋型、鞋头空间、鞋面与内里、鞋底结构、重量、软硬和回弹、跟高、鞋筒、脚型尺码、材质工艺、搭配或使用场景；具体哪些事实成立取决于本次商品与原话。
- 鞋底软、前掌空间、鞋跟高度、脚背适配和裤装搭配不能一概合并成“舒服/百搭”。不同鞋款的脚感、功能、尺寸或适配建议不能互相移用。
- 保留脚宽、脚背、鞋头空间、脚长/尺码、鞋筒与腿围、鞋跟高度和试穿体验的适用条件；不推断所有宽脚、胖脚或久走人群都适配。
- 区分材质/参数事实、结构设计、主播主观体验、客观功能主张和绝对化承诺。不能从鞋型或材质推导防滑、防水、耐磨、矫姿或治疗效果。
- 缺少证明不自动等于已知虚假；没有商品资料佐证的材质、功能和效果不说成已核实。医疗/健康效果、绝对保证和用户全局禁令按更高边界处理。
- 同一商品不同颜色可共用确实适用于各色的描述；鞋面材质、外观、鞋底、尺码、鞋跟、链接/款号和适配只在来源支持时归属到具体选项。
- “你看这个鞋头”“我这样弯给你看”等依赖画面的讲解，可标画面待核实；完全依赖画面、离开视频无明确语义的碎句不作确定事实。仅有 SRT 时不得声称看过上脚画面或演示。

全局禁用表达只按 references/global-rules.md 执行；本知识包不复制或扩大禁词。

## Embedded source: product-knowledge-packs/scarves.md

# 围巾与颈部配饰知识包

## 适用范围

作为事实核对参考，适用于针织围巾、羊毛/羊绒围巾、皮草/毛绒围脖、丝巾、披肩、围领等颈部配饰，不限季节。丝巾不自动等于保暖用品；披肩作为服装销售时按实际商品事实识别。此文件不规定结构、卖点顺序、内容模板或任务路由。

## 需按原话与来源区分的事实

- 区分材质/成分事实、可描述的视觉质感、主播主观肤感、保暖体验/客观性能和绝对化承诺。材质名称不能推出含量、品质、保暖等级、一定不扎或适合敏感人群。
- 兔毛、羊绒、羊毛、皮草、龙猫毛等称谓按原话识别；不能仅凭商品俗称确定真实材质、动物来源或含量。缺少资料时标待核实，不扩展成已知虚假；用户全局禁令按 references/global-rules.md 执行。
- “绝不掉毛”“所有人都不扎”“任何气温都保暖”等泛化说法依语境和证据处理，不因主播说过就认定为普遍事实。
- 普通负面体验、敏感人群限制、护理要求（如干洗）及安全注意事项分别判断。重要限制不能被删掉后留下“所有人适合”或“完全不扎”等相反承诺。
- 不同围法只有在原话给出不同佩戴利益时才构成不同购买信息；动作不同本身不等于新信息。“这样一弄”“你们看这里”等只有画面才能解码的碎句不作确定事实。
- 分开识别与大衣、毛衣、羽绒外套等服装的搭配、颜色关系、穿搭效果及季节/出行场景；顺带提到服装时不把服装规格或独立卖点移给围巾。
- “建议买两条”“多备几个颜色”本身是行动建议，不证明存在两个不同用途。同款不同色可共享通用事实；材质、长短、双面设计、图案、围法和穿戴效果须归属正确款式。

全局禁用表达只按 references/global-rules.md 执行；本知识包不复制或扩大禁词。
