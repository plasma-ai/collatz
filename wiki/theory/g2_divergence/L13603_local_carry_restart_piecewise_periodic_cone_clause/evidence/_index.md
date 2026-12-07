---
name: theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/evidence
desc: |
  Exact integer, rational, and 256-bit arb checks for L13603: Local
  Carry-Restart shift and cone preservation on a synthetic candidate,
  zero-prefix carry-restart bounds, and exact recursive vs closed-form
  piecewise-periodic s-block height floors.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/evidence

[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/_index|..]]

[[theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13603_local_carry_restart_piecewise_periodic_cone_clause/evidence/main.py --quick
```

## What is checked

Using exact integer/rational arithmetic and 256-bit `flint.arb`,
[main.py](main.py) verifies:

- **Clause (a) Local Carry-Restart identity:** constructs a concrete
  4-column modulus-120 candidate, checks integrality and positivity of
  every carry `H_0, ..., H_3`, verifies `tilde Z = 3^(A_3 - A_2) H_2`,
  the exact shifted congruence modulo `2^(P - W_3)`, and the 256-bit
  `flint.arb` cone-preservation inequality
  `log_2(tilde Z) >= log_2(Z) + delta A_3 - d' u_3`, plus the
  `A' = s' = 0` `L_0 = 0` exclusion threshold across
  `r in {5, 6, 10, 17, 100}`.
- **Clause (b) piecewise-periodic `s`-block floors:** verifies that the
  iterative recurrence matches the closed forms in `(b.1)` and `(b.2)`
  exactly in `Fraction` arithmetic for `r_min in {5, 17}` and
  `s in {2, 3, 4}`, and certifies all stated numerical floors
  (`0.0300` and `0.0555` for `s = 2` general density; `0.1176`,
  `0.0872`, `0.0690` for `r_min = 17` critical-boundary `s = 2, 3, 4`).

## What is not checked

The finite tests check the recurrence algebra, explicit rational
bounds, and a synthetic carry-restart instance; the general theorems
for all candidates with `d >= 5000`, `M >= 100`, and `r_m >= 5` follow
from the written proof invoking `L13602`.
