---
name: theory/g0_cycles/L230_w92_closing_price/evidence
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
updated: 2026-12-09T06:13:26Z
---

# theory/g0_cycles/L230_w92_closing_price/evidence

[[theory/g0_cycles/L230_w92_closing_price/_index|..]]

[[theory/g0_cycles/L230_w92_closing_price/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L230_w92_closing_price/evidence/main.py` (BITS = 500), then add `--bits 700` for the stability rerun; exit 0 = green. Exact rational interval
arithmetic throughout; order predicates raise on straddle.
