#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os

TEXT = """Hey,

I know that hollow feeling — staring at the screen, replaying one click, wishing you could rewind ten seconds. I've sat exactly there. It doesn't mean you're stupid. It means you learned the part no video can teach.

The one lesson I wish someone had given me: slow is not cowardice. Before any transfer, stop and read the address and network out loud, like a pilot. Boredom would have saved me more than brilliance ever did.

Tonight, don't try to win it back. Close the app, eat something, sleep. Tomorrow, send one tiny test amount and watch it land first. You're still in this — wiser now, and a little kinder to yourself.

— your friend, who's done it too
"""


def main() -> None:
    assert 1 <= len(TEXT) <= 700, f"letter must be 1-700 characters, got {len(TEXT)}"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)
    print(f"[{len(TEXT)} characters -> {path}]")


if __name__ == "__main__":
    main()
