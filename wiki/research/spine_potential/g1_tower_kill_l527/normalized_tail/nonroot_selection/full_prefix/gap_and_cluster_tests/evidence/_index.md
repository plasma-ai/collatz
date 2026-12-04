---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/evidence
desc: "Portable exact finite tests for gap-aligned contact, canonical directions, complete quadratic optimization and binary cluster content."
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/evidence/main.py
```

The default runs every specified case. `--suite contact`, `--suite direct`
and `--suite clusters` select the corresponding finite scope. Expected
runtime is a few minutes. The project environment supplies Flint and SymPy;
all certification uses integers and exact rational arithmetic. Approximate
logarithms are descriptive only. Explicit `Checker` guards remain active
under `python -O`; a failed obligation exits nonzero. Reproducible output is
written only to ignored `output/`.

The contact suite compares the two-local kernel method against the retained
full-kernel construction at normal actual cuts n=2,...,22 for seeds 27,
17 and 7 in the positive-three, negative-three and positive-five charts.
It computes the complete image and metric at the specified paired,
alternating and critical-word gap cuts, and at transitions after plateaus
with d in {3,5,8}, R in {4,8,16}. The exact second-minimum test is

    (lambda_2^2)^5 <= (3^n 2^J_(n-1))^10 2^(4n).

Canonical tests use all normal cuts n=6,...,100 of each paired or alternating
word, the explicit critical orders in `util/crosscuts.py`, and n=6,...,41
on actual seeds 27, 6171, 17 and 7 in their stated charts. They verify the
adjacent Hankel-ratio coefficient and retain the common-q-multiple
counterexample at n=41,42. These are finite identities and norm comparisons,
not cofinal coverage or bounds.

The direct suite checks the convex progression minimum against 300 bounded
exhaustive samples, the actual-state inequalities on prefixes from seeds
27,97,871,6171, and the full content formulas in both control maps. For the
first two deep prefixes from each of seeds 27 and 97 it runs all ternary
levels, all divisors of C and all roots and parities, for each of three
determinants. All twelve chosen polynomials are checked directly at their
original bank. It also verifies the reset-conditioned ternary classes at
179 anchors in each of the two formal words. No integer realization of
either infinite formal word is asserted.

The cluster suite checks the index-four quadratic module and reconstructs
one positive odd bank for each complete finite control with d=4,8,12,
starting at i=d^2 and retaining d further blocks. It checks every ordinary
parity letter and exact reset depth, the mixed coefficient identity, complete
content, primitive polynomial and value. Those banks differ across d.

`assets/witnesses.json` contains exact finite expectations: selected normality
and threshold outcomes, the twelve direct primitive polynomials and values,
and two canonical norm squares. They are reconstructed and compared during
the run; they are not cached success records. The source words and all input
parameters are defined in the retained helpers. The critical source uses
fixed seed 3 and length at least 6000; its generator is retained in
`util/inputs.py`. Contact arithmetic and the paired word generators use the
adjacent retained `full_prefix/evidence/util/` helpers, which in turn use
L3350's exact arithmetic core. No private path or scratch import is needed.

The general proofs are on the owning mathematical pages. This program does
not establish the qualified cluster selector, any asymptotic optimum, a
cofinal actual-H1 supplier, a contact/reciprocal transfer or L527.

`util/README.md` describes the files in `util/`.
