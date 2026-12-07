---
name: theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/evidence
desc: |
  Exact integer, rational, symbolic, and 256-bit arb checks for L13599:
  convergent brackets for log_2 3, recurrence closed form, certified
  entrances C_0..C_10, and bit-length growth bound on shortcut orbits.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/evidence

[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|..]]

[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/evidence/main.py --quick
```

## What is checked

Using exact integer/rational arithmetic, `sympy`, and 256-bit
`flint.arb` ball arithmetic, [main.py](main.py) verifies:

- Exact integer convergent inequalities `2^1054 < 3^665` and
  `3^306 < 2^485` certifying `delta_- = 389/665 < delta < 179/306 = delta_+`.
- Symbolic identity
  `5 sum_(i=0)^k U_i = ((gamma^(k+1) - 1)/delta)(U_0 + 1/(5 delta)) - (k + 1)/delta`
  for `k = 0..7`.
- Certified integer entrances `C_0..C_10` (`C_0 = 5, C_1 = 25, C_2 = 102, C_3 = 404, C_4 = 1591`),
  including `C_k > C_k^* (1 + 2^(-990))` and `2.25e-8 * 10^(1/5) > 3.5e-8`.
- Direct verification of clause (a) `b(T^L(x)) <= b(x) + delta_+ L + 1`
  on all starts `1 <= x <= 500` and steps `0 <= L <= 40` (`x <= 100`,
  `L <= 20` under `--quick`).

## What is not checked

Finite orbit checks confirm clause (a) on small starts; the universal
multi-gap floor across all `n >= 1`, `k >= 0`, and large `N` is
established by the written proof consuming `L13564(a)`.
