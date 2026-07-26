---
name: wall/adelic/L220_anti_collision_place_two/evidence
desc: |
  Machine evidence for L220: Theorem AC on all pairs of the strata
  (9, 4), (10, 6), (12, 7) plus seeded A = 200 swap pairs, with
  per-stratum injectivity mod 2^A and the exact second-moment
  identity; the W1_2 corollary on seeded samples; and the exhaustive
  (24, 15) census against [1, 4095] reproducing the corrected
  run-strata table, the geometric-null figures, and the 330 = 330
  bijection cross-check. Quick ~0.1 s, full ~2 s.
tags: []
sources: []
created: 2026-07-23T22:25:32Z
updated: 2026-07-23T22:25:32Z
---

# wall/adelic/L220_anti_collision_place_two/evidence

[[wall/adelic/L220_anti_collision_place_two/_index|..]]

[[wall/adelic/L220_anti_collision_place_two/evidence/main.py|main.py]]:
Exact-integer verifier (exit 0 = green, ~0.1 s --quick, ~2 s full):
Theorem AC on all pairs of the strata (9, 4), (10, 6), (12, 7) plus
seeded A = 200 swap pairs (v2 of C-differences = the word split index),
per-stratum injectivity mod 2^A with the exact second-moment identity
sum f^2 = N, the W1_2 scope corollary on seeded (V, n, d) samples, and
the exhaustive (24, 15) census of all 1,307,504 words against [1, 4095]
reproducing the corrected run-strata table, the geometric-null figures,
and the 330 = 330 bijection cross-check. No floats.

***

***

Run `python3 main.py` (full) or `python3 main.py --quick`. Exact
integer arithmetic only; deterministic; exit 0 = green. Measured
runtimes: ~0.1 s quick, ~1.9 s full (the exhaustive 1,307,504-word
census).
