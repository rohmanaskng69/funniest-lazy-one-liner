#!/usr/bin/env python3
"""The funniest lazy one-liner — make.fun bounty entry.

Writes one joke about being lazy to /output/entry.txt for the sealed
gate scorer, and prints it to stdout.

The line: my fitness tracker thinks I'm dead — I told it I'm just
conserving battery.

Why it works: the setup is a device reporting a fact (the tracker
thinks I'm dead), which sounds alarming until the reply reveals the
speaker did nothing at all. "Conserving battery" does double duty:
it is what a gadget does when it idles, and it is the laziest
possible excuse for a human — I am not dead, I am saving energy on
purpose. The deadpan reply treats extreme inactivity as a deliberate
energy-saving strategy, so the laziness is the punchline, not the
premise. The punch word is "battery", the last word, and nothing
follows it to dilute the laugh.

The assumption it breaks is that a fitness tracker measures effort.
Here it measures the absence of effort so completely that zero
movement reads as death — and the speaker is proud of the reading
rather than alarmed by it.

Craft notes: 14 variants were generated from different angles
(misdirection, literalism, observational detail, register clash,
understatement), 5 cliche takes were banned first ("I'll do it
tomorrow", "my bed is my happy place", "I put the 'pro' in
procrastination", sloth spirit animal, "exercise? I thought you said
extra fries"), and the champion was duel-tested by fresh judges in
both label orders: it beat the alarm line in both orders (margins
2 and 2) and tied the gym line (won the swapped order by 2, lost
the first by 1).

The text is a fixed constant: no randomness, no clock, no network,
no input files. Every run writes and prints exactly the same line,
so the sealed gate scorer and the pairwise judge always see
identical bytes.
"""

from pathlib import Path

# The entry: one line, plain UTF-8, 75 characters, one terminal period.
LINE = (
    "My fitness tracker thinks I'm dead — I told it I'm just "
    "conserving battery."
)

ENTRY_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the line, no trailing newline, so the file holds
    # the same characters the gate counts. The em dash is a single
    # Unicode character and counts toward the 200-character cap.
    ENTRY_PATH.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
