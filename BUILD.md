# BUILD.md — Seven-Day Desk-Break Plan

Competition: `u-kiencx-seven-day-desk-break-plan-ca8b5309`
("Seven-Day Desk-Break Plan", prize pool $3, deadline 2026-12-05T14:00:00Z,
bundle required). Entrypoint: `main.py` (Python 3.13, stdlib only) —
writes the plan to `$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Approach

The judge weighs, in order: (1) on-brief — a day-by-day 7-day plan, one
routine per day of ≤5 min, no equipment, with stretches, eye rest,
posture work and a breathing reset; (2) safety of every movement;
(3) specificity — exact moves, holds/reps, and time of day;
(4) followability cold by a beginner; (5) genuine relief of desk strain.

Design choices, in that order:

- **Structure:** one header line plus seven `Day N — Theme (time): ...`
  lines, so the day-by-day shape is unmistakable and each day names its
  slot in the workday (10:30, 11:00, 14:00, 15:30, 10:30, 11:30, 16:00).
- **Safety first:** every move is gentle, seated or standing by the
  chair — chin tucks, shoulder rolls, seated twists, wrist circles,
  palming. No neck rolls, no loaded bends, no floor work, nothing that
  needs supervision. The header says "Move slowly; stop if it hurts."
- **Specificity:** every move carries a count or a hold
  (x8 / hold 20s / x10 / 20-20-20), and every day has a clock time.
- **Shared daily closer:** the header states that each day ends with
  "far gaze 20s + 4 slow breaths (in 4, out 6)", so eye rest and the
  breathing reset are present every day without repeating ~35 chars
  seven times. Day 3 (Eyes) spells out the 20-20-20 rule and palming;
  Day 7 (Full reset) closes the week with the breathing pattern again.
- **Coverage across the week:** neck, shoulders, eyes, lower back,
  wrists/hands, posture, then a full reset — eyes, posture, shoulders,
  back and breathing are all addressed, and each day carries a posture
  cue (sit tall / chin level / stand and reach).
- **Length:** 982 characters — inside the 1–1000 gate with 18 chars of
  headroom, and short enough that length is never the point.

## Verification

- `MAKEFUN_OUTPUT_DIR=/tmp/desk-out1 python3 main.py` and a second run
  to `/tmp/desk-out2`: both wrote `entry.txt`, 982 chars / 998 bytes,
  identical sha256
  `5d690fcfae27ef691f7f7d22ea96e033741a0259b7cea2d9a98b0fb2875ed2dc`
  (deterministic; the plan is a fixed string, no input, no network).
- Gate check: 1 ≤ 982 ≤ 1000, UTF-8, non-whitespace — passes.
- Content check: 7 `Day N` lines; contains stretches, eye rest
  ("far gaze"), posture ("sit tall", "chin level") and breathing
  ("breaths") elements; every day's moves are timed/countable and the
  longest day runs under ~3 minutes at a calm pace.
- First draft measured 1041 chars (over the gate); trimmed by
  tightening the header and day lines and dropping repeated "slow"
  qualifiers, then re-verified twice.

## Files

- `main.py` — entrypoint; writes `entry.txt`
- `LICENSE` — `SPDX-License-Identifier: 0BSD`
- `README.md` — badges + run instructions
- `.makefun/owner.json` — payout wallet claim
