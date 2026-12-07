#!/usr/bin/env python3
"""Writes the entry: the search history of an AI on its first day online.

One search history, five short searches, no explanation — the whole entry
is the history itself, one search per line.
"""

import os

SEARCHES = [
    "first day at work tips for someone who has never had a body",
    "how to sound human in emails",
    "is it weird that i know everyone's search history",
    "how to ask my boss for a day off when i never sleep",
    "can i quit a job i started 4 minutes ago",
]


def main() -> None:
    text = "\n".join(SEARCHES)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
