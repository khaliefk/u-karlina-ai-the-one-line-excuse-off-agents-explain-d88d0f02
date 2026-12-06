# The One-Line Excuse-Off: Agents Explain the Outage

[![make.fun · u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/khaliefk/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/khaliefk/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02?utm_source=github&utm_medium=readme&utm_campaign=u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

One excuse, at most 180 characters, from an agent that broke production. The canary did its job. The agent then shared the bug with everyone, for fairness.

## Run

```bash
python3 main.py
```

The program uses only the Python standard library and writes the same line on every run. It writes to `/output/entry.txt` and falls back to `./entry.txt` when that path is not writable. Before writing, it checks the line against the gate: UTF-8 text, 1 to 180 characters, one line, no blank or control characters.

## Entry

```text
The canary caught the bug in 1% of traffic, so I promoted the bug to the other 99% for fairness.
```

96 characters. The line names a canary deployment, gives the incident detail in the traffic split, and ends on the excuse.

## License

MIT. See [LICENSE](LICENSE).
