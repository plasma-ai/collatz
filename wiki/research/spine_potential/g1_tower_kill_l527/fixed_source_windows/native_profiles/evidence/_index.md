---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/evidence
desc: |
  Exact native replay of separate clock profiles, complete grouped
  carries and 26 primitive source-form witnesses at fixed sources.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:02:34Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/evidence

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/evidence/main.py|main.py]]: ...

***

The owner is the [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/_index|native-profile account]].
Run the full replay from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/fixed_source_windows/native_profiles/evidence/main.py
```

It requires only the Python standard library and the repository
`tools.Checker` harness, normally finishes within one minute, and has
no reduced default range. Every failed check exits nonzero, including
under `python -O`. No lattice reduction is performed during replay.
All decisive comparisons use integers or exact fractions.

`assets/profile_vectors.json` holds 26 coefficient vectors selected by
congruence saturation and weighted lattice reduction. Five grammars
use m=3r,n=2r at r=2,4,8,12, with one reconstructed 62-row positive
source per grammar. The square-depth grammar uses m=3r and m=5r,
n=2r, at r=2,4,8, with the same reconstructed 58-row source at
both widths. Inputs retain the full coefficient vector, source range,
head, claimed precision, complete cleared pair, entire common content,
ternary phase and integer gain bound. The checker derives the scales
and all original coefficient conditions from the grammar and replays
every native step, endpoint and complete carry residual.

`assets/alternating_gaps.json` holds the one 1660-bit positive source,
all 42 complete native rows and ten four-row grouped carries. Direct
forward execution checks the convexity counterexample and exact
composition of the forty grouped original rows. Separate checks
replay the complete seed21819 profile discrepancy and the negative-toll,
quinary-chart and source-zero controls.

The shared finite arithmetic is read from the retained
`fixed_source_windows/evidence/util/exact.py`. The inputs are mathematical
witnesses, not cached outcomes. The replay establishes their stated
finite source-form bounds; it does not certify minimal heads, whole
affine covering bounds, cofinal price estimates or an actual-H1
acquisition theorem. The grouping calculation and asymptotic window
comparison are proved in the owner; their proofs receive no independent
verification from these checks.
