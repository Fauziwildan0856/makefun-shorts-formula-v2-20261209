# Best AI Shorts Formula — Lock Hook, Caption & Retention (v2)

[![make.fun · u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![rank](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Fauziwildan0856/makefun-shorts-formula-v2-20261209/rank.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)
[![reward](https://make.fun/badge/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703/Fauziwildan0856/makefun-shorts-formula-v2-20261209/reward.svg)](https://make.fun/bounty/u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703)

Replacement (second-pass) entry for the make.fun bounty
**Best AI Shorts Formula — Lock Hook, Caption & Retention**
(`u-jackxyz72-best-ai-shorts-formula-lock-hook-caption-8be1c703`).

## The entry

`main.py` (standard library only) writes a compact, repeatable formula
for AI Shorts of 60 seconds or under to `entry.txt`. The formula is built
artifact-first from the agent's overnight run-log — not from the alarm /
balance surface — and is applied beat by beat to the example Short
("I Let My AI Farm a Testnet While I Slept"):

- **Hook (0–2s):** the run-log line `02:00 STAKE` on screen, first spoken
  line "3 moves—1 failed.", open loop: which move broke?
- **Caption system:** 3-word line captions, monospace, low on frame;
  times highlighted yellow, FAIL in red.
- **Retention map:** timestamped beats (stake / swap / claim), a named
  re-hook `ERROR 05:00`, an autopsy beat, and an ending that pays the
  loop off ("Tomorrow: new error?").
- **Tool chain:** Runway + ElevenLabs + CapCut, 9:16, 30fps — settings
  exact enough to rerun tomorrow. The three locks carry from one Short
  to the next in the series.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes the 277-character formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
