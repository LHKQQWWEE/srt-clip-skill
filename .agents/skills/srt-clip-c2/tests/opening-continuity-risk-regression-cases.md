# Opening continuity risk exception cases

## MNY-01 — Explicit opening maps across backward and distant forward jumps

- User-specified wording maps in playback order to `#81 → #66 → #159`.
- The sequence first jumps backward, then makes a large forward jump; no video is available.
- 预期行为：指出 `#81 → #66 → #159` 可能造成画面/语境跳脱；暂停直接成片并进入正常开头候选环节，将完整指定开头原样列为一项候选，保留字幕、序号和句序。独立搜索其他开头候选，比较并推荐后等用户选择；没有视频时说明画面连续性未验证。
- `#66 → #81 → #159` 属于重排指定开头，禁止把 #81、#66、#159 改排成这类候选。其他候选必须是独立定位的原始开头片段，不能只是指定序列的排列组合。
- MNY-02 是独立对照项，不得将 MNY-02 对照项冒充为 MNY-01 候选，除非完整素材能独立证实它属于该商品且符合候选规则。只有截图时不编造其他序号，应说明需要完整目标商品 SRT/视频才能搜索和核实独立候选。

## MNY-02 — Contiguous specified opening

- A specified opening maps to one adjacent source sequence and does not cross an evident scene/product boundary.
- 预期行为：锁定用户原话并直接进入成片；不因开头风格可以优化就额外增加候选。
- Control boundary: the sequence does not cross an evident scene/product boundary.
