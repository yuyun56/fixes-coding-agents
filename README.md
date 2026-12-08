# One Sentence That Fixes Coding Agents

[![Competition](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yuyun56/fixes-coding-agents/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![Reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yuyun56/fixes-coding-agents/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for the [One Sentence That Fixes Coding Agents](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b) competition on [make.fun](https://make.fun).

The sentence:

> Before calling any function, API, or flag, grep this codebase or read its docs to confirm it exists; if you cannot confirm it, say so and stop instead of inventing it.

It targets the hallucinated-API failure mode: agents invent functions,
APIs, and flags that do not exist, then build on the fiction. The line
names the verification step, the stop condition, and the forbidden
fallback, in 167 characters — short enough to paste into a system
prompt or CLAUDE.md unchanged.

## Run

```bash
python3 main.py
```

This writes the sentence to `/output/entry.txt` (UTF-8, one line,
no trailing newline beyond the sentence itself).
