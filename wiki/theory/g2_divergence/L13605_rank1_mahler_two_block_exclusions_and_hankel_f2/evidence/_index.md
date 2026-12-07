---
name: theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/evidence
desc: |
  Exact symbolic, integer, rational, F_2, and 256-bit arb verification
  for L13605: Collatz word identities, 7 rank-1 b-Mahler lifts plus
  odd-constant necessity control, explicit TM/PD/PF Padé pairs,
  Wronskians, and Collatz replays (pos/neg/rat, L9960, L1206), and
  exact integer and F_2 Hankel block recurrences.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/evidence

[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|..]]

[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/evidence/main.py
uv run --no-sync python wiki/theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/evidence/main.py --quick
```

## What is checked

Using exact `int`/`Fraction`/`sympy` arithmetic and 256-bit `flint.arb`,
[main.py](main.py) verifies:

- **Clause (a) word identities:** exhaustive sharp `J_W` bound and
  per-`(lambda, o)` injectivity (`lambda <= 8` full, `<= 6` quick),
  exact `J_(AB) - J_(BA)` factorization and commutator equivalence
  (`|A|, |B| <= 4` full, `<= 3` quick), and
  `phi_(A,B)(TM) = phi_(AB,BA)(TM)` on 128 bits.
- **Clause (b) universal rank-1 `b`-Mahler lifting:** exact Padé pair,
  `O_* > alpha_+ D_*`, `Delta != 0`, lifted degree bounds, and exact
  Wronskian identities `W_0 = Delta(x)`, `W_1 = D(x) E(x) Delta(x^b)` on
  7 non-rational families (Thue–Morse, 3-ary `w = 001` and `w = 011`,
  4-ary balanced `w = 0011`, Period-Doubling, Regular Paperfolding,
  Fredholm lacunary), plus the `2 | tilde E(0)` necessity control
  `F(x) = 1 + x(2 - 3x) F(x^2)` evaluating to `1` at `x = 2/3`.
- **Clause (c) explicit TM/PD/PF floors:** symbolic verification of
  degrees, `L^1` norms, vanishing orders, and factored Wronskians;
  exact Collatz replay on positive integers, negative integers, and
  odd-denominator rationals (`s = 5`) across critical, subcritical, and
  supercritical pairs (`M = 24`), plus minimal-threshold `M = 12`
  replay on `L9960` and `L1206` and exact `Fraction` slope checks.
- **Clause (d) `F_2` Hankel nonvanishing and barrier controls:** exact
  integer `det(H_n^TM) / 2^(n-1) == 1 (mod 2)` (`n <= 20` full,
  `<= 12` quick), exact `F_2` block recurrences `det(M_n) = det(O_n) = 1`
  (`n <= 32` full, `<= 20` quick), periodic `Delta = 0` controls, and
  256-bit `flint.arb` comparison of `alpha = log_2 3 < 2` against
  `alpha_5 = log_2 5 > 2`.

## What is not checked

Finite checks verify the algebraic identities, Padé lifts, concrete
orbit replays, and finite Hankel sizes; the universal statements across
all `M >= M_0(F)`, all `x_0 in Z_(2)`, and all `n >= 1` follow from the
written proof.
