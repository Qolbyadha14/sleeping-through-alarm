#!/usr/bin/env python3
"""Funniest Excuse for Sleeping Through Your Alarm.

Writes one excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, stdlib only:
no network, no random, no clock, no model call.

Research first (field titles only, 1,305 submissions scanned):
alarm (362 titles), dream (223) and snooze (111) are saturated,
and cats appear in 34 titles while dogs appear in just 1. So
the vehicle is the dog as the household's real backup alarm:
grounded, believable, and nearly untouched in the field.

Built to the published judge criteria, in order:
1. Plainly an excuse for sleeping through an alarm -- the dog
   "slept through it" and the speaker is late because of it.
2. Setup and payoff land fast: reliable 6:10 dog, then the
   final-clause twist that both of them are late for his walk.
3. Fresh and specific, no dead phone or broken alarm: the
   backup system that failed is curled at the speaker's feet.
4. Mutterable half asleep, with the believable detail of the
   dog asleep at the speaker's feet instead of waking them.
5. No wasted words: 135 of the 140 characters, one line.
"""

import os
import sys

ENTRY = (
    "Sorry, the dog wakes me at 6:10 sharp, alarm or not, "
    "but today he slept through it curled at my feet, "
    "so we are both late for his walk."
)

MAX_CHARS = 140


def validate(text):
    """Check the gate locally: 1-140 chars, one line, period."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    # Judge criteria 1, 3 and 4: keep the concrete 6:10, the
    # dog-as-backup-alarm vehicle, and the believable detail
    # of him curled at the speaker's feet. None of the
    # saturated field families (dream, snooze, cat, dead
    # phone, broken alarm) may creep back in.
    for marker in ("dog", "6:10", "alarm or not",
                   "slept through it", "curled at my feet"):
        if marker not in text:
            raise ValueError(f"entry is missing excuse detail: {marker}")
    for banned in ("dream", "snooze", "cat", "phone", "battery"):
        if banned in text.lower():
            raise ValueError(f"entry uses saturated material: {banned}")
    # Judge criteria 2 and 5: the punch stays in the final
    # clause -- speaker and dog are both late for his walk.
    if not text.endswith("so we are both late for his walk."):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
