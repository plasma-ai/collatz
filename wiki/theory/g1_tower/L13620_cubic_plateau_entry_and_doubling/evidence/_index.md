---
name: theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/evidence
desc: |
  Certified 133-bit flint.arb and exact Fraction verification for L13620:
  p_bad < 1/10, Hoeffding/KL concentration rates, exact 3/4 < 4/5 margin,
  (alpha/9)^3, alpha^3/486, (1.01 alpha/2)^3, and (7 alpha/48)^3.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/evidence

[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/_index|..]]

[[theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs exact `Fraction`
identities and 40-digit (~133-bit) certified `flint.arb` ball arithmetic
to verify:

1. Pointwise bad-index probability
   `p_bad <= 8 exp(-9/2) in (0.08887197, 0.08887198) < 1/10`, exact
   Hoeffding rate `2 (1/5 - 1/10)^2 = 1/50`, KL rate
   `(1/5) ln 2 + (4/5) ln(8/9) in (0.04440300, 0.04440301)`, and exact
   tube-span margin `6 (1/4)^(3/2) = 3/4 < 4/5`.
2. Certified cubic constants:
   - `(alpha/9)^3 in (0.00546172, 0.00546173)`,
   - `alpha^3 / 486 in (0.00819258, 0.00819259)`,
   - `(1.01 alpha / 2)^3 in (0.51278003, 0.51278004)`,
   - `(7 alpha / 48)^3 in (0.01234887, 0.01234888)`.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13620_cubic_plateau_entry_and_doubling/evidence/main.py
```
