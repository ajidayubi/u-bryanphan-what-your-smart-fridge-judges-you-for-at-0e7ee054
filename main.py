#!/usr/bin/env python3
"""Write the fridge's one group-chat line to /output/entry.txt.

The line is built for the published judge brief, in its order:
premise first (fourth opening, 2 AM, said in the opening words),
then the relatable 2 AM detail (the cold glow, staring at the
cheese in a silent negotiation), and the punchline held to the
final words: after three silent rounds, the cheese's answer is
still cheese. One sentence, clean English, well inside the
180-character gate.
"""
import os

LINE = (
    "Fourth opening at 2 AM: in my cold glow, the cheese has "
    "heard this silent negotiation three times — its answer "
    "is still cheese."
)


def main():
    # Gate guard: 1 to 180 characters, never only whitespace.
    assert 1 <= len(LINE) <= 180 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
