---
name: theory/g0_cycles/L2455_rational_fold_residue_constraint/evidence
desc: "Complete bounded-minimum ordinary cycle censuses, residue periods and the rational period-eighteen control."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T22:32:42Z
---

# theory/g0_cycles/L2455_rational_fold_residue_constraint/evidence

[[theory/g0_cycles/L2455_rational_fold_residue_constraint/_index|..]]

[[theory/g0_cycles/L2455_rational_fold_residue_constraint/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2455_rational_fold_residue_constraint/evidence/main.py
```

The checker resolves every odd start below 6b for each selected minus
census and below 29b for each selected plus census. It follows the
actual orbit above the starting bound, records every encountered
primitive cycle and checks its exact integer exponent sum. An
unresolved path fails the checker. No previous search output is read.
It checks all source residue periods and the stated commutator,
the extra b=217 period-eighteen control, and the four comparison-map
cycles. Default and quick coincide and take a few seconds.
