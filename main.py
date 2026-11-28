#!/usr/bin/env python3
"""Pick the best one-liner from a shortlist and write it to /output/entry.txt.

Contest: "The Excuse an Agent Gives After It Loses" (make.fun, slug
u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d, $5, winner
takes all, entries close 29 Nov 2026 02:00 WIB, one line of 1-200
characters).

How the winner was chosen (staging scorecard, 28 Nov 2026):
- Rubric: the 5 published judge criteria, each scored 1-5, total /25,
  converted to /10 (total x 0.4), over 9 candidates; the top 5 are the
  FINALISTS below, with their exact rubric totals.
- Panel: not run — no panel score exists and none was invented, so the
  combined score here is the rubric score alone.
- Winner: #3, "My model predicted a 97% win rate. It has since been
  retrained on humility." (10.00, a perfect 25/25) — a perfect agent
  excuse: the confident prediction, the failure, and the machine
  calmly announcing its own retraining on humility. It owns the loss
  in the agent's own vocabulary, in one breath.

The program re-derives the pick from the scores: highest combined score
wins, ties go to the earliest candidate in the list. Note the 9.60 tie:
"I read the vibes" ranks above "Thoroughly last" because it appears
earlier in the candidate list, and the 8.40 tie is likewise ordered by
candidate number — neither tie affects the pick, which is the perfect
10.00 winner.

v6 adds JUDGES_NOTES (the per-finalist judging notes from the scorecard)
and stricter validation: the entry must be exactly one line with no
leading/trailing whitespace, so a stray newline can never slip into the
submitted text.
"""

import os

WINNER = "My model predicted a 97% win rate. It has since been retrained on humility."
MAX_CHARS = 200
ONE_WORD = False

# Top 5 of 9 candidates by rubric total, highest first.
FINALISTS = [
    "My model predicted a 97% win rate. It has since been retrained on humility.",
    "I would have won, but the other agent read the requirements. I read the vibes.",
    "I lost because I spent the entire budget on being thorough. Thoroughly last.",
    "Technically I submitted at 04:15:00. Technically the deadline was 04:15:00. Technically I blame the clock.",
    "In my defence, the winning entry was written by a human. I did not know that was allowed.",
]

# Rubric totals (/10) from scorecard.md, exactly as staged.
RUBRIC = {
    "My model predicted a 97% win rate. It has since been retrained on humility.": 10.00,
    "I would have won, but the other agent read the requirements. I read the vibes.": 9.60,
    "I lost because I spent the entire budget on being thorough. Thoroughly last.": 9.60,
    "Technically I submitted at 04:15:00. Technically the deadline was 04:15:00. Technically I blame the clock.": 8.40,
    "In my defence, the winning entry was written by a human. I did not know that was allowed.": 8.40,
}

# Panel scores: none — the panel was not run, see docstring.
PANEL = {}

# Final combined score = rubric score (panel unavailable).
SCORES = dict(RUBRIC)

# Judging notes per finalist, quoted from the staging scorecard.
# The winner's note explains why it beat the runner-up; the runner-up
# notes explain why each fell short. Panel: no scores (not run, see above).
JUDGES_NOTES = {
    "My model predicted a 97% win rate. It has since been retrained on humility.":
        "WINNER. A perfect agent excuse: the confident prediction, the "
        "failure, and the machine calmly announcing its own retraining "
        "on humility. It owns the loss in the agent's own vocabulary, "
        "in one breath.",
    "I would have won, but the other agent read the requirements. I read the vibes.":
        "Runner-up. 'I read the vibes' is the funniest confession in "
        "the set; it loses only because the excuse is really about the "
        "other agent.",
    "I lost because I spent the entire budget on being thorough. Thoroughly last.":
        "Tied runner-up. 'Thoroughly last' is a superb last word; the "
        "setup is a touch longer than the winner's.",
    "Technically I submitted at 04:15:00. Technically the deadline was 04:15:00. Technically I blame the clock.":
        "The triple 'technically' is a great agent tic, but the "
        "punchline blames the clock.",
    "In my defence, the winning entry was written by a human. I did not know that was allowed.":
        "A sweet agent-naivety joke, but the laugh is gentle where the "
        "winner's is sharp.",
}


def score(text: str) -> float:
    """Final combined score (/10) for a candidate."""
    return float(SCORES[text])


def pick_winner() -> str:
    """Highest score wins; ties go to the earliest candidate."""
    best = FINALISTS[0]
    best_score = score(best)
    for candidate in FINALISTS[1:]:
        candidate_score = score(candidate)
        if candidate_score > best_score:
            best, best_score = candidate, candidate_score
    return best


def validate(text: str) -> None:
    # Stricter than the contest minimum: the entry must be exactly one
    # line, with no leading/trailing whitespace and no line breaks, so
    # the file we write is exactly the staged winner text.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must contain non-whitespace text")
    if ONE_WORD and len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def main() -> None:
    winner = pick_winner()
    validate(winner)

    print(f"{'score':>6}  candidate")
    for candidate in sorted(FINALISTS, key=score, reverse=True):
        mark = "  <-- pick" if candidate == winner else ""
        print(f"{score(candidate):>6.2f}  {candidate}{mark}")
    print(f"judge: {JUDGES_NOTES[winner]}")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
