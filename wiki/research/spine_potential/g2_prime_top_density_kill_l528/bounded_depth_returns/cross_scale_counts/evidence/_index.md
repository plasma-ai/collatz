---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence
title: "Exact evidence for cross-scale counts"
desc: |
  Complete CRT reconstruction through band 60, guarded translation queries,
  transport and rigidity witnesses, and fixed-source pd controls.
tags: []
sources: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# Exact evidence for cross-scale counts

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/main.py|main.py]]: ...

***

The [entry point](main.py) reconstructs the exact finite data used in
the [mathematical account](../_index.md). Run from the repository root:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/main.py
```

Expected runtime is under one minute with memory below 4 GiB and one numerical
thread. Python integers handle all histories, guards, CRT lifts, and pd tests;
exact fractions handle strip tests. Numpy signed int64 arrays hold only
differences of band integers with b<=60, so the arithmetic fits. No files are
written. Every failed obligation exits nonzero, including under `python -O`.

The required code in `util/cylinders.py` loads the adjacent retained
`affine_translation_energy/evidence/util/arithmetic.py` by its relative path.
That implementation generates full cylinders; no private paths or external
data are needed. Numpy is part of the repository evidence environment.

The exact inputs in [assets/finite_models.json](assets/finite_models.json)
retain the collision coordinates and complete histories, the listed fixed
sources and their selected values, the transported nonzero witness, and the
pd counterexamples. Expected tables were obtained by exact CRT construction;
the entry point regenerates them and replays the literal guards. A cached
table alone is not evidence.

## Checked scope

- All complete F_b and P_b for 3<=b<=60, every labelled difference and its
  multiplicity, factorial moments of orders two through four, and distinct-
  and separated-band collision counts. Residue buckets partition all pairs.
- The complete aligned pair totals and restricted second factorial counts
  through band 60 for j=ceil(b/5) and ceil(b/10), plus six prefix-weight
  models at b=18,22,40,46,54,60.
- Six selected-translation CRT queries, compared with independently assembled
  intersections of the complete marginal sets, with full residual guards.
- The four-history witness, 15 ternary-replenishment and 36 binary-release
  family members, four prescribed epoch cylinders, the affine-deposit
  counterexample, 11 pd-cut calibrations, four complete rooted finite orbits,
  three depth-four finite completions, and signed/quinary cycles and collisions.
- Both prefix transport constructions on six bands, all retained literal
  pairs, the surviving zero control, 510 nonempty P5 words of at most eight
  blocks, 85 literal displacement examples, four first-anchor source traces,
  and the shallow-pd fixed-point-strip counterexample with complete pd guards.

The proofs of the infinite conditional implications are mathematical arguments
on the claim pages. These finite computations do not prove any missing
little-o or uniform rooted estimate, do not establish P5 exclusion or L528,
and are author checks rather than independent verification. Bookkeeping
singleton controls and native short-history controls are explicitly distinct
from membership in the complete growing P5 windows.
