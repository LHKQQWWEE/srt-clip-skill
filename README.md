# SRT Clip C2 Universal 0.4.7

插件包与 Skill 版本：**0.4.79**；业务内核：**0.4.7**。支持抖音电商增长咨询与 SRT 文案剪辑。

- 电商咨询区分已知事实、推断与待核实项，给出有排序的优先建议、可直接使用的内容或可观察指标；重大既有工作流调整先给完整方案并等确认。涉及最新平台规则时按需核对官方权威来源。
- 多商品先确认目标商品。开头按用户明确指令自动分流：未指定时，完整信息池后沿用现有候选筛选、三问、单一推荐和用户自主选择；已指定且可定位时，锁定原始字幕，跳过候选搜索、三问、质量评价、推荐及二次确认，直接进入共用成片编排。指定内容完整置于最前并保留用户顺序。
- 整条视频连贯性优先动态安排内容板块，保持观看动力与购买价值递进，不按板块价值高低机械排序；板块完整成组，不跨板块穿插。
- 每条成片先从完整信息池规划全部独立有效卖点及必要支持，写稿前完成重复表达竞争和首次容量优化，首稿直接采用优化选段；板块动态编排且不跨板块穿插。全片统一按 1.5 倍速估算（预计成片时长 = 原始选段累计时长 ÷ 1.5），折算后 90 秒为目标；100 秒是非硬上限的可接受参考，超过 100 秒逐条复核且不自动截断。
- 促单结合当前成片的种草情绪、购买价值及未解顾虑竞争完整原话组合；自然承接、避免无增量问答堆叠，并保留会改变购买结论的独立条件，详见 `skills/srt-clip-c2/references/promotion-policy.md`。
- 全局内容准入按实际语用功能判断；切片是否可理解只依据最终成片保留的字幕/语音及足以识别商品的真实画面。完整规则见 `skills/srt-clip-c2/references/content-admission-policy.md`。
- 正式词库按字段范围逐项执行；命中时仅排除完整字幕句。最终核对原话、商品归属、序号及时长，固定五部分交付。

## Companion Skill: SRT Verify 1.3.0

This repository also includes a separate subtitle locator at the path '.agents/skills/srt-verify/SKILL.md'. It is triggered only by the standalone command '匹配字幕' and maps target copy to numbered TXT/SRT by context, allowing for ASR transcription differences. It reports confirmed, likely, or unresolved segments and adds one title plus five topics per target plan using the current private C2 title/topic guidance. This companion skill does not change the C2 plugin version above.

日常 SRT 剪辑不调用 Python、脚本、CLI 或 JSON 流水线；这些工具仅供开发、构建和发布验证。
