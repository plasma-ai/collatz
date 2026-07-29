---
name: g2_divergence/L566_carry_four_gap_reduction/routes/rung_quantifier_lemma/evidence
desc: |
  Machine evidence for the rung-quantifier determination: the
  pointwise deficit comparison, the telescoping supply bound
  against divergent dyadic demand, the Q3 margin ratio and its
  exact witness depths, finite exceptional-set accounting, and
  all-exponent certificates for the two RIDER fence facts --
  3^{2k_1} is never |2^A - 3^K| (sharp: 3 = |2^2 - 3^0| is), and
  <8> has index 3 in <2>. Exact integers and Fractions only;
  four mutation controls; exit 0 = green.
tags: []
sources: []
created: 2026-07-29T18:00:00Z
updated: 2026-07-29T18:45:47Z
---

# g2_divergence/L566_carry_four_gap_reduction/routes/rung_quantifier_lemma/evidence

[[g2_divergence/L566_carry_four_gap_reduction/routes/rung_quantifier_lemma/_index|..]]

[[g2_divergence/L566_carry_four_gap_reduction/routes/rung_quantifier_lemma/evidence/main.py|main.py]]: ...

***

`main.py` runs six legs in exact integer and `Fraction` arithmetic;
exit 0 is green, and it takes about 0.2 s. Any failure is a defect
in this route's prose, never in the cited rows.

- **A. Pointwise deficit.** `3/(5a^3) < 1/(a+1)` for every scanned
  `a` in `[2, 100000]`, together with the elementary domination
  `5a^3 >= 20a > 3a+3` that covers all `a >= 2`, and the boundary
  control that the comparison reverses at `a = 1`.
- **B. Aggregate contrast.** Supply is bounded: `1/a^3` lies under
  the telescoping majorant `1/((a-1)a(a+1))` termwise, whose exact
  partial sum matches the closed form `1/4 - 1/(2N(N+1))`, so the
  cubic supply stays under `3/20`. Demand is not: each dyadic block
  `a in [2^k, 2^{k+1})` carries at least `1/2` (it has `2^k` terms,
  each at least `1/2^{k+1}`), and the benchmark legs accumulate the
  scanned blocks until the running demand passes `1, 3, 5` while the
  supply partial stays under `3/20`.
- **C. The Q3 margin ratio.** `r(a) = 5a^3/(3(a+1))` is strictly
  increasing (cross-multiplied exactly: the difference is
  `2a^3+6a^2+4a+1`), `r(3) = 45/4 > 10`, and the least witness depth
  with `r(a) > C` is exact for `C = 10^2, 10^4, 10^8`.
- **D. Q2 accounting and a labelled calibration.** Over every subset
  of a scanned finite universe, removed demand is at most `|E|/3` and
  removed slack stays under `3/20`. Beside it, an explicitly logical
  calibration -- two unbounded-support proxies sharing no fixed
  index, neither contained in a fixed finite exception set. That leg
  is a quantifier model, not an orbit model and not a consumer feed.
- **E. The RIDER fence, certified for all exponents.** `3^{2k_1}` is
  never `|2^A - 3^K|`: with `K >= 1` the value would force `3` to
  divide a power of `2`, and with `K = 0` the small cases `0, 1, 3`
  are not powers of `9` while `2^A - 1` is `7 mod 8` for `A >= 3`
  against `9^{k_1} = 1 mod 8`. The even exponent is sharp -- `3` IS
  an S-unit conductor, `3 = |2^2 - 3^0|` -- so the `k_1 >= 1`
  hypothesis those RIDERs carry is load-bearing. Index 3 is
  certified the same way: `2` is a primitive root modulo every
  `3^n` by the lifting criterion at the base, so `<8> = <2^3>` has
  order `2*3^{n-2}`, and `<8>` is exactly the preimage of `{+-1}`
  modulo `9`. On that footing the F1 target's membership is an
  identity, `rep(2^-1 * 8^-k_2)/4 = 8^-(k_2+1)`, not a sampled
  coincidence. Bounded grids are retained beside each certificate as
  cross-checks.
- **F. Four mutation controls, rejected inside the green run and
  independently activatable** via `--activate-mutant`, each of which
  must exit 1: cubic supply weakened to quadratic (its partial sum
  `13/60` already exceeds `3/20`); `4<8>` replaced by the genuinely
  distinct `2<8>`; the false claim that `5` is not an S-unit
  conductor (`5 = |2^3 - 3^1|`); and the false claim that no power
  of `3` is an S-unit conductor, which drops the even exponent.
  Recorded beside them: `5<8>` is NOT a control -- it aliases `4<8>`
  at every modulus `3^n`, `n >= 2`, because `5/4 = -1 mod 9`, so
  `4<8> = 5<8> = 2^{-1}<8>` are three names for one class.

**Scope, stated so it cannot be over-read.** This leg proves no
windowed-minimum bound, no common-rung or cofinite orbit incidence,
no aggregation lemma, no conductor weld, and no permission to spend
L544's quarantined margin. It checks the determination's displayed
arithmetic and the two arithmetic facts L566 (RIDER) and L567
(RIDER) already state.
