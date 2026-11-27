---
name: theory/g1_tower/L3291_mixed_grid_taylor_smith/evidence
desc: |
  Fresh rational pencils test every Taylor bound, kink equality,
  coefficient rank and strict Monge identity in a varied finite domain.
tags: []
sources: []
created: 2026-10-27T00:04:00Z
updated: 2026-10-27T00:21:56Z
---

# theory/g1_tower/L3291_mixed_grid_taylor_smith/evidence

[[theory/g1_tower/L3291_mixed_grid_taylor_smith/_index|..]]

[[theory/g1_tower/L3291_mixed_grid_taylor_smith/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3291_mixed_grid_taylor_smith/evidence/main.py
```

The full deterministic domain has nineteen pencils, with h from one to
seven, d from one to three, both signs, multipliers three and five, and
nonzero starting shifts satisfying the rank congruence. Each pencil is
rebuilt from its exact recurrence using python-flint rational matrices.
Every Taylor coefficient is evaluated at a certified finite dyadic bank;
the program checks all lower bounds and every claimed equality, the
ordinary coefficient determinant, and every adjacent Monge identity.
Forty residue comparisons use an independent direct finite series.
The explicit first-jet formula and the false floor-phase witness are
also checked. The quick mode retains seven varied pencils.

This is finite author evidence. The owning proof carries the all-order
argument. No stored coefficients or cached success files are read, no
output file is required, and failed obligations remain fatal under
Python optimization. Runtime is expected to be seconds to a minute,
depending on the machine. L3293's evidence separately checks local
Smith orders on the original integer matrices through h=5,n=20.
