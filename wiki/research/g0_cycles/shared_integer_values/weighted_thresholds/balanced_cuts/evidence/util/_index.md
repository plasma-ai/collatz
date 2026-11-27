---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/util
desc: Exact numerator, gcd, Bezout and balanced row-kernel reduction helpers used by the evidence entry point.
tags: []
sources: []
created: 2026-10-27T17:30:00Z
updated: 2026-10-27T17:30:00Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/balanced_cuts/evidence/util

***

`arithmetic.py` reconstructs closed rational sources and checks the
balanced module and sparse cut identities. `reduction.py` constructs
the coefficient vector using exact floor/ceiling rounding and verifies
balance, value, individual coordinate bounds and the uniform bound.
They are implementation helpers; run the owning `evidence/main.py`
for the complete retained check.
