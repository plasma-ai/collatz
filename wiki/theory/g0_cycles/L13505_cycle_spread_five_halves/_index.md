---
name: theory/g0_cycles/L13505_cycle_spread_five_halves
desc: |
  Every nontrivial cycle of the shortcut map has an odd element above
  five halves of its least element, at every length; and for all positive
  integers, n ln 2 - K ln 3 > 2^(-53) K^(-25/6) whenever it is positive.
  Explicit. It raises the factor 12/5 of L2439 and sharpens the bound of
  L2921, using a published bound on primes, two textbook theorems on
  continued fractions and four exact finite computations.
tags: []
sources: []
id: L13505
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and T(x) = (3x + 1)/2 for odd x. A cycle is a finite set of positive
  integers that T permutes cyclically.
  (a) Let z be the least element of a cycle other than {1, 2}. Then the
  cycle has an odd element greater than 5z/2.
  (b) For all positive integers n and K with n ln 2 > K ln 3,
  n ln 2 - K ln 3 > 2^(-53) K^(-25/6). Consequently a cycle other than
  {1, 2} with K odd elements and least element z has
  z < (2^53 / 3) K^(31/6).
  Both clauses are explicit and hold at every cycle length. The proof
  uses two published results as stated: Dusart's bound
  theta(x) - x < x/36260 for the sum theta(x) of ln p over the primes
  p <= x, and Khinchin's Theorems 13 and 19 on continued fractions. It
  also uses four exact finite computations.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-11-30T02:52:10Z
updated: 2026-12-04T06:52:07Z
---

# theory/g0_cycles/L13505_cycle_spread_five_halves

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_proof|_proof]]: Proof that a nontrivial cycle has an odd point above five halves of its
least element, and of the one-sided bound for n ln 2 - K ln 3: the cycle
identities, two signed integrals and their denominators, three size
bounds, the continued fraction of log2 3, the rotation of the ranks, a
first count, the range of at most 2^8192 odd points by a finite tree,
convexity of the normalized points, two bounds on equal pair sums, a
second count, and what the proof does not give.

[[theory/g0_cycles/L13505_cycle_spread_five_halves/evidence/_index|evidence/]]: Exact checks for the cycle spread five halves: the four finite
computations of the proof (least common multiples up to 2^18, bounds
for the integrand on cells, the continued fraction of log2 3 past
2^8192, the tree of least elements below 2^53), the closed forms and
denominators of the two integrals, every integer comparison, model
checks of the rank rotation and of the two pair-sum lemmas, and
controls.

***

## Statement

**The map.** On the positive integers, `T(x) = x/2` for even x and
`T(x) = (3x + 1)/2` for odd x. A **cycle** is a finite set of positive
integers that T permutes cyclically. The cycle `{1, 2}` is the trivial
one.

**Claim.**

- **(a), the spread.** Let z be the least element of a cycle other than
  `{1, 2}`. Then the cycle has an odd element greater than `5z/2`.
- **(b), the one-sided bound.** For all positive integers n and K with
  `n ln 2 > K ln 3`,

      n ln 2 - K ln 3 > 2^(-53) K^(-25/6).

  Consequently a cycle other than `{1, 2}` with K odd elements and
  least element z has `z < (2^53 / 3) K^(31/6)`.

Both clauses are explicit and hold at every cycle length. The proof
uses two published results and four exact finite computations, named
under Standing.

**Standing and dependencies.** Proved, tier 0 (author-recorded), as a
theorem that imports two published results whose proofs the corpus has
not verified. No independent review is on file, and no Lean declaration
covers the claim. The proof uses no claim of the corpus: what it needs
about cycles is proved on the [proof page](_proof.md). It rests on the
following.

- [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1, a bound for the sum of ln p over the primes up to x, valid for every x > 0]].
  It enters Lemma 4.1 only, to bound `lcm(1, ..., h)` for `h >= 2^18`.
  The library holds the statement at read depth *claims checked*: the
  statement was read on the page image, and the proof was read but not
  checked. The proof here needs only the weaker constant 1.000081.
- [[../library/khinchin_continued_fractions/theorem_13|Khinchin's Theorem 13, the lower bound for the error of a convergent]],
  and
  [[../library/khinchin_continued_fractions/theorem_19|Khinchin's Theorem 19, Legendre's criterion]].
  They enter Lemma 6.1 only. The library holds both statements at
  *claims checked; proof not read*.
- Four exact finite computations, which the
  [evidence program](evidence/main.py) reruns: the size of
  `lcm(1, ..., h)` for even h from 4000 to `2^18`; an upper and a lower
  bound for the base of the integrand, on cells of length `1/100`; the
  partial quotients of `log2 3` through the first denominator above
  `2^8192`, of which there are 4748, none above 8228; and a tree of
  least elements below `2^53`, which is empty at depth 41.

**What it says.** Clause (a) is about the shape of a hypothetical
cycle: its odd elements cannot all lie within a factor `5/2` of its
least element. Clause (b) is about numbers only: a power of 2 that
exceeds a power of 3 exceeds it by a definite relative amount. It turns
the smallness of a cycle's margin into a ceiling for its least element
in terms of its number of odd elements.

**The method.** For clause (b), two integrals of one rational function
over `[35, 40]` and `[40, 42]` give small combinations of `ln(4/3)` and
`ln(9/8)` with a common coefficient; the integrand is the one that
Salikhov introduced for `ln 3`, taken as Wu and Wang reproduce it, and
every constant is derived on the proof page. The two integrals have
opposite signs, which settles the case where the integer part of the
combination vanishes. Below `2^8192` the continued fraction of `log2 3`
is used directly.

For clause (a), suppose the odd elements lie in `[z, 5z/2]`. Doubling
those below `2z` puts them in one octave, and in order of size the map
rotates their ranks. Two counts follow, both from the fact that an
endpoint is an integer fixed modulo a power of 3 in an interval shorter
than that power. The first count, with clause (b), puts the least
element above `K^4`; with the continued fraction and a finite tree it
also excludes every cycle of at most `2^8192` odd elements. Above `K^4`
the normalized points form a strictly convex list. A convex list has
few equal pair sums, while paths with one binary choice at each of b
positions have many. That gives the second count, with a smaller
exponent, and it contradicts clause (b) above `2^8192`.

**What must not be concluded.**

- **Not L526.** The claim excludes no cycle except those whose odd
  elements all lie within a factor `5/2`.
  [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526, that the only cycle is the trivial one, stays open]].
- **No wider band by this proof.** The second count meets clause (b)
  only for a factor below about 2.5056. For odd elements in
  `[z, 4z)` every rank has a choice and the saving is lost.
- **No bound on the number of odd elements, and none on the largest
  element.**
- **One side only.** Clause (b) says nothing when
  `n ln 2 < K ln 3`.
- **Not free of imports.** The two published results are used as
  stated.

**Relation to the corpus.** The corpus already held weaker forms of
both clauses, by other proofs.

- [[theory/g0_cycles/L2439_cycle_spread_twelve_fifths/_index|L2439 (tier 0) proves the spread 12/5: the greatest odd element X and the least element m of a nontrivial cycle satisfy 5X > 12m]].
  Clause (a) raises `12/5` to `5/2`. L2439 counts exponent patterns in
  a strip and rests on L2920 and L2921; the proof here uses neither,
  and its deciding step is the count of equal pair sums on a convex
  list.
- [[theory/g0_cycles/L2636_narrow_cycle_exclusion/_index|L2636 (tier 0) proves the factor 2]],
  and
  [[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_index|L2170 (tier 0) bounds the number of odd elements by 2^36 when the ratio is at most 209/100]].
  [[theory/g0_cycles/L368_locked_block_exclusion/_index|L368 (tier 0) excludes a cycle whose odd elements lie in one dyadic block]].
- [[theory/g0_cycles/L2919_explicit_one_sided_log_bound/_index|L2919 (tier 0, with a Lean declaration) proves a one-sided bound with exponent 14/3 from the same three quadratic factors, by elementary bounds on least common multiples]],
  and
  [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 (tier 0, with a Lean declaration) extends it to all sizes with the constant 2^(-18433), and bounds the least element of a cycle by (2^18433 / 3) K^(17/3)]].
  Clause (b) has the exponent `25/6` in place of `14/3` and the
  constant `2^(-53)` in place of `2^(-18433)`; the ceiling for the
  least element has `31/6` in place of `17/3`. The price is the
  published bound on primes, which bounds least common multiples more
  sharply than the elementary bound of L2919; L2919 needs no published
  estimate.
- [[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920 (tier 0, with a Lean declaration) holds a certificate that every partial quotient of log2 3 after a denominator up to (5/2) 2^327680 is below 2^32]].
  The certificate here covers a shorter range, to `2^8192`, with the
  sharper ceiling 8228 that the proof needs; it is computed by this
  claim's own program and was not compared with L2920's.
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) gives the two-sided measure with exponent 14.3 from Rhin's published Proposition]].
  Clause (b) is one-sided and sharper.
  [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (tier 0) is the product identity of a cycle]],
  which Lemma 2.1 proves again in the form used.
- [[theory/g0_cycles/L2914_unguarded_integral_return_fold/_index|L2914 (tier 0) has a rotation of ranks for a class of cycles confined below four times a power of 2]].
  The rotation of section 7 is for every cycle whose odd elements lie
  in `[z, 4z)`.
- [[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1, conditional on a published Subspace theorem)]]
  bounds the number of odd elements of a cycle in `[z, 5z)` for large
  z, with no effective threshold. Clause (a) is explicit and excludes
  the narrower band at every size.

**Relation to the literature.** The factor 2 is in print.
[[../library/knight_2026_high_cycles/theorem_5_4|Knight's Theorem 5.4 states that no high cycle consists of integers]];
L2636's card explains how a cycle whose odd elements lie within a
factor 2 has the parity word of that theorem. For this card the
library's page for the theorem was read, with its statement and
definitions; the paper's proof was not verified. A literature search
made through 2026-11-29 found the factor 2 and no larger factor. That
is a statement about the search, not a claim that no one has one. One
precedent is not compared here: a paper of Cox, Ghosh and Sultanow
(2022), which a search for this statement reported as bearing on the
ratio of the odd extrema of a cycle. The corpus holds no card for it,
so this card asserts nothing about what it proves. A small control
shows that clause (a) needs integers already between the factors 2 and
`5/2`: the odd points `283/13`, `431/13`, `653/13`, `493/13`,
`373/13`, in this order, form a rational cycle with halving exponents
1, 1, 2, 2, 2 and spread `653/283 = 2.3074...`. The
construction of clause (b) follows Salikhov's for the irrationality
measure of `ln 3`, which the proof takes from
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu and Wang's paper of 2014]].
Their Theorem 1 gives the exponent `4.1163051 + eps` for the same
linear form at sizes above a threshold `H_0(eps)` that is effectively
computable and not printed. Clause (b) has the larger exponent `25/6`
on one side only, with every constant stated and no threshold.

**How to verify.** Read the [proof page](_proof.md): clause (b) is its
sections 3 to 6, clause (a) its sections 7 to 12. The four steps
marked Certificate are finite computations. Then rerun the evidence
from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13505_cycle_spread_five_halves/evidence/main.py

The run takes a few seconds. It recomputes the four certificates,
checks the closed forms and denominators of the integrals at four
orders, every integer comparison of the proof, the combinatorial parts
of the rank rotation on model data, and controls on rational cycles and
on `3x - 1`. The [evidence page](evidence/_index.md) says what the
checks can and cannot show.

## Roadmap

No mathematical gap is known in the proof as written. Three things stay
on record. The claim stands at tier 0 until an independent review of
this text is filed. It imports two published results whose proofs the
corpus has not verified. And the proof stops at the factor `5/2`: a
cycle whose odd elements lie in `[z, 4z)` is not excluded, and whether
this method can pass about 2.5056 is open.

**Reports on the band `[z, 4z)` and on one octave.** *Reports, not
derived here.* None is part of the claim, and none changes what the
claim excludes. The notation is that of the [proof page](_proof.md),
where eta is `Lambda / ln 2`.

- **Each octave is occupied.** Assume that every positive integer
  below `2^68` reaches 1. If all K odd points of a cycle other than
  `{1, 2}` lie in `[z, 4z)`, for a real `z > 0`, then more than
  `K/20` of them lie in `[z, 2z)` and more than `K/20` in
  `[2z, 4z)`. A second reader judged and repaired it: without the
  exclusion the cycle `{1, 2}` is a counterexample, with one odd
  point in the lower octave and none in the upper at `z = 1`, and
  that reader supplied the proof, which weights each word of tolls
  by the number of copies of the less frequent toll in it, in the
  place of the count of Lemma 8.3.
- **One uniform inequality is refuted.**
  [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1, on a published Subspace theorem), clause (c), has `K <= (4z)^0.499` for a cycle whose odd points lie in `[z, 4z)`, for z above a threshold that is not effective]],
  so with Lemma 2.1 (iii) the proposed inequality
  `Lambda >= (4/3) K^(-501/499)`, for all n and K from an explicit
  point on, would exclude those cycles. It is false: at the
  convergent `p/q` of alpha with index 1179, counted from the integer
  part as index 0, q has 2018 bits, the next partial quotient is 565,
  and a second reader encloses `q Lambda` between `1/1000` and
  `1/800`; that reader was not given the text of the inequality, so
  it confirms these figures and not the formula. The figures refute
  the formula: at `K = q < 2^2018` one has `q^(2/499) < 2^8.09 < 273`,
  so its right side exceeds `1/(205 q)`, and `Lambda < 1/(800 q)`.
- **A reported limit of reweighting is refuted; the search behind it
  stands as a narrower statement.** A search over reweightings of the
  integrand of clause (b) was reported to give no exponent better
  than `25/6`, and that conclusion is refuted. A second reader, who
  had neither the weights nor the table, judged it false: it reports
  that the two cases of the proof already give the exponent
  `179/43`, and one unequal weighting `833/200`, both below `25/6`;
  neither bound is derived or filed here, and clause (b) stands as
  stated. A later second reader had the working text of the search
  and its program, and judged that the search stands as what that
  text asserts, which is less. The search takes the 2,156 integrands
  `f(s) = (s - 49)^i (s - 25)^j s^l/(1225 - s)^d` with
  `1 <= i, l <= 7`, j in `{1, 3, 5, 7}` and `1 <= d < N = i + j + l`.
  Each is used as in the proof: odd powers `f^m`, the clearing factor
  `70 Q^m lcm(1, ..., H m)` with `H = max(d, 2(N - d))` and
  `Q = 58800^d/gcd(58800^d, 1176^i 1200^j 1225^l)`, and a bound for
  the residue on a circle about 0. Let D, A and U be upper bounds for
  the exponential rates in m of that factor, of the maximum of
  `|f|` on the best circle, and of the two integrals. The method
  gives a bound only when `D U < 1`, and then the exponent
  `1 + ln(D A)/ln(1/(D U))` for the approximation of alpha by
  rationals, one more than the exponent of clause (b). The
  statement: for 1,685 of the integrands `D U >= 1` always, and for
  each of the other 471 that exponent is above 5 whenever
  `D U < 1`. So none reaches the exponent
  `ln 3/ln(5/4) = 4.9233...` that the text set as its aim. This
  agrees with the two exponents above: `222/43` and `1033/200` for
  the approximation by rationals, both between 5 and `31/6`. The
  argument is three lower bounds and a count. `D > Q (27/10)^H`,
  because the logarithm of `lcm(1, ..., h)` is asymptotic to h, which
  [[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/theorem_5_2|the two-sided bounds of Dusart for the sum of `ln p` over the primes, held in the library as a statement, give]],
  and `e > 27/10`. At the negative real point of a circle,
  `|f| >= (1176 + V)^N/V^d` for some `V > 0`, whose least value is
  `A_0 = 1176^(N-d) N^N/(d^d (N - d)^(N-d))`, so `A >= A_0`. And
  `U >= U_0`, the larger of `|f(53/5)|` and `|f(39)|`. With
  `D_0 = Q (27/10)^H`, 1,685 integrands have `D_0 U_0 >= 1`, and
  each of the other 471 has `D_0 A_0 (D_0 U_0)^4 > 1`, the least
  value being `1.3049...` at `(i, j, l, d) = (1, 1, 1, 2)`; since
  `D A (D U)^4` increases with D, A and U, the exponent is above 5.
  The two bounds for A and U and the count were derived and
  recomputed for this item; the integrality behind the clearing
  factor and the form of the exponent are the reader's, who checked
  the cleared coefficients of every integrand at `m = 1, 3`. The
  statement is about this family, this clearing factor and this
  circle. A smaller common denominator, cancellation in the residue
  or another contour is outside it, and it gives no lower bound for
  the irrationality exponent of alpha.
- **Rational cycles in one octave with many odd points.** For
  infinitely many coprime n and K there is a rational cycle whose K
  odd points lie in `[z, 2z)`, with denominator `2^n - 3^K`, with K of
  the order of `z^(20/39)` and with `K eta` tending to infinity.
  Section 13 of the proof page has two single rational cycles as
  controls; this is a family, with an exponent above `1/2`, and no
  second reader has read it.
- **A test for a convergent.** Let n and K be coprime with `K >= 2`
  and `n/K > alpha`, and let u be the integer with `1 <= u < K` and
  `u n = 1 (mod K)`; then `n/K` is a convergent of alpha exactly when
  `(K + u) eta < 1`. No second reader has read it.
- **A ceiling for z in a certified range.** Lemma 6.1, used with the
  certificate of
  [[theory/g0_cycles/L2920_dyadic_prv_cycle_exclusion/_index|L2920 (tier 0, with a Lean declaration), that every partial quotient of alpha after a convergent of denominator at most `(5/2) 2^327680` is below `2^32`]],
  and Lemma 2.1 (iii) give `z < 2^31 K^2` for every cycle other than
  `{1, 2}` with `K <= (5/2) 2^327680`. With L13503 (c), a cycle in
  that range whose odd points lie in `[z, 4z)` has z below the larger
  of that clause's threshold and `2^16500`; this is a deduction that
  no one has read.
