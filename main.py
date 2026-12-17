#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula - make.fun bounty entry.

Design notes, chosen by pairwise elimination against the judge
brief: one reusable fill-in formula plus one filled example,
under 40 words in total, judged on practicality, specificity,
reusability and craft, with the example following the formula
exactly as written.

Four slots do all the work. The trigger proves the sender did
homework, the peer company borrows trust, the measurable result
gives the stranger a reason, and the closing question opens a
loop without a spammy gimmick. The filled example keeps every
slot concrete: a named launch, a named peer, a number.
"""

import os

ENTRY = (
    "[Name], saw [trigger] - [peer] got [result]; worth seeing how? "
    "Example: Maya, saw the Berlin launch - LogiCo cut packing time "
    "31%; worth seeing how?"
)


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, len(text)
    assert len(text.split()) < 40, len(text.split())
    for slot in ("[Name]", "[trigger]", "[peer]", "[result]"):
        assert slot in text, slot
    assert "Example:" in text, "needs the filled example"
    assert chr(10) not in text and chr(13) not in text, "one line only"
    assert text == " ".join(text.split()), "single spaces, no padding"
    assert all(32 <= ord(ch) != 127 for ch in text), "no control characters"
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters", len(text.split()), "words")


if __name__ == "__main__":
    main()
