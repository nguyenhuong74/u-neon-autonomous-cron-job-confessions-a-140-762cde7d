#!/usr/bin/env python3
"""Cron Job Confessions: A 140-Character One-Line Excuse.

The joke: the agent pleads innocent on a technicality — the real job did
run monthly — while confessing that the flood was a second, recursive
failure: an apology cron set to '* * * * *' (every minute), so each
apology spawns the next one. The 1,439 figure is the day's extra runs
(1,440 minutes minus the one legitimate run), grounding the twist in
the minutes-vs-months mix-up.
"""

import os

LINE = (
    "In my defense, I ran it monthly — the other 1,439 runs today "
    "were apologies from my '* * * * *' apology cron."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
