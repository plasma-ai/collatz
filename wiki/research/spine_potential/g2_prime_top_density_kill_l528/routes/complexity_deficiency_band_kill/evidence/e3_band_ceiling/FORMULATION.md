---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling/FORMULATION
title: Greedy-band cubic-complexity leg
desc: |
  Formulation of the owed lane A lemma — for every fixed c > 0 the
  gap-one greedy word has parity-factor complexity O_c(N^3) — with
  the proof outline (ceiling normal form, circular-order cell count,
  phase words) and the exact driver's calibration scope: the c = 2
  member through 24,000 blocks, pinned factor counts, six rational
  targets, and a firing reverse-greedy mutation.
tags: []
sources: []
created: 2026-07-31T03:37:04Z
updated: 2026-07-31T03:37:04Z
---

# Greedy-band cubic-complexity leg

***

The proof target is the exact owed lane A lemma: for every fixed
`c > 0`, the gap-one depth-`{1,2}` greedy word tracking
`rho_j = c log2(j+2) + O(1)` has parity-factor complexity `O_c(N^3)`.

`band_complexity_proof.md` gives an elementary proof by:

1. converting the greedy counter exactly to first differences of
   `ceil(a x + b log(x+2))`;
2. bounding changes in the circular order of `n+1` thresholds by
   `O_c(n^2)`; and
3. multiplying by at most `n+1` phase words per order cell.

The exact driver reproduces the `c = 2` corpus member without importing
its generator, verifies the ceiling-normal-form bracket at every index
through 24,000 blocks by integer power comparisons, reproduces the
pinned factor counts `p(8), p(16), p(24), p(32) = 9, 26, 56, 91`, and
fires a reverse-greedy mutation (the control must fail at its first
post-prefix decision or the run exits 1). It also checks the same
normal form on six rational targets from `c = 1/2` through `c = 2`,
3,000 blocks each. These finite calibrations do not replace the
all-real-`c` proof.

Re-run (writes `output/` beside itself; exit 0 = green):

```sh
python3 band_complexity_probe.py
```
