---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence
desc: Exact rerunnable author checks of degree extension, complete bank minors, odd-cleared lifts, normal blocks and adaptive binary refinements.
tags: []
sources: []
created: 2026-10-28T15:54:42Z
updated: 2026-10-28T15:54:42Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/evidence/main.py
```

The default runs all four suites; `--suite algebra`, `--suite degree`,
`--suite transfer` and `--suite refinement` isolate them. Expected
runtime is a few minutes, depending on the host. Required packages
are the repository's pinned environment, including Python-Flint.
There are no private paths, cached-success inputs or external files.
Disposable JSON records go only to ignored `output/`.

Exact integers and rational arithmetic decide the checks. The
2/5 size comparison uses fifth powers of squared lengths;
floating logarithms describe output only. Shared `Checker` guards
remain active under `python -O`, and every failed obligation exits
nonzero. These are author checks, not independent verification.

The mathematical inputs are deterministic source generators and
explicit witnesses in `main.py` and `util/`. Portable imports use
the full-source utilities of L3350 and the paired, alternating,
critical and plateau generators retained in
`full_prefix/gap_and_cluster_tests/evidence/util/` and its declared
imports. The calculations include f_0 and every source coefficient
through the relevant contact order.

- **Algebra:** 79 comparisons between full integer-kernel LLL and
  independent two-local kernel recovery, plus endpoint H=N-1
  cases; 44 balanced actual/control cuts and 20 variable-degree
  cases comparing complete Smith divisors, raw image gcds,
  signed cofactors, roots and source precision. The actual seeds
  are 27 and 6171 for positive-three, 7 for five, and 17 for
  signed-three. The raw indices use the full integral kernel.
- **Degree:** critical n=28,60,119,150,181, the complete listed
  degree ranges around the three failing stress cuts, exact
  one-step and block Schur comparisons, the n=12 legal-prefix
  spectral counterexample, actual/control degree ranges, and
  explicit odd-cleared integer lifts. The seed-seven root
  Delta(s)=9(s-7)/4096 is retained at s=7,M=1,Y=8.
- **Transfer:** 150 successive normal pairs across actual/control,
  paired, alternating, critical and long-plateau inputs, checking
  the determinant law, common-line complement, signed energy,
  full image transfer and binary recovery. The floor grid has
  288 rational-character checks at 18 normal cuts. Nine
  single-deposit cases test identical images with different areas.
- **Refinement:** 342 propagated normal transitions, with the
  unrefined, fixed binary, primitive-direction and adaptive
  variants; 500 generated Euclidean-metric lattice fixtures,
  the explicit index-2^40 counterexample, exact extracted dual
  characters, and three positive integer realizers of the
  nonunit-slope counterprefix.

The proof scope of
[[theory/g1_tower/L3897_variable_degree_contact/_index|L3897's complete degree-extension construction]]
and [[theory/g1_tower/L3898_actual_bank_minor_chain/_index|L3898's full minor identities]]
is algebraic and all-order. These finite checks catch convention,
sign, index and clearing errors; they do not establish a cofinal
H1 supplier or an infinite integer realizer of a formal word.
