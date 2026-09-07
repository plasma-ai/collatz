---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/rung_quantifier_lemma/evidence
desc: |
  Machine evidence for the rung-quantifier determination: exact
  arithmetic comparing the three quantifier readings, all-exponent
  certificates for the two RIDER fence facts, typed weld-interface
  specimens, a complete finite pivot-word census probing
  conductor-reduction stability (label lifts, ladder-gcd overlap,
  sign splitting, the Euler obstruction), and repetition invariance
  of the reduced exchange datum. Exact integers and Fractions;
  fourteen mutation controls; exit 0 = green.
tags: []
sources: []
created: 2026-07-29T18:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/rung_quantifier_lemma/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/rung_quantifier_lemma/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/rung_quantifier_lemma/evidence/main.py|main.py]]: ...

***

`main.py` runs 64 checks in twelve lettered groups in exact integer and
`Fraction` arithmetic; exit 0 is green. The default exhaustive grid takes
about fifteen seconds on the reference machine, and `--quick` takes under
two. Any failure is a defect in this route's prose, never in the cited
rows.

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
- **F. Typed ladder-side specimens.** The driver enumerates
  `D=|2^A-3^K|` on the bounded exponent box `A<=27`, `K<=17`, then
  independently evaluates the four explicit typed specimens
  `(A,K,D_previous,b)` = `(5,3,1,0)`, `(8,5,5,1)`, `(19,12,13,2)`,
  and `(27,17,7153,3)`. For each sign it constructs exactly the
  single class `s*3^b*(D_previous)^(-1)<2>` and records its size
  and minimum. Those minima are labelled calibration, `b` is a
  specimen input rather than a claim about L568's unfiled `b_k`,
  and no ladder generation or transport theorem is inferred.
- **G. Orbit-side depth events.** Six sample shortcut-T orbits are
  scanned for 1024 steps; at every odd point the exact factorization
  `x+1=2^{d(x)}m(x)`, `m(x)` odd, is reconstructed and the depth
  tally recorded. No sampled orbit is asserted to be DEEP.
- **H. The L543(e) ceiling.** Across 448 fixed
  word/arrival/block demands, direct enumeration of odd starts
  checks `#starts <= max(1,2^{j-E-l})`. A strict empty fiber
  (`word=(1), E=1, l=3, c=3, j=3`) records why the ceiling supplies
  no floor.
- **I. Rung/sign dependence and the split condition.** Over the four
  computed specimens the plus-side calibration minima vary across
  rungs (`1, 1, 1, 13`) and the two signs' minima differ at some rung
  (`D=7153`: `1` vs `11`; `D=5077565`: `13` vs `73`), so the bound
  predicate is genuinely rung- and sign-dependent over the computed
  domain -- variation only, no minimum bounded. The signs' classes
  coincide exactly where `-1` lies in `<2>` mod `D` -- L568 (BOTH
  SIGNS)'s own iff-condition, with both cases occurring among the
  specimens (`D=5, 13` coincide; `D=7153, 5077565` split). Beside
  them, the reduced-conductor separation: the exchange-weld route's
  recorded `(19,12)` pivot has `d_P = 2617 = |2^15 - 3^9|/5`,
  coprime to the rung conductor `7153` and not itself of the form
  `|2^A - 3^K|` on the declared grid `A <= 200, K <= 130` -- a
  bounded-grid specimen; no all-exponent claim is made.
- **J. Exchange-conductor reduction stability, finite and exhaustive
  on the declared grid.** The default leg enumerates all 2,579,129
  positive words with length at most 9 and budget at most 24;
  `--quick` enumerates all 63,003 words with length at most 7 and
  budget at most 18. The recorded pivot
  `(2,2,1,2,1,2,2,1,2)` is evaluated explicitly in both modes and
  verifies `c_P=81725`, raw conductor `13085`, reduction factor `5`,
  and `d_P=2617`. Every normalized label is a unit modulo `d_P`,
  but the proposed “no unreduced avatar” calibration is false:
  `P=(1,5)` has raw/reduced `55 -> 11` and the same `m=1` label `6`
  is a unit at both moduli; the pivot label `2016 mod 2617` has four
  unit lifts modulo `13085`, lying in four distinct `<2>`-cosets
  with minima `7,11,31,73`. The full gcd histograms against ladder
  conductors `5,13,7153,5077565` are recorded, including exact
  equality witnesses at `5` and `13`; systematic coprimality is
  false. The L568 (BOTH SIGNS) condition is not stable under
  reduction: among 296,173 non-degenerate genuine reductions,
  28,258 merge a raw split at `D_P` at the reduced `d_P`. Projection
  never creates a split, and `P=(1,5)` is the first exact witness.
  Finally the recorded Euler certificate is recomputed:
  `(-1)^1308`, `2^1308`, and `3^1308` are `1 mod 2617`, while
  `2109^1308` is `2616 mod 2617`, so the target remains outside
  `<-1,2,3>`.
- **K. Repetition invariance of the reduced datum.** The carry
  concatenation law `c_(wQ) = 3^|Q| c_w + 2^(A_w) c_Q` holds on all
  26,244 pairs of the fixed `(4,8)` sub-grid; on every nonprimitive
  grid word `c_P`, `h_P`, `D_P` scale by the exact geometric
  multiplier while `d_P` and `c'_P` equal the primitive root's and
  the label obeys `l_(Q^r,1) = l_(Q,r)`; every genuinely reduced
  ladder-equality word on the grid is a proper repetition (24 words,
  none primitive, 16 sign merges), the named off-grid square of the
  `(19,12)` word realizes equality at `7153`, the `(1,5)^r` orbit
  keeps reduced conductor `11` while every raw level splits, and
  primitive words realize all 412 reduced conductors. Finite only;
  no all-exponent claim and no Diophantine input.
- **L. Fourteen mutation controls, rejected inside the green run and
  independently activatable** via `--activate-mutant`, each of which
  must exit 1: the original nine controls -- cubic supply weakened
  to quadratic (its partial sum
  `13/60` already exceeds `3/20`); `4<8>` replaced by the genuinely
  distinct `2<8>`; the false claim that `5` is not an S-unit
  conductor (`5 = |2^3 - 3^1|`); the false claim that no power
  of `3` is an S-unit conductor, which drops the even exponent;
  deletion of `(D_previous)^(-1)` from the transport law (at
  `D=5077565`, the correct and tampered calibration minima are `13`
  and `1`); pooling the distinct signs at `D=7153` (minima `1` and
  `11`); asserting L543(e)'s ceiling as a floor (killed by the
  empty fiber in H); reading L568 (BOTH SIGNS) as unconditional
  sign separation (refuted at `D=5` and `D=13`, where `-1` lies in
  `<2>`); and asserting the exchange-weld route's reduced conductor
  `2617` to be itself an S-unit conductor (refuted on the declared
  grid) -- plus four reduction-stability controls: denying every
  unreduced unit avatar, asserting systematic conductor-family
  coprimality, asserting sign-split preservation under every
  reduction, and placing `2109` inside `<-1,2,3>` -- and one
  repetition control: asserting that repetition moves the reduced
  datum `(d_P, c'_P)`, refuted on every nonprimitive grid word.
  Recorded beside them: `5<8>` is NOT a control -- it aliases `4<8>`
  at every modulus `3^n`, `n >= 2`, because `5/4 = -1 mod 9`, so
  `4<8> = 5<8> = 2^{-1}<8>` are three names for one class.

**Scope, stated so it cannot be over-read.** This leg proves no
windowed-minimum bound, constructs no supply-capable relation `R`,
verifies no ladder-generation law or actual `b_k`, proves no common-rung or
cofinite orbit incidence, supplies no aggregation lemma or
conductor weld, and grants no permission to spend L544's
quarantined margin. It checks the determination's displayed
arithmetic, finite shadows of the weld interface, and the two
arithmetic facts L566 (RIDER) and L567 (RIDER) already state. The
reduction-stability census types candidate bridge strata but proves
no conductor bridge, recursive predecessor law, or admissibility
theorem outside its declared finite grid. The repetition-invariance
group checks an algebraic identity in the exchange-weld page's own
notation together with its grid shadow; it states no transport law
on L568's behalf.
