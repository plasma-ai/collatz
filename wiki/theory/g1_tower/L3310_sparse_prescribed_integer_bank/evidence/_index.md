---
name: theory/g1_tower/L3310_sparse_prescribed_integer_bank/evidence
desc: Exact finite tail recurrences, prefix congruences, prescribed integer banks and a forced nonliteral coefficient.
created: 2026-10-27T21:40:00Z
updated: 2026-10-27T21:45:02Z
---

# theory/g1_tower/L3310_sparse_prescribed_integer_bank/evidence

[[theory/g1_tower/L3310_sparse_prescribed_integer_bank/_index|..]]

[[theory/g1_tower/L3310_sparse_prescribed_integer_bank/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3310_sparse_prescribed_integer_bank/evidence/main.py
```

The full check uses Thue, square and plateau gap schedules, prescribed
prefix lengths 0,1,4,8,16, and twelve further terms after each prefix.
It verifies every exact tail division and rational telescoping identity,
positivity and valuation of each coefficient, the literal finite prefix,
and the deliberate violation of the reset odd-part rule. It also checks
the three explicit banks in the proof and a separate M=5 case that needs
the b_m=1 adjustment. All inputs are reconstructed from the formulas.

Arithmetic uses Python integers and fractions and the shared Checker.
Failures remain active under `python -O`. Runtime is a few seconds;
there is no reduced-range mode or cached success input. The infinite
existence, convergence and nonrationality assertions use the written
proof. These finite checks award no independent standing and test no
actual H1 Collatz orbit.
