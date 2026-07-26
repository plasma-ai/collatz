---
name: g0_cycles/L371_t_equals_f/evidence
desc: |
  Machine evidence for L371, exact arithmetic throughout: the
  identity grid both signs, exhaustive spectrum/seal/graded-floor
  enumerations, realized-cycle gates, the strip classification
  (enumeration, A-audit, reduced sweep, exact L328 crossover), the
  corner/spine/q45 ledger certificates from scratch, window
  parameters and corner constants by exact rational log enclosures,
  and the closed-slice mechanism at small cells.
tags: []
sources: []
created: 2026-07-23T17:54:42Z
updated: 2026-07-23T17:54:42Z
---

# g0_cycles/L371_t_equals_f/evidence

[[g0_cycles/L371_t_equals_f/_index|..]]

[[g0_cycles/L371_t_equals_f/evidence/main.py|main.py]]: entry point; exit
0 = green. Runtime ~0.2 s with --quick, a few minutes full.

***

Run `python3 main.py --quick` for the fast pass (177 checks, ~0.2 s) or
`python3 main.py` for the full run (the K <= 10^5 reduced sweep, the
K <= 60 all-A reduction audit, and the two exhaustive determinant-prime
sweeps to 2e7; a few minutes). Exact integer and Fraction arithmetic
throughout; the window parameters and corner constants are certified by
exact rational log enclosures, never floating point.
