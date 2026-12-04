---
name: theory/g0_cycles/L371_t_equals_f/evidence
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
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L371_t_equals_f/evidence

[[theory/g0_cycles/L371_t_equals_f/_index|..]]

[[theory/g0_cycles/L371_t_equals_f/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/g0_cycles/L371_t_equals_f/evidence/main.py --quick` for the fast pass (177 checks, ~0.2 s) or
`uv run --no-sync python wiki/theory/g0_cycles/L371_t_equals_f/evidence/main.py` for the full run (the K <= 10^5 reduced sweep, the
K <= 60 all-A reduction audit, and the two exhaustive determinant-prime
sweeps to 2e7; a few minutes). Exact integer and Fraction arithmetic
throughout; the window parameters and corner constants are certified by
exact rational log enclosures, never floating point.
