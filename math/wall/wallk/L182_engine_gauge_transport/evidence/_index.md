---
name: wall/wallk/L182_engine_gauge_transport/evidence
desc: |
  Machine evidence for L182: exhaustive gauge-on-tables checks at
  k = 2..7 both directions, whole-system nu-identification, exact
  functional transport at deterministic rational vectors, and a
  certified level-3 feasibility pair transported across the gauge.
  Quick ~0.1 s; full ~0.2 s.
tags: []
sources: []
created: 2026-07-23T22:01:42Z
updated: 2026-07-23T22:01:42Z
---

# wall/wallk/L182_engine_gauge_transport/evidence

[[wall/wallk/L182_engine_gauge_transport/_index|..]]

[[wall/wallk/L182_engine_gauge_transport/evidence/main.py|main.py]]: Deterministic
verifier (exit 0 = green; --quick ~0.1 s at k <= 5, full ~0.2 s at k <= 7):
exhaustive gauge-on-tables checks at both signs (involution, doubling, liveness
flip, determined-class negation, lift-trio indexing), whole-system
identification of the relabeled sign-(+1) constraint system with the sign-(-1)
system, exact functional transport with bit-identical Collatz-Wielandt values,
and a certified level-3 floor certificate transported across the gauge at rate
>= 1307498761/10^9.

***

The machine evidence; entry point main.py (exact arithmetic
throughout; runtimes documented in its docstring).
