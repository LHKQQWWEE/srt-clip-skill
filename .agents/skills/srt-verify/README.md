# SRT Verify 1.3.0

字幕匹配 Skill。精确触发指令：`匹配字幕`。支持带序号 TXT 和 SRT。目标文案和源字幕都可能有 ASR 转写错误，按前后文、话题、说话轮次和口播顺序定位，不要求逐字一致。

匹配按段标记 `confirmed`、`likely` 或 `unresolved`。最可能的候选可以进入序号并标明听原音确认点。无法定位的段落单列目标原文与候选，其他已定位内容照常交付。脚本独立核验字幕编号和文案分段，并单独报告标题话题格式与语义匹配状态。

每份独立目标文案配一个作品标题和五个话题，按当前私有正式版 SRT 文案 Skill 的标题话题规则生成。若执行摘要失效，读取同版本运行正文和权威规则。输出最后一节遵循 SRT 文案 Skill 的序号格式，代码框仅含序号。存在未定位段时，在序号节前说明编号只含已定位或最可能候选的段。

## 安装

解压后将整个 `srt-verify` 文件夹复制到目标 Codex/Agent Skills 目录，例如：

- `D:\codex\.codex\skills\srt-verify` (this environment)
- `%CODEX_HOME%\skills\srt-verify` (other configured environments)

安装后重新加载/开启会话。仅输入独立命令 `匹配字幕` 时调用；引用或讨论该词不会触发。

## 校验器

脚本负责编号、范围、分段和时长等确定性检查，并单独检查标题话题格式。标题话题有格式问题时输出提醒，但不会因此隐藏已核对的序号。脚本保留匹配状态，不判断口播语义、同音字或候选是否合理。相似度只帮助查找，不作自动门槛。建议 Python 3.10+，无第三方依赖。

```powershell
python scripts/srt_verify.py inspect path\to\source.txt --from-id 1182 --to-id 1191
python scripts/srt_verify.py validate path\to\source.txt path\to\target.txt path\to\mapping.json
```

`inspect` 支持标准 SRT，以及每行 `序号 时长秒数 原文` 的 TXT。其他格式若未被识别，脚本会报错，不会猜测格式。
编号 TXT 可在首行使用 `【字幕列表】` 标题；其余非空行必须符合字幕格式，避免格式异常的行被静默漏掉。

`target.txt` 保存用户目标文案原文。`mapping.json` 按原顺序拆分目标，每段的 `target_text` 必须保留对应原句。匹配时从源文件用 `source_ids` 读取 TXT/SRT 原文，不能为了提高相似度改写目标句。每份目标文案提供一个 `title_topics` 对象，含一个标题和五个以 `#` 开头的话题。

每段记录 `match_status`、合理候选、匹配依据、上下文序号和具体证据。`confirmed` 与 `likely` 要提供连续的 `source_ids`，并把所选范围列入 `candidate_ranges`。`likely` 还应提供 `review_note`。`unresolved` 的 `source_ids` 为空，候选可列在 `candidate_ranges` 中，也可留空。单个 `unresolved` 段不会阻断其他已定位段。

示例：

```json
{
  "title_topics": {
    "title": "柔软针织上衣的两种穿法",
    "topics": ["#针织上衣", "#两种穿法", "#通勤穿搭", "#约会穿搭", "#穿搭分享"]
  },
  "segments": [
    {
      "id": "T1",
      "target_text": "你穿这套衣服出去",
      "source_ids": ["1183"],
      "candidate_ranges": [["1183"]],
      "match_status": "confirmed",
      "match_basis": "text_and_context",
      "context_ids": ["1182", "1184"],
      "match_evidence": "紧接着的字幕继续讲这套衣服，前后是同一段口播。",
      "difference_note": ""
    }
  ]
}
```

`match_basis` 取 `text_and_context`、`context`、`audio_confirmed`、`user_confirmed` 或 `unresolved`。匹配结果需引用相邻上下文并写明依据。上下文序号必须存在，且所选范围内部连续。用户确认需记录具体确认内容及完全对应的 `user_confirmation_source_ids`。目标与字幕有实质差异时记录在 `difference_note`。目标句只覆盖整条字幕的一部分时，仍按整条字幕编号，并在差异说明中列出字幕多出的词。

`target_text` 拼接后必须覆盖 `target.txt` 全文（忽略空白和标点）。机械核验通过时，脚本可同时返回已定位序号与 `unresolved_segments`。如果没有已选编号，不返回空序号串或零时长。编号缺失、不连续、顺序错误或目标文案漏段会阻断序号输出。标题话题格式问题通过 `title_topics_valid` 和 `warnings` 显示，不隐藏已核对的序号。

相似度为 NFKC 归一化、忽略空白和标点后的字符编辑相似度，不是真实准确率。它只帮助查找可能候选，不用于自动放行或阻断。`ok` 表示字幕映射的机械核验通过，`match_complete` 表示没有 `unresolved` 段，`title_topics_valid` 显示标题话题格式检查结果。查看 `review_segments`、`unresolved_segments` 和 `warnings` 报告复核项、标题话题格式和未记录的文字差异。

## 自测

在 `srt-verify` 文件夹运行：

```powershell
python tests/test_srt_verify.py
```

测试不需要联网或安装依赖。
