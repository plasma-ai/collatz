---
name: theory/wall/adelic/L220_anti_collision_place_two/evidence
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
updated: 2026-12-04T02:12:50Z
---

# theory/wall/adelic/L220_anti_collision_place_two/evidence

[[theory/wall/adelic/L220_anti_collision_place_two/_index|..]]

[[theory/wall/adelic/L220_anti_collision_place_two/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python wiki/theory/wall/adelic/L220_anti_collision_place_two/evidence/main.py` (full) or
`uv run --no-sync python wiki/theory/wall/adelic/L220_anti_collision_place_two/evidence/main.py --quick`. Exact
integer arithmetic only; deterministic; exit 0 = green. Measured
runtimes: ~0.1 s quick, ~1.9 s full (the exhaustive 1,307,504-word
census).
