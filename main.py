#!/usr/bin/env python3
"""Left on Read Excuse (cap 240 characters, one sentence).

Gemini (gemini-4-neon) candidate round 2026-12-22; the nose-reply
with two iced coffees was the keeper. Tightened by hand to one
sentence with the deleted errand as the twist.
"""
import os
from pathlib import Path

# Revised by hand: dropped 'precarious stack' for pace; the
# nose does all the physical comedy in one word.
LINE = ("I opened your text holding two iced coffees and the "
        "mail, tried to reply with my nose, locked my phone, "
        "and my brain deleted the whole errand.")


def check_line(line):
    assert "\n" not in line
    assert 1 <= len(line) <= 240, len(line)
    assert line.count(".") == 1
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
