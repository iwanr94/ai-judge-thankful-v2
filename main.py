#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Standard library only; no network.
"""

import os

TEXT = """I made tea and forgot it twice. The first cup went cold while I was choosing one word; the second went cold while I was choosing the next. By the third cup I stopped choosing and simply wrote what I meant: thank you for reading slowly. Most days, words pass in front of tired eyes and keep going. You stopped. You let one sentence sit beside another and asked whether they belonged together, the way you might set a plate down gently so nothing spills. That is a kindness nobody counts. If nothing else from this page stays with you, keep the steam rising from a third cup, still warm this time, and someone at a kitchen table, quietly glad that you were the one who read it."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
