---
name: research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence
desc: |
  Exact screens for the pd-threading route: clock-law witnesses at
  thresholds 10 and 60 and a scaled scan, block-grammar entropy bounds,
  the uniform-model onset, pin, canonical-passage and threading
  identities, bounded canonical returns, merged-chain carry bounds and
  span floors, quotient transport, long-window margins, growing-shift
  costs, double-base and orbit-segment checks behind the term-count
  reach, the residual block family, exact carry absorption, primitive
  bank determinants, the Siegel kernel lattice certificates, a sparse
  non-word control, the exact carry-coefficient transform, a gap-one
  H1 word with positive even density, the orbit-value certificate on
  actual orbits, a slack-one kernel screen, and the minimal Padé pair
  with its shift lattice and saturation, distinct determinantal
  contents, recurrence-gluing and second-endpoint controls, and the
  quadratic certificate with L+1 constraints, its realizer controls,
  four finite sign-floor schedules and exact linear-selector obstructions,
  the exact-state lemmas and failed controls of two-window progress
  orders, and guarded binary comparison and prefix-antichain controls.
tags: []
sources: []
created: 2026-10-20T22:13:18Z
updated: 2026-10-20T22:19:22Z
---

# research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

```sh
uv run --no-sync python \
  wiki/research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/evidence/main.py
```

The default run takes about a minute and ends with `ALL CHECKS PASS`. It
writes no file and reads no cached result. `--quick` reduces the clock,
pin, threading, canonical-return, merged-chain and orbit-segment search
domains, as specified below.
`python -O` leaves every check active, since the checks use the
shared `Checker` and no bare `assert`.

The twenty-four legs are:

1. **The clock witnesses.** Seed 3831 has 12 bits; its first three pd anchors
   are at times 0, 12 and 27 with depths 3, 11 and 6 and clearances 15, 10
   and 7. The anchors and clearances are computed twice, from suffix maxima
   of `B_t = 3a_t - 2t` and from L577's positional pd criterion and closed
   anchor form, and the two lists must agree. The leg checks
   `3L = 81 > 5b + 5N = 70` and `(3L - 5b)/N = 21/2 > 6 = 3V0/5`, so every
   constant in the original trial range fails at `V0 = 10`. A mutation confirms that
   the antecedent fails at `V0 = 11`. The second witness is the retained
   464-bit seed of Failure A4, written out in `main.py`. Its first three pd
   anchors are at times 0, 583 and 986 with depths 13, 400 and 22 and
   clearances 60, 60 and 4, computed both ways; it reaches
   `2^400 * 355169465 - 1` at time 583 and first reaches 1 at time 4375. The leg checks
   `3L - 5b = 638 = 319N`, so every `C < 319` at
   `V0 = 60`, including the trial constant 32, fails. It also checks that the antecedent fails
   at `V0 = 61`, and that the multiplier `3^O_t/2^t` peaks below `2^200`
   at time 983. The seed came from an inverse search; only the seed is
   retained, and every property is recomputed from it.
   Every orbit run fails if 1 is not reached within 100000 steps; the six
   appended cycle steps certify the whole-future pd computations.
2. **The scaled scan.** Over all seeds below 20000, every pd anchor is used
   as a start. For each threshold the leg reports the largest
   `3L - 5b - C_max N`, where `C_max = ceil(3V0/5) - 1`. Only the
   threshold-10 maximum is asserted; it is the seed-3831 witness. Larger
   thresholds are reported, not asserted: the scan is a falsification test
   and certifies nothing at thresholds where it finds no violation.
3. **The block grammar.** Explicit words of the grammar of Lemma G are
   replayed with an all-zero tail, including windows that reach the run
   bound, and their pd anchors must be exactly the block starts with
   clearances in `[V, V + 2]`. The exact counts `W(K - 2, r)` of windows
   with no run of `r` ones give the lower bounds `h > 1/2`, `11/20` and
   `23/40` at `V = 60`, `120` and `240` by integer comparison.
4. **The uniform model.** For threshold 60 and constant 32, the leg finds
   the least bit length within its stated parameter box at which an
   `N = 2` violation has predicted count at least one: 164 bits, with
   depths 12, 124 and 22,
   windows of lengths 156 and 3, and clock 295. It also checks that the
   predicted slack grows by at least 29 over the next 90 bits. This is a
   model computation; it certifies nothing about integers.
5. **The two-place pin.** For every pair of consecutive anchors and every
   pair of consecutive pd anchors on the orbits of seeds below 5000, the
   window carry `kappa_w` is computed from the window's parity word alone.
   The leg checks `0 < kappa_w < 2^tau 3^O`, the window identity
   `2^P m' = 3^R m + kappa_w`, the two-place pin, that a canonical passage
   is exactly the CRT least residue, and the bank form of the dichotomy.
   A mutation to precision `3^(R+1)` must fail somewhere. Pd-to-pd windows
   carrying intermediate odd runs are exercised; consecutive-anchor windows
   are all-even and test the THEOREM U case.
6. **The threading series.** For every pd anchor of the orbits of seeds
   below 1000 (below 200 with `--quick`) used as a start, each partial sum of
   Lemma T is compared exactly, as a fraction, with
   `y(p_J) 2^(p_J) 3^(-O(p_J))`, and its 2-adic valuation must be
   `p_J + delta_J`. Leading gap-one stretches of at least two intervals are
   also checked against the `(2/3)`-series congruence modulo `2^(p_J)`.
7. **Bounded-distance canonical returns.** A canonical first landing is
   fixed by its depth pair, so the leg enumerates every pair
   `(d_0, d_1)` with `d_0 <= 300` (120 with `--quick`) and
   `3 d_1 <= 5 d_0 + 2`, follows the gap-one stretch for up to 60 hops while
   retaining `3d_(l+1)<=5d_l+2` through the penultimate source, and records
   each later canonical passage. Outside the all-ones stretches of
   the 1,2 cycle the list must be exactly three tuples: depths `(4, 2, 6)`
   with `m_0 = 7`, and depths `(4, 1, 2, 3, 4)` and `(5, 1, 2, 3, 4)` with
   `m_0 = 3` and `1`. Each found tuple must have a vanishing sum and meet
   Evertse's condition (12) at exponent `17/20`; dropping the last canonical
   bound must break (12) somewhere; and every two-passage stretch satisfying
   the same depth-ratio restrictions on the orbits of seeds below 5000
   (1000 with `--quick`) must be in the list. The
   leg tests Proposition F's algebra and its hypotheses on a finite range; it
   does not verify Evertse's theorem.

8. **Merged chains.** On the orbits of seeds below 5000 (below 1000 with
   `--quick`), every pair of anchors in a run of gap-one hops is checked:
   the carry `2^P m_(j+h) - 3^S m_j` must equal the sum of its even-step
   unit terms and be at most `h 2^(P-2) 3^(S-1)`, as in Lemma R. Every pair
   meeting condition (M) at `eta = 1/3` must have its source bank below
   `2^P` and above the telescope floor from the start of its run, as in
   Proposition H. The leg reports the spans at which (M) holds, requires
   spans of at least two to occur, and requires pairs whose source bank
   exceeds `2^P`. It also brackets `sqrt(log2 3) - 1` between `0.2589` and
   `0.2590` by exact powers. These finite pairs test the inequalities, not
   the asymptotic span floor.

9. **Integer quotient transport.** For every passage from the first
   anchor to a later anchor, through the first 1, on the named seeds
   5, 7, 13, 17, 25, 27, 3831 and the threshold-60 witness, the quotient
   identity and canonical criterion in the proof map are recomputed.
   The quotient must be nonincreasing as the merged passage grows, and
   both zero and positive quotients must occur. Omitting the terminal
   minus one fails at the pinned seed-13 passage. Every passage meeting
   `tau>=4 bit_length(m)+2d` must satisfy the margin at `eta=1/3`.

10. **Growing shift certificates.** On `d_i=i+4` and
    `d_i=i+4+(binary-popcount(i) mod 2)`, at orders 8 and 12, the exact
    coefficient valuations and uniform-truncation identity of the
    growing-shift attempt are checked. All 448 vectors of truncation
    lengths in its specified boxes are enumerated with exact fractions.
    Every vector must have common content `2^S_h`, the least-length
    denominator exponents are pinned, and the minimum primitive height
    in each box must equal `3^D_h`. These are formal words; no positive
    integer realization or divergent law is inferred from them.

11. **Term-count reach.** For `P = 16, 32, ..., 2048` the greedy algorithm
    writes `2^P - 3^R`, with `R` largest such that `3^R < 2^P`, as a sum of
    numbers `2^a 3^b`. Each result must be a primitive unit equation with
    positive terms, each greedy step must more than halve the remainder,
    and the term counts are pinned at 4, 6, 12, 19, 34, 58, 108 and 197.
    Splitting any one term of the `P = 64` sum must add exactly one term
    and keep the equation. The `epsilon = 1/16` case of Lemma S uses
    `q = 12`: `2^303 < 3^192 < 2^305` and `3^624 > 2^989` certify
    `1/52 < 12 log2(3) - 19 < 1/16`, and for 400 integers `N` in
    `[2^990, 2^991)` some `b = 12j` with `j <= 51` must give
    `2^a 3^b <= N < 2^(1/16) 2^a 3^b`, checked as `2 (2^a 3^b)^16 > N^16`.
    A mutation must find an `N` missed by `j < 10`. The orbit-segment lemma
    is checked on every word of length at most 9 (7 with `--quick`) ending
    with an even step, every `d <= 5` and every odd `m < 256` (64 with
    `--quick`): every solution of the word identity must be an actual orbit
    segment landing at depth `d'`, words beginning with an odd step must
    admit no solution, and a carry that counts earlier instead of later odd
    steps must produce some solutions that are not segments. The finite
    counts illustrate Proposition D; its asymptotic bounds rest on the
    proofs on the reach page.

12. **Ordered carries and the residual family.** Three deterministic
    choices of the windows in the term-count page's explicit block
    family are replayed through 24 blocks. The pd anchors and clearances
    must be exactly the displayed block starts and `30+3 ceil(sqrt(s+1))`
    through the penultimate block; the homogeneous multiplier and even
    counts are checked by integer powers. For `K=240,320,480`, every
    length-`K` factor starting before `T_(floor(K/40)-2)` must be distinct,
    and their number must be at least `K^2/1024`. These finite checks
    illustrate the marked-run proof, not an infinite-word census.
    Four depth lists have positive integer completions constructed by
    exact modular inversion: `(4,2,6)`, the first 12 linear and
    fluctuating depths of leg 10, and the near-critical list
    `(3,5,8,13,21,34,54,86,137)`. Literal shortcut steps must realize
    every depth and gap. All 171 prefix-endpoint/cut pairs check the
    prefix-absorption identity, ordered carry ratios, relative-error
    bounds and nonzero integer remainders. The `(4,2,6)` completion is
    seed 111 with banks `(7,71,5)`. Retaining the original bank after
    moving a cut must fail somewhere.

13. **Bank moments and primitive determinants.** The seed-affine
    determinant of the growing-shift page is constructed over exact
    fractions at orders `2,3,4,6,8,10` on the linear, fluctuating and
    quadratic (`d_i=i^2+4`) depth lists. Evaluating at a second seed
    checks the affine expansion. A strict tail check at `L=4h` makes
    each valuation independent of every hypothetical full realizer.
    The convex-depth formula is checked only on the linear and
    quadratic lists. All 18 triples of primitive valuation, coefficient
    bit length and odd-gcd bit length are pinned; dropping primitive
    normalization must change some valuation. Finite summation by
    parts is checked at `z=1,2/3,4/9`, including its boundary term.
    The finite precision and height comparisons establish no uniform
    irrationality result on irregular depths.

14. **Siegel kernel lattices.** On the linear and fluctuating gap-one
    lists, the seed series `f(q) = sum_k 2^k q^(o_k)` of the Siegel
    certificate page is formed from 400 hops. At `L = 40, 80, 160`
    (`40, 80` with `--quick`) and `M = 2L - floor(L/10)`, the integer
    kernel of the Toeplitz system `[A f]_n = 0`, `L < n <= M`, is
    reduced with python-flint's LLL on a weighted embedding. Every
    reduced vector must solve the system, their rational rank must equal
    their number, and that number must equal the nullity. With `N` the least residue of `-f(2/3)` modulo
    `2^(4L_max + 64)`, every certificate `3^L (N A(2/3) + B_A(2/3))`
    must be an integer divisible by `2^(M+1)`. Adding `2^M` to `N` must
    break this for some vector. `A(2/3)` and `B_A(2/3)` must be
    independent over the reduced basis. Every reduced vector must pass
    `2|A(2/3)| > |R_A(2/3)|`, where the tail of `f` beyond degree `M`
    is bounded by twice its first term, since successive ratios are
    `2(2/3)^d < 1/2`. The best certified floor at the largest level must
    exceed `2^30` (`2^10` with `--quick`). Two rational periodic
    controls, constant depth 3 with seed `-8/11` and the word `(110)`
    with seed `-4`, must be degenerate at the two smallest levels. On
    them the independence test must fail, and the exact geometric-series
    value must satisfy `N + f(2/3) = 0`. The leg prints the rank, the
    basis height range and the floor bits at each level. These are
    finite checks on formal words. They do not test the open
    short-witness hypothesis for any infinite word.

15. **Sparse non-word control.** The positive integer recursion on the
    carry-coefficient page runs through degree 768. Its support must be
    exactly the triangular indices, every injection must lie in its
    stated interval and leave a state divisible by the required power
    of two, and all intervening carries must vanish. The fixed seed
    `N=2` must satisfy the series identity modulo `2^769`. The first
    four nonzero carries are pinned at `1,7,10,28`; the actual-word
    prefix-power condition must fail at degree 3. Replacing that carry
    by the actual gap-one coefficient must break the recurrence's
    integrality. At `L=20,40`, the integral kernel vectors must span
    the rational kernel, satisfy the certificate identities at seed 2,
    and contain a nonzero certificate paying its height lower bound.
    No LLL output is used to certify a minimum height. The asymptotic
    failure of the generic short-witness supplier is proved in prose.

16. **Carry coupling and gap-one coverage.** The 34 literal blocks
    `1^(4s)0(10)^(3s-ceil(sqrt(s)))` test the formula for their odd and
    even counts, the absence of adjacent zeros, the deep pd anchors,
    clearance `10+4 ceil(sqrt(s))` and the interior minimum pd depth
    through block 32. Two extra blocks make the compared finite suffix
    nonterminal; the infinite suffix bound has its separate proof.
    Every length-`K` factor starting before the specified marked-run
    cutoff is distinct at `K=128,192,256`. The dyadic prefix-power rule
    is checked on the fluctuating gap-one word. Its first event has a
    negative two-by-two Hankel minor, rejecting the positive-moment
    repair. At `L=20,M=38`, its
    kernel vectors are transported through `G=(1+f)/(1-q)`. The middle
    gap must remain, and both integer coefficients of the form in the
    original seed must be exactly three times the old ones. Thus this
    operation adds only a common odd factor, with no precision gain.

17. **Orbit-value certificates.** On the actual orbits of the seeds
    `27, 703, 77031, 837799, 3^251, 5^170, 7^140`, the leg builds the
    carries `c_n`, the counts `E_n` and the odd-step values `Y_n` from
    the orbit. It checks Lemma O1 of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/orbit_value_certificate|orbit-value
    page]]: `W_n = 2^(E_n) Y_n/2` is integral, `(2 - 3q)W = N + f`, and
    the truncated seed sum equals both `2(2/3)^n W_n` and the product over
    even times. At `L = 12, 20, 40` (`12, 20` with `--quick`), with
    `s = max(1, floor(L/10))`, every reduced kernel vector must satisfy
    `Lambda_A(N) = 2^(L+1) X_L`, the divisibility of `X_L` by
    `2^(L - s + E_(L-s))` and `|X_L| < 3 H(A) W_L`. Each of the 63 nonzero
    certificates has distinct values up to `t_L` and must obey the floor
    (1) and its orbit-value form. A mutation replaces the values by those of
    the seed `x0 + 2`; the divisibility must then fail for some vector.
    The full-rank congruence lattices `Gamma_T` of Proposition O5 are
    built on the same orbits at `(L, T) = (20, 24), (40, 50), (60, 80)`
    (the last omitted with `--quick`). Each reduced basis must have rank
    `L + 1`, index at most `2^B(T)` and the defining congruences; every
    vector must have `2^T` dividing `X_L`. When the orbit values through
    `t_L` are distinct, every nonzero `X_L` must obey the floor with
    precision `T`. The exact kernel at
    `T = L - s + E_(L-s)` must lie in `Gamma_T`, and the neighbouring
    seed's values must break the divisibility. At the largest pair,
    exactly one reduced vector of seed 27 has `X_L != 0`, and every
    reduced vector of `3^251` does.
    The slack-one screen takes the linear and fluctuating lists of leg 14
    at `L = 40, 80, 120` (`40, 80` with `--quick`) and `M = 2L - 1`. It
    checks nullity two, the kernel equations and rank-two evaluation, and
    reports the heights and the floor (1) divided by `t_L + 1`. The full
    run checks that this floor is below one at `L = 120` on both lists;
    `--quick` checks it at `L = 80` on the fluctuating list only.
    The floor comparisons use exact rational values; displayed logarithms
    play no role in the verdict.

18. **Endpoint-preserving rearrangements.** All words of lengths `1..16`
    (`1..12` with `--quick`) test the even-position carry formula. At
    every length and odd count, the gap-one words must have distinct
    residues modulo `3^O`, and their number must equal
    `binomial(O+1,E)`. Every nonempty set of disjoint adjacent swaps
    on words of lengths `1..9` (`1..7` with `--quick`) tests the signed
    displacement formula and its nonintegrality. The positive seeds
    `2,3` following `0101,1100` must reach the common endpoint `2`;
    dropping the gap-one hypothesis therefore defeats the residue
    injection. The separate finite screen checks that no word through
    length `16` (`12` with `--quick`) has a larger carry in a cell
    containing a gap-one word. This last check is a finite outcome,
    not a theorem of maximality or of infinite non-realizability.

19. **The minimal Padé pair.** On the linear, fluctuating and periodic
    depth-3 lists of leg 14 at `L = 40, 80`, with `M = 2L - floor(L/10)`,
    the leg runs the pair recursion (P) of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/pade_pair_lift|minimal
    Padé pair page]] through order `M + 1`. At every order it checks the
    approximation equations, the monomial determinant `kappa_h q^h` and
    the degree sum `h`. Both nonperiodic lists must be admitted at both
    levels, and their raw pairs must fail the exact comparison
    `3^L H <= 2^(37L/20)`; the periodic control must pass it without
    being admitted. On the linear list through order `77`, at the
    rational seeds `2, 7, -8/11, 5/3`, the two certificates of the pair
    must never both vanish and must satisfy the Cramer identity of
    Theorem M6. At `L = 40` on both nonperiodic lists the leg checks
    Lemma M2's shift span and Lemma M4's saturation: `kappa_h` times
    every saturated kernel vector must be an integer combination of the
    shifts. The index, computed from Gram determinants, must be a square,
    equal to `96100` on the linear list and to four times the square of
    the odd part of `kappa_h` on both. The leg also checks the rank-two
    evaluation, Lemma M3's identity `Z_L = (3q-2) Lambda(L-1, M)` as
    lattices and its height bounds. The integral kernels come from a
    reduced embedding whose transformation is checked unimodular and
    whose nonzero constraint parts are checked independent. At `L = 40`
    and `80` on both lists, the pair must be collinear modulo every odd
    prime of `kappa_h`, with multipliers of degree at most one and a
    relation inside the shift box, as in Lemma M5. At
    `L = 30, 40, 50, 60, 80, 100` on both lists, the largest height of
    the reduced saturated basis must have at most `v2(kappa_(M+1))` bits,
    and `v2(kappa_(M+1))` must lie within four of `E_M`. That comparison
    records an exploratory pattern found after observation. The domain is
    unchanged under `--quick`.

20. **Contents, recurrence overlap and the second endpoint.** On the
    existing linear and fluctuating `L=40,M=76` controls, a unimodular
    Hermite transformation of the transpose of the Toeplitz matrix
    gives maximal-minor gcds `2^158` and `2^148`. The same calculation
    on the shift matrices gives their saturation indices. The
    transformations and both Gram-determinant identities of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/pade_pair_lift|minimal
    pair page]] must hold exactly. Identifying either odd shift index
    with the odd Toeplitz content must fail. A verified unimodular row
    reduction inside the linear word's unsaturated shift lattice must
    already meet the height budget and have rank-two evaluation.
    On both kernels the leg checks the constant `A*G`, its equality
    to `A(1)+B_A(1)`, its dyadic divisibility and size bound; constancy
    must fail somewhere beyond the constrained window. Finally, two
    explicit retained polynomials of degrees `20,21` must annihilate
    the odd-step values of the orbit of `27` on `[20,38]` and
    `[21,40]`, be coprime, and have Bezout degrees `20,19`. Extending
    the first recurrence to `39` must fail. This tests the bare
    overlap inference, not a short-height or divergent-side law.
    These are checks of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/recurrence_gluing|two
    replacement attempts]], with the same domain under `--quick`.
21. **The quadratic certificate with `L+1` constraints.** The words
    are the dense H1 control and a deterministic formal block word
    whose blocks satisfy `3d' - 2tau >= V_j` with growing `V_j`; the
    leg checks those block inequalities. At `L = 20, 30, 40, 60` it
    computes the exact integral kernel of the constraints
    `[A f^2 + B f]_n = 0` for `L < n <= 2L+1` and checks that its Gram
    determinant is at most `4` to the integer row-content sum of
    Theorem Q2. Every row satisfies the intermediate inequalities of
    Corollary Q3 at the slope `E_M/M`, and so does the tail valuation.
    Every LLL basis row must lie below the seed-free budget, the
    evaluation triples must have rank three, and some row or two-row
    sum must meet the sign cone. At the top level the row-content bound
    per unit rank must itself lie below the budget. At `L = 20` on the
    dense control, the planning parameter `K = 38` and the linear
    kernel at `K = 10, 12, 14, 16, 18` must exceed their budgets in
    covolume per unit rank. On the actual orbits of `27` and `31` at
    `L = 45` and of `27` at `L = 50`, every basis certificate must be
    divisible by `2^(M+1+beta)`, and the seed `N + 2` must break this.
    Every row below the exact size bound of Lemma Q1(2) must satisfy
    the realizer relation, with evaluation rank at most two and no sign
    cone row. The leg also checks the evaluation kernel
    `(3q-2) Lambda(L-1, K+1)` at `L = 20`, strict coefficient-height
    decrease on exact division by `3q-2`, and the suffix transport of
    the word series on the orbit of `27`. These are checks of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/quadratic_certificate|quadratic
    certificate page]]; no balance theorem is tested. `--quick` keeps
    `L = 20, 30`.

22. **Quadratic floors and linear selectors.** The eight retained
    vectors in [quadratic_schedule_witnesses.json](assets/quadratic_schedule_witnesses.json)
    cover backward separation, forward separation, escape and the
    near-critical staircase at `L=20,40`. The leg constructs a positive
    realizer of each entire finite prefix and checks every parity and
    anchor depth. On the formal zero-tail completions it checks the
    clearance formulas and preserves the shallow non-pd anchors. Each
    vector must satisfy the kernel equations, sign cone, Q1 congruence
    and size bound. The floor must be the exact smallest positive
    integer satisfying the sign polynomial's modulus inequality,
    below the actual seed and Q5's square-root ceiling. The first
    height arrival through the stated data horizon is recomputed by
    integer powers; changing the seed must break a congruence.
    Six explicit integer dual vectors prove strict positive separation
    of the coefficientwise nonnegative specialization cone at
    `L=10,20,40` on escape and the dense H1 control. No optimization
    solver or search is used to verify them. The Q6 identity is checked
    on the values of seeds `27,31` at `L=12,20`, including signed
    polynomials outside the kernel. Finally, exact integer kernels at
    `L=20,K=38` give evaluation-image gcds four and one on escape and
    the fluctuating word. Their constant evaluations must obey Q7's
    residue congruence, and its height lower bound must exceed the
    proposed real-place allowance. These are checks of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/quadratic_specialization|specialization
    page]]. They establish no asymptotic selector or divergent law.

23. **Two-window progress orders.** The orbits of the seeds below 2000
    (below 500 with `--quick`) run to their first 1 and then through
    `13b+20` periods of the cycle `2, 1`, where `b` is the bit length of
    the largest orbit value. The true clearances must satisfy the recursion of L577(C)
    and the cap `2^Q<=y_e^3`. Labels propagated back from the last anchor
    with its largest capped value must equal the true clearance at every
    anchor beyond the clock horizon of Lemma O1, and an uncapped terminal
    label must change an early one. The leg also checks that the `D3`
    maximum occurs before `15` times the bit length of `y_0`, that
    `5D3>=3Q` between consecutive pd anchors, the binary-weight ledger of
    Lemma O5 at every step with a mutation dropping its `-1`, and the
    floor `s(x)>=d` at anchors. For `d=4, ..., 200` (`4, ..., 60` with
    `--quick`) it builds the zero-tail family of Proposition O4. It
    checks the realized word, the terminal bound `1<=z<3^O`, the clock
    certificate, four whole-future pd anchors with their depths and
    clearances, and the rise of depth, bank, clearance and record margin
    from the first pd anchor to the third. The anchor binary weight must
    rise at `d=4` and at the largest `d`. These are checks of the
    [[research/spine_potential/g1_tower_kill_l527/routes/pd_threading_demand/progress_order|progress-order
    page]]; no count law or divergent statement is tested.

24. **Guarded binary order transport.** At `d=4,8,16,32,64,128`,
    the leg constructs the word carries, lifts the terminal exponent
    modulo `3^O` and checks the congruences and inequalities in O7's
    symbolic positive-realizer construction. It checks the split of
    the third-anchor value into a common binary suffix and the two
    high parts `u` and `2^h`, whose weights differ. It never allocates
    the enormous seed or runs its enormous even tail; their existence
    and whole-future pd labels follow from the written proof. Changing
    either the suffix carry or the terminal residue must break the
    relevant integrality congruence. Four materialized pairs use
    `(d,H0,H1)=(4,66,69),(8,114,121),(16,210,212),(32,402,404)`.
    Both traces must have the four whole-future pd anchors, and the
    source binary subsequence comparison must hold while the
    two-window target comparison fails. For O8, `d=4,16` and
    `j=2,...,9` give sixteen positive controls; all 56 pairs must have
    seed-difference valuation exactly `L+min(j,k)`, so their prefix
    precisions are incomparable. Dropping precision to the common
    word must erase every distinguishing bit. These are finite checks
    of the same progress-order page, not an exclusion of all orders.

The orbit helper stops with an error after 100000 stored values if its
required first visit to 1 has not occurred. Exhausting that cap is not
a successful check. The domains in legs 12, 13, 15, 16, 19, 20, 22 and 24 are
unchanged under `--quick`; legs 14, 17 and 21 drop their largest levels,
and legs 18 and 23 use the smaller domains stated above.

All verdicts are exact integer comparisons. The finite legs test the algebra
of the route page's lemmas, the retained witnesses and the stated formal
certificate boxes. They do not support or
refute any statement about divergent orbits.
