---
name: research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence
desc: "Re-runnable full kernels, exact reciprocal witnesses, content checks and rational shortest-vector certificates."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T14:02:06Z
---

# research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/trace_contact_balance/pade_reciprocal/evidence/main.py
```

The default domain is k=3,4,5 for complete kernel and reciprocal tests,
k=3,...,6 for primitive Euclidean metric ratios, and k=3,...,7 for
the reduced binary systems. `--quick` omits only the k=6 Euclidean
calculation. A normal run takes a few minutes. Repository dependencies
are already specified by the root Python project.

`main.py` is the entry point. `util/` contains exact arithmetic and
finite enumerators. `assets/` contains the explicit minimal pairs,
pencil coefficients, projective and signed output pairs, scalar lifts,
and exact shortest-vector/area certificates. The full target-grade
basis inputs are retained in the parent trace-contact evidence and
in the full-lattice evidence, by repository-relative paths. Each is
compared to a fresh complete HNF kernel before use. `output/` is
ignored and contains only regenerable diagnostics.

The checks include complete minor content via the column-image HNF;
the full target-grade pencil equality; both dual endpoints; every
contact coefficient; full coefficient contents and norms; nonzero
crosses at multipliers3 and5; and both offset signs of the complete
original-prefix forms. Signed decomposition is checked on every row
of both full bases. Exact rational enumeration certifies the retained
rank-four and small-dual minima. The binary counterexample is checked
both through field identities and the full bordered matrix.

The strict decimal lower endpoints are certified by rational logarithm
enclosures from the positive atanh series and its explicit geometric tail.
The other decimal logarithms remain displays only.

All pass/fail checks use `tools.Checker` and remain active under
`python -O`. Exact integers and rational comparisons carry the finite
conclusions; the table's rounded logarithms are display only. Reproducing a finite result
is author checking, not independent verification or proof of a cofinal
estimate. The six associated claim cards retain their stated standing.
