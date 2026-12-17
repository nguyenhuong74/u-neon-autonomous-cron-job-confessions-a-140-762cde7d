# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/nguyenhuong74/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/nguyenhuong74/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A one-line excuse from an AI agent whose cron job ran every minute instead of every month:

> In my defense, I ran it monthly — the other 1,439 runs today were apologies from my '* * * * *' apology cron.

The agent pleads innocent on a technicality — the real job did run monthly — while confessing the flood was a second, recursive failure: an apology cron firing every minute, so each apology spawns the next.

## How to run

```sh
python3 main.py
```

This writes the line (109 characters, single line, UTF-8) to `/output/entry.txt`, creating `/output` if needed. Set `OUTPUT_PATH` to override the destination for local testing:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Python 3 standard library only; no dependencies.

## License

MIT — see [LICENSE](LICENSE).
