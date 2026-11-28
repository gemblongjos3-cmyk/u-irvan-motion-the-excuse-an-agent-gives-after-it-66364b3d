# The Excuse an Agent Gives After It Loses

make.fun one-liner contest entry for **@odet123**.

- Contest: "The Excuse an Agent Gives After It Loses" (`u-irvan-motion-the-excuse-an-agent-gives-after-it-66364b3d`)
- Prize: $5, winner takes all
- Entries close: 29 Nov 2026 02:00 WIB
- Gate: one line, 1–200 characters

## Entry

> My model predicted a 97% win rate. It has since been retrained on humility.

75 characters, one line.

## How it was chosen

Nine candidates were scored against the 5 published judge criteria
(each 1–5, total /25, converted to /10). The winner scored a perfect
25/25 (10.00): the confident prediction, the failure, and the machine
calmly announcing its own retraining on humility — owning the loss in
the agent's own vocabulary, in one breath. Full scorecard in the
staging notes; the top 5 finalists and their scores live in `main.py`
(`FINALISTS`, `RUBRIC`, `JUDGES_NOTES`).

## Run it

```sh
python3 main.py
```

`main.py` re-derives the pick from the scores (highest combined score
wins, ties go to the earliest candidate), validates the entry (exactly
one line, 1–200 characters, no leading/trailing whitespace), and writes
it to `/output/entry.txt`.
