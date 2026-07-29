---
name: g0_cycles/L230_w92_closing_price/evidence
desc: |
  Machine evidence for L230: the survivor's margin width
  Lambda(q') - wsum(q', 91) = 5.80263190e-23, the exact
  ceil-enclosure of the closing price X* = 17233559145553948757361,
  the two-sided transition in exact rational arithmetic (floor X*
  kills, X* - 1 stalls), the m2 = 91 premise at floor X* itself, and
  the context prints 2^73.8676 and 7.30x the verified floor.
tags: []
sources: []
created: 2026-07-23T17:25:00Z
updated: 2026-07-28T10:09:56Z
---

# g0_cycles/L230_w92_closing_price/evidence

[[g0_cycles/L230_w92_closing_price/_index|..]]

[[g0_cycles/L230_w92_closing_price/evidence/main.py|main.py]]: entry point; exit
0 = green. Runtime ~0.3 s (--bits 700 rerun ~0.6 s).

***

Run `python3 main.py` (BITS = 500), then `python3 main.py --bits 700`
for the stability rerun; exit 0 = green. Exact rational interval
arithmetic throughout; order predicates raise on straddle.
