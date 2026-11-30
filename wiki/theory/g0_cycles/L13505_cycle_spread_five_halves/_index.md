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
updated: 2026-11-30T04:28:01Z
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
is a statement about the search, not a claim that no one has one. The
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
