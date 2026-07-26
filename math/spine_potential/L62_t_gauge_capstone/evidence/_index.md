---
name: spine_potential/L62_t_gauge_capstone/evidence
desc: |
  Machine evidence for L62: the Lemma A sweep with shadow
  realization, exact case-ii window data on both recharge-cycle
  words, case-i give-back silence, the distance-family member kill,
  the CRT planting facts behind Lemma B', the scattered-rule
  reachability witness, the density-window integer equivalence, the
  tiling-bound repair witness, and mutation falsifiability legs.
tags: []
sources: []
created: 2026-07-23T13:20:00Z
updated: 2026-07-25T00:56:51Z
---

# spine_potential/L62_t_gauge_capstone/evidence

[[spine_potential/L62_t_gauge_capstone/_index|..]]

[[spine_potential/L62_t_gauge_capstone/evidence/main.py|main.py]]: Eleven legs,
exact integer/Fraction arithmetic, deterministic; `--quick` (~0.1 s) narrows the
Lemma A sweep to mod 2^4, full mode (no flag, ~0.1 s) sweeps mod 2^6 and probes
deeper shadows; exit 0 iff all checks pass.

***

The legs mirror the proof's load-bearing steps one for one: Lemma A
and the cylinder machinery (leg 1), word/periodic-point consistency
(leg 2), the two dichotomy cases with realized witnesses (legs 3-6),
Lemma B''s planting facts (leg 7), the residual-gap reachability
witness (leg 8), the density window (leg 9), the repaired tiling
bound (leg 10), and mutation falsifiability (leg 11).
