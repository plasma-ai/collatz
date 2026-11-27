---
name: theory/g1_tower/L3288_positive_linear_cone/evidence
desc: |
  Exact Gauss reduction, positive rounding, rational controls, and
  bounded odd-index aligned unions, with no infinite-realizer inference.
tags: []
sources: []
created: 2026-10-26T18:50:12Z
updated: 2026-10-26T18:50:12Z
---

# theory/g1_tower/L3288_positive_linear_cone/evidence

[[theory/g1_tower/L3288_positive_linear_cone/_index|..]]

[[theory/g1_tower/L3288_positive_linear_cone/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3288_positive_linear_cone/evidence/main.py
```

The check uses exact arithmetic, python-flint and the shared Checker.
It reconstructs all inputs and runs in seconds. The twenty cone cases
use U=32,71,128,256 and centers 0,1,1/3,-1/3 and the formal three-phase
seed. Checks include Gauss reduction, the rounded-cell error, positivity,
congruence membership, the squared norm bound, and rational lower bounds.
The aligned-union cases use five centers, including the multiplier-five
formal seed, and nine strictly increasing input precisions. Every
nontrivial prefix checks its exact determinant and both inclusions with
the fixed odd factor. The center 1 retains the full-lattice obstruction.

These finite tests do not prove rationality or irrationality of a formal
seed. The infinite equivalence is the argument in the proof. No check
uses a bare assertion that would disappear under optimization.
