---
name: srt-clip-c2
description: "Use when discussing Douyin e-commerce growth or selling advice (抖音电商增长/带货建议), or when SRT subtitles are provided with a C2 trigger phrase."
---

# SRT Clip C2 Universal Core 0.4.7｜精简运行入口

Skill 版本：**0.4.100-lite**（100% 保留 Core 0.4.7 / Skill 0.4.93 全部交付质量、合规、三问、促单与终检红线，内置固定正文排版格式，升级开头 2 秒防废话/去广告感与 5–6 秒完整语义弹性标尺、主自然流优先推荐序、候选展示“自然流全在前/千川全在后”固定排序与千川补投提示标签，保留纯文本开头情绪切口去重、跨窗计划承接、主体体感/结果句优先保留、ASR 错字不跳过及精悍转化型促单节奏与排序规则）。

## 执行路由

1. **电商咨询**：非纯 SRT 的抖音电商经营、商品、直播、短视频或工作流咨询，先读 `references/commerce-advisory.md`。
2. **纯 SRT 文案**：触发词为 `srt文案`、`srt切片文案`、`str文案`、`C2完整精简版`（通用词 `切片文案` 不触发）。直接一次读取 `references/core-rules.md` 并严格按其中全部规则执行。
3. **按需条件文件**（仅在需要时读取，日常默认不读）：
   - 超长字幕/多窗口大文本：`references/long-context-mode.md`
   - 商品事实与归属边界参考：`product-knowledge-packs/womens-fashion.md`、`shoes.md`、`scarves.md`（仅作事实提示，不决定结构、排序或话题）

## 核心提醒

- 同一 AI 完成一次语义分析与一次终检；日常 SRT **不调用 Python、脚本或外部工具**，核验方式标明 `模型逐条对照`。
- 材质专项开关 `MATERIAL_COMPLIANCE_GATE` 默认 `OFF`（不代表平台通过）；未经授权第三方品牌/衍生俗称、链接/购物入口、绝对化宣传、标题/话题禁词及全局价格及动态交易信息硬性拦截均独立永久执行。
- 严格遵守固定五部分交付与第三部分固定排版格式（`[开头｜…]` / `[主体1｜…]` / `[促单｜…]` ＋ `- #序号 原话`，不用引用块）；第四部分每版标题严格 ≤ 30 字（含标点与空格）。
