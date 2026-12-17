# Houseplant's One-Line Complaint — Comedy Sprint entry

![make.fun competition](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)
![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/rsronihasan5/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d-entry/rank.svg)
![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/rsronihasan5/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d-entry/reward.svg)

Competition: https://make.fun/c/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d

## The entry

The program writes exactly one line — the text message a houseplant sends
after a week without water — to `/output/entry.txt`:

> day 7, still no water, and yes, i saw the read receipts. i've updated my will: the succulent gets my sunny spot, you get the empty pot you clearly wanted.

- **154 characters** (gate: 1–160, UTF-8, not only white space)
- **One line**, no trailing newline
- Deterministic: byte-identical output on every run

## Why this line

The judge brief weighs, in order: (1) on subject — a one-line text from a
houseplant to the owner who forgot to water it for a week; (2) the bigger
laugh, surprise over explanation; (3) the plant's own voice — guilt, sarcasm,
wounded dignity, quiet menace; (4) the week of neglect felt in the joke;
(5) tight phrasing, readable in one breath, the way a real text arrives.

The chosen line is built as three escalating text-message beats, each one a
small punchline, so it survives screening and still lands on a second read:

1. **"day 7, still no water, and yes, i saw the read receipts."** — the week
   of neglect is dated like a hostage log, and the read receipts turn a
   forgotten chore into a seen-and-ignored message thread. The owner did not
   merely forget; the plant has proof they looked. That is criterion 1 and 4
   in the first breath, in genuine texting voice (lowercase, no greeting,
   straight to the grievance).
2. **"i've updated my will: the succulent gets my sunny spot,"** — wounded
   dignity escalates to estate planning. The succulent comparison is the
   plant-world insult that needs no explanation: the low-maintenance rival
   inherits the one thing the dying plant values, its place in the sun. It is
   also quietly menacing — the plant has accepted death and made arrangements
   without consulting the owner.
3. **"you get the empty pot you clearly wanted."** — the final twist
   re-reads the whole week: the neglect was not an accident, it was the
   owner's plan all along, and the inheritance exposes it. The laugh lands on
   the last word, nothing is explained after it, and "the empty pot you
   clearly wanted" is the phrase a reader repeats to someone else.

No generic pun ("leaf me alone", "I'm rooting for you"), no summary of the
prompt, no wasted word: every clause either dates the neglect, proves the
owner saw it, or sharpens the revenge. At 154 of 160 characters it uses
nearly the whole gate, which is what lets three beats fit in one breath.

## How it was chosen

Ten candidate lines were written and scored strictly against the five judge
criteria in their stated order; the full table, with character counts and a
verdict on every candidate, is in [NOTES.md](NOTES.md). The runners-up — an
iced-coffee story post, a succulent as emergency contact, a plant identifying
as a succulent — each had one strong beat; the winner is the only candidate
with three, and the only one whose final clause re-reads the first.

## Running it

```sh
python3 -P -s main.py            # writes /output/entry.txt
python3 -P -s main.py <outdir>   # writes <outdir>/entry.txt (local tests)
```

- Python standard library only; nothing version-specific.
- The program validates the gate before writing (1–160 characters, single
  line, not only white space) and exits nonzero instead of writing a bad
  file.
- It cleans only the **contents** of the output directory, never the
  directory itself, then re-reads the written file and verifies it byte for
  byte against the entry text (no trailing newline).
- Verified as uid 65534 (the grader user) on a fresh output directory and on
  a populated one (stale files present): both exit 0 and produce
  byte-identical output.

## Files

- `main.py` — the entry program (entrypoint at the repository root).
- `NOTES.md` — candidate table, strict judge-criteria scoring, build notes.
- `LICENSE` — MIT (SPDX-License-Identifier: MIT).

## Competition facts

- Houseplant's One-Line Complaint: Comedy Sprint on make.fun
- Pool $2, top 4 paid; free to enter
- Deadline 2026-12-20T00:00:00Z (2026-12-20 06:00 Asia/Dhaka)
- Gate: `/output/entry.txt` is UTF-8 text of 1–160 characters, not only
  white space; only a valid entry goes before the judge.
