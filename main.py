#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — make.fun entry.

Writes one short seven-day desk-break plan for office workers to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The plan itself is a fixed string: deterministic by construction, no
input, no network, standard library only.
"""

import os
import sys

PLAN = (
    "Seven-Day Desk-Break Plan \u2014 5 min a day, no equipment, at your desk. "
    "Each day ends: far gaze 20s + 4 slow breaths (in 4, out 6). "
    "Move slowly; stop if it hurts.\n"
    "Day 1 \u2014 Neck (10:30): chin tucks x8, hold 3s; ear to each shoulder, hold 20s; "
    "shoulder rolls x10.\n"
    "Day 2 \u2014 Shoulders (11:00): arm circles x8 each way; cross-body stretch, "
    "hold 20s each side; blade squeezes x10, hold 3s.\n"
    "Day 3 \u2014 Eyes (14:00): 20-20-20: every 20 min, look 20 ft away 20s; "
    "slow blinks x10; palms over eyes 20s, no pressure; sit tall.\n"
    "Day 4 \u2014 Lower back (15:30): seated twist, hold 20s each side; knee lifts x8 "
    "each leg; arch and round back x6, slowly.\n"
    "Day 5 \u2014 Wrists & hands (10:30): wrist circles x10 each way; prayer stretch, "
    "hold 15s; finger spreads x5, hold 5s.\n"
    "Day 6 \u2014 Posture (11:30): sit tall, chin level; blade squeezes x10, hold 5s; "
    "chest opener, hands behind back, hold 20s.\n"
    "Day 7 \u2014 Full reset (16:00): neck turns x4 each way; shoulder rolls x10; "
    "twist 20s each side; stand, reach arms up, hold 10s."
)


def main() -> int:
    text = PLAN
    if not (1 <= len(text) <= 1000):
        print(f"plan is {len(text)} chars, outside the 1-1000 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("plan is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
