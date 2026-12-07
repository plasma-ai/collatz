---
name: theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/evidence
desc: |
  Exact integer and rational checks for L13596: sharp pd wait across
  n = 1..1000, attainment by w^(B) (B = 1..25) and n = 2, 12, Terras
  shift and parity-prefix injectivity, exact rational generating-function
  identities, and direct S_B census below 2^13.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/evidence

[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/_index|..]]

[[theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13596_sharp_bounded_depth_wait_and_reciprocal_mass/evidence/main.py --quick
```

## What is checked

Using exact integer and `fractions.Fraction` arithmetic (no floating
point), [main.py](main.py) verifies:

- **Sharp pd wait on complete orbits (clause (a)):** `u - k <= floor((3B - 1)/2)`
  at every time `k` across `n = 1..1000` (`n = 1..200` with `--quick`),
  plus exact complete-orbit attainment at `n = 2` (`B = 1`, `u = 1`) and
  `n = 12` (`B = 2`, `u = 2`).
- **Attainment words `w^(B)` (clause (a)):** exact construction and
  first pd index `u = floor((3B - 1)/2)` for `w^(B) = 0^(s_B) 1^B (01)^infinity`
  over `B = 1..25` (`B = 1..12` with `--quick`), confirming the strict
  improvement by 1 over `floor(3B/2)` at every even `B`.
- **Terras shift identity and injectivity (clause (b)):** exact odd
  parameter `c` shift law
  `T^t(m + c 2^r) = T^t(m) + c 3^(O_m(t)) 2^(r - t)` for
  `r = 1..6`, `m = 1..19`, `c in {1, 3, 5}`, and parity-prefix
  injectivity on `[2^j, 2^(j+1))` for `j = 0..10` (`j = 0..8` with `--quick`).
- **Exact rational generating-function identities and `S_B` census (clause (b)):**
  exact recurrence, exact rational truncation identity for
  `G_B(1/2) = 2^(B+2) - 2` and `sum_(j >= 1) F_B^(1)(j) / 2^j = 2^(B+1) - 2`
  for `B = 1..10`, and exact census confirming
  `|S_B cap [2^j, 2^(j+1))| <= F_B^(1)(j)` and
  `sum_(m in S_B \ {1}, m < 2^13) 1/m <= 2^(B+1) - 2` for `B = 1..4`
  (cap `2^10` with `--quick`).

## What is not checked

Finite enumerations confirm the inequalities over the stated ranges;
the universal bounds over all `B >= 1`, all `j >= 1`, and all orbits
are established by the written proof.
