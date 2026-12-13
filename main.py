#!/usr/bin/env python3
"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one Yelp-style review line to /output/entry.txt (or
$OUTPUT_DIR/entry.txt for local testing). Deterministic.

The crowded lanes in this field are the brief's own examples -
the 2 a.m. impulse buy, the unopened gym subscription, round-up
savings, being empty, being swiped - so the entry reviews the
owner the way a diner reviews a restaurant, using only evidence
a physical wallet would have. It was seated under his thigh for
six hours, it is billed monthly for a meditation app he naps
through, and it was tipped an expired coupon. Two stars open the
verdict, the seated-billed-tipped rhythm is the whole complaint
in one breath, and the closing clause renames the wallet as what
it has actually become: his itemized alibi.

Rivals considered and dropped:
- Cloud storage for 4,000 unopened screenshots, "I am not thin;
  I am itemized" - tight, but screenshots are phone evidence,
  not wallet evidence.
- A $48 label maker that labelled the wallet "miscellaneous" -
  specific and fresh, yet the filing-cabinet ending is softer
  than the alibi.
- A plant-identification app whose owner calls every leaf "the
  green one" - warm and concrete, but the sting lands on the
  owner, not on the spending.
- Earbuds bought to ignore the meditation app - a clean double
  charge, but any bank statement could tell that story.

The program validates the line against the gate before writing:
UTF-8 text, 1-199 characters, a single line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "★★☆☆☆ Seated under his thigh for six hours, billed $14 a "
    "month for a meditation app he naps through, and tipped an "
    "expired coupon: I'm not his wallet, I'm his itemized alibi."
)

GATE_MIN = 1
GATE_MAX = 199


def gate_problems(text):
    """Return a list of gate failures for text ([] means it passes)."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if text != text.strip():
        problems.append("entry has leading or trailing whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if "  " in text:
        problems.append("entry must not contain double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("entry contains control characters")
    # A Yelp review needs its star rating up front: exactly five
    # star glyphs (filled or empty), then a space, with at least
    # one filled star so the verdict reads at a glance.
    stars = text[:5]
    if len(stars) != 5 or any(ch not in "★☆" for ch in stars):
        problems.append("entry must open with a five-star rating")
    elif text[5:6] != " ":
        problems.append("star rating must be followed by a space")
    elif stars.count("★") == 0:
        problems.append("star rating must fill at least one star")
    return problems


def main():
    problems = gate_problems(ENTRY)
    if problems:
        for problem in problems:
            print("gate failure: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # A strict harness umask can leave entry.txt at 0600, which the
    # runner then cannot read (run_completes failure, 13 Dec 2026).
    os.chmod(path, 0o644)

    # Byte-exact read-back so a stray BOM or trailing newline
    # cannot hide behind text-mode translation.
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != ENTRY.encode("utf-8"):
        print("entry on disk differs from the chosen line",
              file=sys.stderr)
        return 1
    try:
        written = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        print("entry on disk is not valid UTF-8", file=sys.stderr)
        return 1
    problems = gate_problems(written)
    if problems:
        for problem in problems:
            print("gate failure on disk: %s" % problem,
                  file=sys.stderr)
        return 1

    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
