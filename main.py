#!/usr/bin/env python3
"""The joke: a tiny midnight incident, reported flatly, then back to food.

The cat treats a very strange side effect as a minor update, and the
real emergency is still the empty bowl. That deadpan pivot is the punchline.
"""

import os
import sys

MESSAGE = "i ate a bug at 2:58 and now i can hear colors. anyway, the bowl"


def validate(text):
    if not text or "\n" in text or "\r" in text:
        raise ValueError("message must be one non-empty line")
    if len(text.encode("utf-8")) > 120:
        raise ValueError("message is too long")


def main():
    validate(MESSAGE)
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(MESSAGE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(MESSAGE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
