---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/evidence
desc: Exact full integer contact bases, Gram determinants, root-separating pairs and complete original-prefix margin checks at two stage lengths.
tags: []
sources: []
created: 2026-10-29T03:00:00Z
updated: 2026-10-29T03:07:46Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/evidence/main.py
```

The default is the full check, expected to take about a minute with the
repository environment and python-flint. Failure exits nonzero even under
`python -O`; the shared Checker records the checks. No independent tier
or all-order minimum bound is claimed.

The assets `full_basis_4.json` and `full_basis_5.json` contain complete
integer coefficient bases discovered by HNF kernel extraction and LLL.
They also retain their exact Gram determinants and the two selected
root-separating pairs for each sign/multiplier control. The checker
reconstructs the full contact kernel by HNF with its unimodular transform,
checks its transformation identity, and compares canonical row Hermite
forms to certify equality with the retained Q-coordinate lattice. HNF's
exact unimodular-transform contract is used; the large transformation's
determinant is not recomputed. The pair metric is checked by reconstructing
every R coefficient from QG, not substituted for the Q metric.

Exact integer tests verify the Gram determinants and a three-bit upper
bound on the last-minimum skew from each complete retained basis. Selected
pairs are checked for actual-clock independence, correct denominator
clearing, and full-prefix forms after the complete coefficient gcd.
Both signs at a=3 and the positive a=5 control are retained. Small
structural checks reproduce the nested-cut and saturation examples.
No LLL search or shortest-vector optimality assumption enters replay.
