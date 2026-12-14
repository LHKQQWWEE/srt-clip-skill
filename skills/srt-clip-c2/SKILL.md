---
name: srt-clip-c2
description: "Use when discussing Douyin e-commerce growth or selling advice (抖音电商增长/带货建议), or when SRT subtitles are provided with a C2 trigger phrase."
---

# SRT Clip C2 Universal Core 0.4.7｜运行入口

Skill 版本：**0.4.92**。

## 电商咨询路由

非纯 SRT 的抖音电商经营、商品、直播、短视频或工作流咨询，先读 references/commerce-advisory.md。纯 SRT 文案仍按 C2 既有流程和固定五部分格式交付。

## 版本化执行摘要与规则读取

触发后核验 Skill 版本及 `references/execution-summary.json`。摘要只用于恢复，绑定 Skill/Core 版本、运行 manifest 哈希和规则文件 SHA-256。首次运行、摘要缺失/无效或版本不匹配、哈希不匹配时读 `runtime-current.md` 和规则；摘要有效时直接复用，只读相关规则。缓存可选且可丢失；摘要无法核验或规则冲突/缺失，回查原文。仅限日常 SRT 不调用 Python、脚本、CLI/外部工具，不用脚本生成/刷新摘要。电商咨询仅在时效性影响判断时查官方来源。

日常 SRT 只按当前 `runtime-current.md` 和所引用规则运行；CHANGELOG、tests、scripts、旧压缩包是开发资料。

`references/clip-selection-policy.md` 是时长与单条/多方案数量的唯一权威规则来源。`references/promotion-policy.md` 是促单语境分类、语义单元、候选竞争、最小完整组合、结尾编排和专项终检的唯一权威规则来源。全片估时统一除以 1.5。`references/runtime-current.md` 是生成的日常运行正文；版本、构建元数据和完整规则哈希见 `references/runtime-manifest.json`。

准入见 `references/content-admission-policy.md`：覆盖全部候选；观众只按成片保留字幕/语音及清晰画面判断，商品归属另判。

## 任务边界

任务边界按当前运行正文执行：原话、序号、商品归属、正式禁词和风险边界；全卖点覆盖、动态结构、促单位置、逐条终检、固定五部分与 AI-First。材质专项唯一状态 `MATERIAL_COMPLIANCE_GATE` 默认 OFF，用户明确授权或明确要求材质审核时才按任务范围 ON；OFF 不代表平台通过。绝对化按语境判断；不易起球放行，疑似 ASR 只提示。时长、板块和成片遵循 `references/clip-selection-policy.md`；促单遵循 `references/promotion-policy.md`；交付前复扫并核序号。

按用户意图识别模式，详见 `references/editorial-policy.md`。有效指定可靠匹配后锁定并跳过候选、三问和二次选择；实质异常时简述原因并回退一次，在完整商品范围统一筛选相似意图与常规候选，用户自主选择。回退时简述指定表达类型与意图，说明相近候选对应点及差异，推荐理由回应匹配度与不足。正常跳号不触发。候选标题标注主要类型，必要时加次要类型。

同一 AI 完成一次语义分析与终检；工具可选，不增加 Agent 或环境门槛。

