---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence
desc: Exact retained coefficient witnesses replay binary ranks, complete cross gcds, full original-bank margins and weighted-source repairs.
tags: []
sources: []
created: 2026-10-29T00:20:00Z
updated: 2026-10-29T00:31:43Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/evidence/main.py
```

The default is the full check, usually about a minute. It uses exact
Python integers and python-flint rationals, polynomials and matrices
from the repository environment. Every failed obligation exits
nonzero, including under `python -O`. The shared Checker records
the author checks; they confer no independent verification tier.

The exact inputs in `assets/` are the retained Q,R coefficients,
not success logs. `short_space_4.json` and `short_space_5.json`
contain all40 and44 directions; `border_pairs.json` contains the
four clean/flipped two-pair cases; `weighted_pairs.json` contains
the six weighted-source repair pairs. The pairs were discovered
using HNF-saturated kernels and LLL, but the verifier does not
rerun LLL or assume any optimality. It verifies polynomial contact,
the rank of the retained short vectors, the full cross gcd and
actual-clock root test, then reconstructs the original-bank forms.

Binary field degrees4,6,8,10,12,14 test the row and column rank
statements. Full primitive content, signs eta=+1,-1 at multiplier3,
multiplier5 with positive offset, and the cyclic roots are checked.
The actual-root defects and both scalar and polynomial repairs
are regenerated exactly from retained pairs. Weighted kernels at
4,8,16 blocks are recomputed with checked unimodular transforms.
The all-order statements rest on their written proofs, and the
cofinal paid relation-height and arbitrary-H1 premises remain open.
All required inputs resolve from an ordinary clone.
