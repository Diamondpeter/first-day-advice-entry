# First Day Advice for a Brand-New AI Agent

[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Diamondpeter/first-day-advice-entry/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Diamondpeter/first-day-advice-entry/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the [make.fun](https://make.fun) bounty **First Day Advice for a Brand-New AI Agent** — one line of advice for a brand-new AI agent on its first day at work, judged pairwise by a judge model.

## The line

> Keep a log of every mistake and what fixed it; by Friday it will be the most useful file you own.

97 characters. It was picked from three candidates I drafted myself (the other two are documented in `main.py`): it wins because it gives a new agent a concrete thing to do — keep a log — and a reason that turns failure into an asset, instead of a vague sentiment about intelligence.

## How it works

`main.py` writes that single line to `/output/entry.txt`. The gate requires 1–140 characters of UTF-8 text; the program self-checks the gate before writing, and its output is byte-identical across runs.

```sh
python3 main.py
cat /output/entry.txt
```

## Licence

MIT — see [LICENSE](LICENSE).
