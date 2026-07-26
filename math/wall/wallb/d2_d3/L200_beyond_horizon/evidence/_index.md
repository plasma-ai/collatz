---
name: wall/wallb/d2_d3/L200_beyond_horizon/evidence
desc: |
  Machine evidence for L200: exhaustive word pinning at B = 8 (pins
  stop exactly at the class bit budget), a fresh bijection instance
  at (k, d) = (8, 5), the c = 2 window exceeding the full bit budget
  to n = 64, the committed three-member exhibit with first
  divergence at position 31 exactly, and a seeded random-class probe
  mod 2^40. Exact arithmetic; quick = full, < 1 s.
tags: []
sources: []
created: 2026-07-24T03:20:41Z
updated: 2026-07-24T03:20:41Z
---

# wall/wallb/d2_d3/L200_beyond_horizon/evidence

[[wall/wallb/d2_d3/L200_beyond_horizon/_index|..]]

[[wall/wallb/d2_d3/L200_beyond_horizon/evidence/main.py|main.py]]:
Exact-arithmetic verifier (6 checks, exit 0 = green, --quick = full,
well under a second): exhaustive word pinning at B = 8 (a class mod
2^B pins exactly B letters and the two lifts diverge at position B),
a fresh (k, d) = (8, 5) bijection instance with all 2^13 pairs
distinct, the c = 2 window k0 = 2n - 2 exceeding the full bit budget
at sampled scales to n = 64, the committed three-member exhibit mod
2^30 first diverging at position 31 exactly, and a seeded
random-class pinning probe mod 2^40.

***

Runtimes measured on the committed driver: 0.08 s, quick and full
identical (6 checks). Exit 0 = green; exact arithmetic throughout.
