---
name: theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/evidence
desc: |
  Exact integer and rational checks for L13598: h-fold decoupling of S,
  non-commuting {T_1, T_2}^h bijection, F-to-S orbit span and Theta
  elimination identities, w_tm run-series Psi decoupling, valuation
  separation injectivity, and Thue-Morse aperiodicity for P = 1..200.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/evidence

[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|..]]

[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/evidence/main.py --quick
```

## What is checked

Using exact integer and `fractions.Fraction` arithmetic (no floating
point), [main.py](main.py) verifies:

- **Decoupling and `h`-fold iterate (clause (a)):** exact coefficient-by-coefficient
  agreement of `S(Q, z) = sum_(r=0)^(2^h - 1) (-1)^(e_r) Q^(r^2) z^r S(Q^(4^h), Q^(2^(h+1) r) z^(2^h))`
  for `h = 1..4` through `z`-degree `127` (`63` under `--quick`).
- **Non-commuting semigroup bijection (clause (a)):**
  `T_1 o T_2 = (Q^16, Q^8 z^4) != (Q^16, Q^16 z^4) = T_2 o T_1` and
  exact bijection of `{T_1, T_2}^h` onto
  `{(4^h, 2^(h+1) r, 2^h) : 0 <= r < 2^h}` for `h = 1..5` (`h = 1..4`
  under `--quick`).
- **Run-series `Psi` decomposition (clause (a)):** exact partial-sum
  identity for `d in {4, 6, 8}` and exact run-sum formulas for
  `sigma_(2n-1)` and `sigma_(2n)` through `k = 31`.
- **Orbit-span and `Theta`-elimination identities (clauses (b) and (c)):**
  exact bivariate coefficient verification of
  `Q z (S o T_2) = F - F o T_1 - Q z (F o T_2)` and
  `Q z Theta(Q, Q^2 z) - Theta(Q, z) = -1` through `z`-degree `127`
  (`63` under `--quick`), injectivity of `(r, j) -> 2^h j - r` for
  `h = 1..5`, `0 <= j <= 10`, and failure of eventual `P`-periodicity of
  the Thue-Morse sequence for all `P = 1..200` (`P = 1..50` under
  `--quick`).

## What is not checked

Finite truncations check formal identities up to the stated degrees;
linear independence over all rational functions in `Q(Q, z)` and
nonexistence of linear `Q^2`-difference equations of all orders are
established by the written proof.
