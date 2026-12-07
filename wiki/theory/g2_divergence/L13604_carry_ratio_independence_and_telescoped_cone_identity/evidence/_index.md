---
name: theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/evidence
desc: |
  Exact integer/rational, 256-bit arb, and small-r LLL verification for
  L13604: L591(A.4) carry-ratio constant (< 2^43), L328 monotone
  independence margin at d = 5000, K = 2^(d/20), 6-orbit telescoped
  identity, periodic rational barrier, and exploratory Stanley
  3-AP-free LLL sanity check with planted-witness control.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/evidence

[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/_index|..]]

[[theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13604_carry_ratio_independence_and_telescoped_cone_identity/evidence/main.py --quick
```

## What is checked

Using exact integer/rational arithmetic, 256-bit `flint.arb`, and
`sympy.Matrix.lll`, [main.py](main.py) verifies:

- **Clause (a) `L591(A.4)` constant:** certifies
  `(9 ln 2 / 10) * 5000 - ln(10002) > 0.62 * 5000`, `4 e < 12`, and
  `C_A (ln 3) (ln 2)^3 / 0.62 < 2^43` in 256-bit `flint.arb`, plus the
  `u != v` `L328` threshold at `d = 5000`.
- **Clause (b) `L328` monotone independence:** certifies at `d = 5000`
  and `K = 2^250` that the Bernoulli error `(d + 1) 2^(-17d/20)` is
  strictly below the `L328` lower bound `1 / (720 (4 K d^2)^13.3)`,
  and that `g(5000) > 549` and `g'(d) > 0.177` for `d >= 5000`.
- **Clause (c.1) same-stride telescoped identity:** replays six real
  Collatz orbits (`27, 31, 63, 127, 255, 703`) for `N = 80` steps and
  checks the exact rational telescoped congruence, coefficient bounds
  `1 <= c_g^(+-) <= 144^R`, size bound `e_g <= delta o_g + b(n) + g`,
  and the asymptotic inequality `log_2(144) < 7.5`.
- **Clause (c.2) periodic rational barrier:** checks the exact
  telescoped identity and height ratio `~ 1/r` at `K = 40` for
  `r in {2, 4, 8}`.
- **Exploratory small-`r` Stanley 3-AP-free LLL sanity check:** checks
  3-AP-freeness of the Stanley set in `[1, 200]`, runs integer LLL on
  near-critical instances (`M = 260`, `r in {3, 4, 5}`, fewer trials in
  `--quick`), and verifies recovery of a planted small witness
  (`h ~ 0.29`, `w ~ 0.035`) as a positive control.

## What is not checked

The small-`r, d = 1` LLL loop is a finite sanity check only (in that
regime `h + r w < 1`, so random residues also have low hit probability)
and does not test `d >= 5000`. Universal statements for all `d >= 5000`
and all `N >= 2^1000` follow from the written proof invoking `L328`,
`L591(A.4)`, `L13555`, and `L13602`.
