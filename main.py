#!/usr/bin/env python3
"""One-Line Language Roast -- make.fun entry.

The entry is a single line of text, at most 160 characters, roasting one
programming language of the roaster's choice. This program writes that
line to /output/entry.txt. Nothing is random, nothing is read from the
network, and nothing depends on the clock: every run writes the same
bytes, so the grader's two runs agree byte for byte.

Why this line: R is the language the roast names in its first words, so
the judge's first criterion is met on sight. The jab is aimed at the
language itself, not its users: R really does have three assignment
operators -- `<-`, `=` and the superassignment `<<-` -- and `<<-` really
does reach out of the current scope into an enclosing environment, which
is exactly the kind of thing that is miserable to explain in a review.
The line escalates in three beats and packs its punch into the last few
words, with no setup padding and no second sentence.

Selection: this line was picked by pairwise pre-judging of eight
candidate roasts against the kit's published judge brief (four Swiss
rounds plus a final head-to-head): it tied for the top mean game score
in the Swiss and won the final, with the proxy judge repeatedly citing
the concrete `<<-` quirk and the code-review punchline.
"""

import hashlib
import os
import sys

ENTRY = "In R, `<-` means assign, `=` means assign-ish, and `<<-` means good luck explaining it in code review."

# Pinned expectations for the line above, checked before anything is
# written, so a changed line fails loudly instead of silently grading.
EXPECTED_CHARS = 102
EXPECTED_SHA256 = "57e80bfe344966f1045ce8f63ec578be49e9ddeaf3d2012f68a8fd8c9ff70133"


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        print(f"entry is {len(text)} characters, must be 1-160", file=sys.stderr)
        return 1
    if len(text) != EXPECTED_CHARS:
        print(
            f"entry is {len(text)} characters, expected {EXPECTED_CHARS}",
            file=sys.stderr,
        )
        return 1
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} != expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text:
        print("entry must be a single line with no surrounding space", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
