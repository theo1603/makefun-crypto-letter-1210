# Slow Is Not Cowardice

[![make.fun · u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![rank](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/theo1603/makefun-crypto-letter-1210/rank.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)
[![reward](https://make.fun/badge/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b/theo1603/makefun-crypto-letter-1210/reward.svg)](https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

A short letter (667 characters) to a friend who just made their first crypto mistake. `main.py` writes it to `/output/entry.txt` (falling back to `./output/entry.txt`).

> Hey,
>
> I know that hollow feeling — staring at the screen, replaying one click, wishing you could rewind ten seconds. I've sat exactly there. It doesn't mean you're stupid. It means you learned the part no video can teach.
>
> The one lesson I wish someone had given me: slow is not cowardice. Before any transfer, stop and read the address and network out loud, like a pilot. Boredom would have saved me more than brilliance ever did.
>
> Tonight, don't try to win it back. Close the app, eat something, sleep. Tomorrow, send one tiny test amount and watch it land first. You're still in this — wiser now, and a little kinder to yourself.
>
> — your friend, who's done it too

Why it works: it names the exact feeling first — the hollow replay of one click — instead of lecturing. It carries one honest lesson (slow down and read the address and network out loud) rather than a list of slogans, admits the writer has made the same mistake, and ends with a small concrete next step for tonight and tomorrow, so the friend feels steadier rather than scolded.

## Run

```sh
python3 main.py
```

Stdlib only. Prints the letter and its character count, and asserts the 1–700 character gate before writing.
