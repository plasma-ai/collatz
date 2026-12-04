---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/evidence
desc: |
  Reconstruct actual source operations and finite controls without an asymptotic inference.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/evidence/grid_checks.py|grid_checks.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/evidence/main.py
```

The deterministic entry point uses Python integers and rational numbers and
the existing python-flint dependency. Full runtime is several minutes.
All obligations use `Checker`; a failure exits nonzero even with `python -O`.
Floating logarithms are descriptive output; retained paid saving inequalities
are checked by integer powers and exact rational comparisons.
Defect-bank residues use exact backward Horner evaluation, checked against
direct inverse-power sums on nine precisions for each of the three tapes.

The default reconstructs:

- the full seed-27 prefix, 432 guarded shears, exact evaluation-factor
  division, and plus-three, minus-three and plus-five cyclic controls;
- positive seeds 7, 27, 837799 at degrees 20, 32, 48;
- all 7371 finite-field truncations at $(D,L)=(2,4),(3,6),(4,8)$;
- prime-three characters and the bounded-coefficient control at every
  degree 4 through 80, including the seed-26219 odd-pivot counterexample;
- all adjacent degrees 8 through 80 for the four-phase original-source
  construction, both plain and preconditioned, and 8 through 48 for
  the complete seed-27 prefix, with source lifts and both inverse norms;
- full graph, cofactor and Hermite constructions at degrees 20, 32, 48,
  80, 128, and degree-basis inclusion indices at 32, 48, 80 for the
  one-phase, four-phase and persistent sources;
- cumulative-source and contact-update comparisons, and the actual
  six-row source pencil with its full coefficient transformations;
- decimated determinants at phases 3, 4, 5 and orders 4, 8, 12, 16, 20;
  explicit moment pairs at orders 8, 12, 16, 20, 24, 32, 48, 64, 96, 128;
  and pole/block products at phases 1, 4 and orders 2, 4, 8, 12;
- the exact confluent-divisor counterexample, functional transport and
  fixed-seed tests, monic covariance including multiplier five, all eight
  weighted two-point examples, six smaller-image comparisons, and
  all ten retained persistent-defect image comparisons and their diagonal
  counterparts, plus the logical-scope counterexamples.

`--quick` retains the controls but reduces source and image ranges, stops
degree updates at 20, and omits finite-field length eight. It prints its
reduced scope. Generated rows and exact transformations go only to ignored
`output/`. They are reconstructed on each run; cached success is not evidence.

The polynomial-image translation fixture is explained in
[assets](assets/README.md). The main entry point also reconstructs every
uniform, altered-step, shifted and offset grid in `assets/grid_cases.json`,
and the twelve finite-field confluence cases in the scalar notes. It does not claim to
independently reconstruct every minor of the supplied pencil-image fixture
or an unlisted diagnostic grid.

No computation proves a cofinal bound, a shortestness claim, an arbitrary-H1
supplier, or an ordinary integer realization of an infinite formal ramp.
The proofs of L3297 and L3298 are mathematical arguments on their claim pages.

`util/README.md` describes the files in `util/`.
