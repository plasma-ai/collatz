---
name: models_computation/L492_survival_spectral_gap/evidence
desc: |
  Machine evidence for L492: the three anchor integer inequalities
  with the gap integer printed, the separation certificate by integer
  cross-multiplication, c5 recomputed through the full L493 pipeline,
  per-level bounds c5 2^k <= N5(k) <= 2^k and N3(k)^65 <= R^k on the
  whole computed range with an independent cross-check DP, exact test
  vectors, and two mutation legs. Exact integer and Fraction
  arithmetic; quick ~0.1 s, full ~0.5 s.
tags: []
sources: []
created: 2026-07-23T16:43:53Z
updated: 2026-07-23T16:43:53Z
---

# models_computation/L492_survival_spectral_gap/evidence

[[models_computation/L492_survival_spectral_gap/_index|..]]

[[models_computation/L492_survival_spectral_gap/evidence/main.py|main.py]]:
Six exact-integer legs: the anchor inequalities, the 65th-power
separation by direct cross-multiplication, c5 recomputed through the
full L493 pipeline, the per-level bounds c5 2^k <= N5(k) <= 2^k and
N3(k)^65 <= R^k at every k <= 600, test vectors, and two mutation
controls.

***

`main.py` (exact integer and Fraction arithmetic, deterministic,
exit 0 = green; `--quick` ~0.1 s, full ~0.5 s) checks, in order: the
anchor inequalities 3^41 < 2^65, 2^30 < 5^13, and 65^65 <
2^65 24^24 41^41 with the gap integer printed in full; the
separation 2^65 24^24 41^41 6500^65 > 65^65 6721^65; c5 through the
full L493 pipeline including its gate; the per-level bounds at every
computed k with N3/N5 cross-checked against an independent
ones-count DP; exact test vectors at k in {10, 20, 30, 40}; and two
mutations (a 4-percent separation threshold must fail; a
swapped-matrix DP must be detected).
