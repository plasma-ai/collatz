---
name: research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal
title: Normal-contact forms and exact specialization evidence
desc: Witness replay reconstructs polynomial kernels, all removed factors, fixed-cap failures and fully paid graded heads on one positive source.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Normal-contact forms and exact specialization evidence

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py
```

The default runs every domain below, with no reduced quick mode. It needs
the repository Python environment and `python-flint`. Integer, rational,
finite-field and polynomial checks are exact; all failures survive
`python -O`. Runtime is under a minute on one core and a 3 GiB ceiling
is sufficient. Disposable summaries go to the parent evidence folder's
ignored `output/normal.json`. No saved success result is an input.

- `assets/linear_generators.json` holds four primitive polynomial vectors
  and their entire removed cofactor gcds. The checker reconstructs the
  literal unit word, normal ranks and every polynomial equation, verifies
  the full polynomial and integer-content gcd, computes a fraction-free
  determinant to recover the removed factor, and evaluates the exact
  scalar primitive generator and image index. The orders are
  $n=32,48,64,80$; the indices are $1,2,5,13$.
- `assets/irregular_long.json` and `assets/irregular_normal.json` hold
  sparse degree-four formal coefficient vectors with their literal support,
  contact and cap. Every bivariate equation and the weighted coefficient
  norm is recomputed. The same original positive integer supplies both
  complete parity prefixes, at $(n,N,L)=(48,112,4),(48,94,2)$.
  Every time prefix checks the exact source identity, distinct inputs,
  even-product square bound and odd-product sixth-power bound. The
  evaluated integers are independently reconstructed, including contact,
  head and complete source size.
- `assets/unit_small.json` is a third fully paid formal witness, at
  $(32,74,2)$, with norm $1366$; it is checked by the same equations.
- The failed $(48,112,2)$ cap is reconstructed as the full $758$ by $564$
  matrix and certified to have full column rank modulo three.
- The positive digits $1,2$ control is generated through $200$ coefficients
  by its integral recurrence. Every telescoping source identity and the
  retained normal orders $14,24,32,48,65$ are checked.
- The literal four-event character counterexample is reconstructed with
  its complete kernel equations and modular rank. The selected unit head
  is separated from its long unselected direction.
- The dyadic-profile word is generated through odd coordinate $2^{30}$,
  checking $1473$ full blocks and the anchor/interior-pd inequalities.
  Exact curvature and two-point profile bounds are checked at dyadic
  scales $12$ through $29$. Infinite conclusions use the written proof.

The optional helper `../util/normal_lift.py` implements unit elimination,
retaining every complete row gcd, exact signed back substitution and
positive cost transport. It proves residual completeness with an exact
unimodular row transformation and independent nonzero image rows. A
rational-spanning sublattice is used only to reduce representatives
while retaining the full original generating lattice. To reconstruct a
lift, import this page's `main.py`, build `formal_matrix(n,N,L,SUPPORT)`,
and call `unit_eliminate(rows,len(cols),head,[2**b for j,a,b in cols])`.
The default replay checks the final witnesses directly; it does not
depend on a particular LLL basis, discovery order or cached price.

The evidence supports the finite parts of
[[theory/g1_tower/L10454_distinct_source_polynomial_bound/_index|the source bound]],
[[theory/g1_tower/L10455_normal_contact_graded_heads/_index|the normal-contact head theorem]],
[[theory/g1_tower/L10456_linear_formal_specialization_index/_index|the exact linear image theorem]],
[[theory/g1_tower/L10457_selected_character_transference/_index|the character counterexamples]],
[[theory/g1_tower/L10458_no_cofinal_affine_h1_profile/_index|the curved formal H1 word]],
[[theory/g1_tower/L10459_positive_nonrational_source_control/_index|the positive nonrational source control]],
and [[theory/g1_tower/L10460_literal_cap_obstruction_and_repairs/_index|the literal fixed-cap obstruction and paid repairs]].
Their universal assertions rest on their proofs. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|consuming sketch]]
keeps the cofinal selected price and arbitrary actual-H1 coverage open.
Nothing here certifies an infinite ordinary integer realizing a formal word.
