---
name: theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/evidence
desc: |
  Certified 133-bit flint.arb and exact integer verification for L13619:
  Hoeffding box-count margin > 1, Corollary 1.1 constants (2.02 alpha)^2
  and 3 alpha^2 / 4, and complete exact audit of the d = 12, 20-bit
  witness through t = 796.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/evidence

[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|..]]

[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/evidence/main.py|main.py]]: ...

***

The verification driver [main.py](main.py) runs 40-digit (~133-bit)
certified `flint.arb` arithmetic and exact integer arithmetic to verify:

1. The Hoeffding box-count margin
   `(2 - sqrt(2)) sqrt(ln 8) * 2 in (1.6894395, 1.6894396) > 1`.
2. The universal plateau clearance and doubling-schedule constants
   `(2.02 alpha)^2 in (10.25039784, 10.25039785)` and
   `3 alpha^2 / 4 in (1.88407959, 1.88407960)`.
3. The complete exact `d = 12` (`a = 17`, `20`-bit word
   `01101001100101101001`, `N = 350`) witness: `350`-bit odd least bank
   `m_0`, step-by-step `350`-step `T`-orbit replay, all four shifted-row
   equations vanishing on `w = (1, -1, -1, 1)` at `T = (2, 4, 5, 6)`,
   `Z = X_2 - X_4 - X_5 + X_6` (`370` bits, `v_2(Z) = 34`, `v_3(Z) = 24`),
   one-sided differences `X_5 - X_2` and `X_4 - X_2`, minimum clearance
   `24`, and forward score-envelope certification through `t = 796`
   proving all `21` anchors are present-dominated on the entire future.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/evidence/main.py
```
