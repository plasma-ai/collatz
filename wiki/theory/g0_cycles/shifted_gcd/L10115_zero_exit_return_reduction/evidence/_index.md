---
name: theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence
desc: "Exact replay of 644 covering cylinders, guarded internal descent, the level-four source reduction and 24 nonexhaustive boundary-return tests."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T09:03:42Z
---

# theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence

[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/evidence/main.py
```

The integer and rational replay reads only the two adjacent retained
assets. It checks the complete covers, physical exponents, target
identities, consumer membership and rank inequalities. It separately
checks the 24 tested boundary returns; their union is not asserted to
cover either boundary domain. Closed controls and the known nonclosed
prefix retain their exact scope. Expected runtime is below one second.
No discovery code or output file is needed.
