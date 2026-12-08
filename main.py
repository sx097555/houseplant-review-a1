#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun bounty entry.

Writes the plant's single-line performance review of its owner to
/output/entry.txt (and prints it). Pure standard library.

Candidates (judged on plant voice first, then comic timing, originality,
word economy; all <= 199 chars, honest about watering, light, neglect):

A (187 chars): "Performance review, Q4: you watered me twice, moved me three
times for 'better light,' and still call the brown tips 'character.'
Verdict: enthusiastic, unreliable, loved anyway — barely."
  - Plant voice: decent (formal review format), but the format does the
    joking, not the plant. Light covered, watering covered.
  - Timing: the "loved anyway — barely" tail is sweet but soft; no real punch.
  - Originality: "brown tips = character" is a familiar houseplant joke.

B (193 chars) — WINNER: "Day 41 without water, shoved behind the curtain
for 'indirect light.' I survive on humidity, spite, and steam from your
2 a.m. instant noodles. Stop calling me 'low-maintenance.' I'm a hostage."
  - Revision note: "parked" -> "shoved" — the plant was not placed, it was
    discarded; one word, sharper neglect, same length.
  - Plant voice: strongest — first-person, resentful, specific.
  - Timing: three escalating survival sources, then the "hostage" punchline.
  - Originality: "steam from your 2 a.m. instant noodles" is a concrete,
    surprising detail no other entry will have; "Day 41" grounds it.
  - Covers all three: watering (Day 41), light (curtain / indirect light),
    neglect (parked, forgotten, mislabelled low-maintenance).
  - Word economy: 193 chars / 31 words, no filler.

C (172 chars): "You named me Fern, forgot me by Tuesday, and now Google
'why is my plant crispy' at 1 a.m. like that counts as care. Rating: two
stars — one for the window, one for trying."
  - Plant voice: weaker — mostly accusing "you", the plant barely speaks.
  - Timing: "two stars" closer is cute, but the middle sags.
  - Originality: googling "why is my plant crispy" is a well-worn trope.
  - Word economy: fewest chars but most words (35) — wordier per idea.

Verdict: B wins on every weighted criterion. A is the runner-up.
"""

import os

ENTRY = (
    "Day 41 without water, shoved behind the curtain for 'indirect light.' "
    "I survive on humidity, spite, and steam from your 2 a.m. instant noodles. "
    "Stop calling me 'low-maintenance.' I'm a hostage."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars, must be <= 199"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
