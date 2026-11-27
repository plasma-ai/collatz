---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence
desc: "Exact reconstruction of complete coefficient lifts, simultaneous content and clearing, periodic certificates, prefix counterexamples and a finite transport chain."
tags: []
sources: []
created: 2026-10-27T09:30:00Z
updated: 2026-10-27T09:53:23Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/evidence/main.py
```

The driver reconstructs every source and coefficient kernel from the specified
integer or binary word. It uses exact Python integers and fractions and the
repository's python-flint dependency. The complete coefficient-norm routines
are imported from the adjacent `block_exchange/evidence/util/` tree. Paths
resolve relative to this file; no private artifact or cached success is read.
Only disposable output is written under ignored `output/`.

The full domain comprises twelve periodic certificates (both words, plateau
indices 2 through 7), the three cycle controls, the Thue–Morse anchors 12,20,40,
432 congruence shears, ten guarded content cuts, 5,700 small-matrix cases,
3,120 even-slope matrices, all 1,536 cut candidates from 256 deterministic
binary prefixes, 287 variable clearing strata, eight complete-block comparisons,
24 prescribed-prefix cases with paid regrouping, and the composable chain
180 to 680 to 996. The matching-cut comparison reconstructs seed 27 at
degree 24 and Thue–Morse at degree 200. Full image gcd, least denominator,
exact valuation, primitive-three guard and source frontier are checked before
any cost is compared. The large finite comparisons may take several minutes.

`--quick` checks the elementary counterexample, small matrices, controls,
shears and the first two plateaux of each periodic family. It explicitly
omits the large comparisons. Both modes use checks that remain active under
`python -O`; a failed construction raises an error and the entry point returns
nonzero. Exact rational inequalities, not displayed floating logarithms, decide
the recorded expansion and contraction bounds.

The evidence is author checking. None of the finite words is asserted to
have one infinite positive integer realizer, and no finite product establishes
the cofinal estimate missing from L527.

The optional `produce.py --mode all` reconstructs the surrounding exploratory
tests: one fixed finite realizer at three cuts, the changed-root counterexample,
120 Hankel windows and their full-image nullspace lifts, varying-gap products
and automatic periodic repairs, the finite many-run loss scans, and longer
logarithmic-depth blocks. The modes `prefix`, `hankel`, `periods`, `loss` and
`blocks` select these domains separately. These explorations write only ignored
output; their exact mathematical scope is stated in
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/normal_cut_selection/guarded_blocks/alternative_tests|the alternative-test account]].
