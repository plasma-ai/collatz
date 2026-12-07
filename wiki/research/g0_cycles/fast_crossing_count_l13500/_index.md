---
name: research/g0_cycles/fast_crossing_count_l13500
desc: |
  One route to lower the count of fast crossings of L13500 from
  e^(O(r)) to e^(o(r)), which would lower the order of the ceiling of
  L13501. The route is closed by a missing step, and that is not a
  proof that none exists. Granted an unproved lemma on semistable
  weight systems, the count becomes r^O(1) 4^r, a better constant and
  the same order; the recursion meant to remove the factor is not
  written, because its elimination step loses the bits prime to 6 of
  the eliminated coordinates and nothing keeps the eliminated point
  outside the next exceptional space. The page states what was read
  and not derived, and what would justify a new attempt.
tags: []
sources: []
created: 2026-12-02T07:00:28Z
updated: 2026-12-07T10:55:05Z
---

# research/g0_cycles/fast_crossing_count_l13500

[[research/g0_cycles/_index|..]]

***

## Target

[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500 (tier 0)]]
bounds the number `F(r)` of the crossings of a factor 16 in bit height
that take at most r circuits, on any segment of a positive orbit:
`F(r) <= e^(95 r/2)`.
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0)]]
turns the count into a ceiling. Among M circuits the crossings that
take more than r circuits number fewer than `M/r`, so the number J of
crossings satisfies `J < M/r + F(r)`, and the bit heights of the run
starts grow by a factor below `16^(J+1)`. With `F(r) <= e^(95 r/2)`
this gives a growth of `e^(O(M/ln M))`.

**What a better count would give.** Suppose `F(r) <= e^(o(r))`. For
every `eta > 0` then `F(r) <= e^(eta r)` for large r. Take
`r = floor(ln M/(2 eta))`: `F(r) <= M^(1/2)` and
`J < 2 eta M/ln M (1 + o(1))`. So `J = o(M/ln M)`, and the growth is
`e^(o(M/ln M))`: a lower order than that of L13501. A better constant
in the exponent of `F(r)` changes only the constant of L13501.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0) is such a change]]:
its count is below `r^22 e^(A r + 81)` with `A < 17.66`, and its
ceiling for cycles has a constant below 49 in the place of 1070 at
large m.
[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627 (tier 0)]]
lowers the constant further via shifted anchoring at factor `7/4` and a
3-adic two-profile conservation law (`A < 9.66`, `C < 5.41`, and
`ln K < m ln(log_2 3)` for all `ln m >= 45`), while remaining single
exponential in `r` and of the same order `m / ln m`.

So the target of the route was `F(r) <= e^(o(r))`. It would be the
first change of order in that ceiling. Nothing else on file depends on
it.

## The route, and where it stops

The statements of this section were read once in three working texts
and are not derived here; "Standing" below says what each is.

**The system.** The proof of L13500 gives each crossing with s kept
runs a vector of s positive integers, and applies Theorem 3.1 of
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse and Ferretti (2013)]]
to the coordinate forms at the places infinity and 3 and, at 2, the
sum of the coordinates in place of the first. Call that system of
forms `U_n` in dimension n. The exponential in the count of L13500
comes from the factor `2^(2n)` of Theorem 3.1 and from the count of
exponent profiles.

**The lemma that the route takes as given.** It is not proved, by the
route or by anyone. On `U_n`, take weight systems that are semistable
in the sense of the paper's condition (8.9), at heights
`Q_1 < Q_2 < ...` that are widely separated. Suppose that at each
height the first successive infimum is at most `Q^(-delta)` and that
the k-th is at most `Q^(-gamma)` times the next. Then the number of
heights is below a constant times
`n^6 binomial(n, k)^2 gamma^(-2) ln(4n/gamma)`. The weights may change
from one height to the next; the count of exponent profiles is not
needed.

**Where the lemma can be applied.** Not to the vector of a crossing
itself. With each toll split into two units, semistable weights allow
a saving of at most `G/(r log Q)`, with G the sum of the gaps, which
tends to 0 with the scale. So the count must be made on a quotient.
On `U_n` the exceptional space of any weight system is cut out by sums
over disjoint blocks of indices (Lemma 15.3 of the paper), and the
quotient is the vector of the block sums, in the system `U_p` with p
the number of blocks. A program checked this on all 267 candidate
spaces up to `n = 5`. So one fixed family of systems serves, and the
classes are the pairs of p and of the gap index k.

**The first level, granted the lemma.** Sorting the crossings by the
number of kept runs, the number q of blocks, the gap index and the
scale modulo a period, and applying the lemma in each class:

    F(r) <= r^O(1) max_k binomial(q, k)^2 <= r^O(1) 4^r,        ln F(r) <= 2 ln 2 r + O(ln r).

This is `1.386 r` in the place of the `47.5 r` of L13500 and of the
`17.66 r` of L13550: a better constant, on an unproved lemma, and the
same order. No choice at this level removes
the factor `binomial(q, k)^2`: a profile with half of the infima at
`Q^(-delta)` and half at `Q^(delta)` satisfies every hypothesis of the
lemma.

**The recursion meant to remove the factor.** When the gap index k is
below a fixed share `theta` of p, count by the lemma, at a cost
`binomial(p, k)^2 <= e^(2 H_2(theta) p ln 2)`, which is small in the
exponent when `theta` is. When it is larger, take K points
as small as the first, eliminate `K - 1` coordinates by the minors of
their matrix, and pass to a point of `U_(p - K + 1)`. The recursion
is not written, for two reasons.

- **The elimination step loses too much.** The inequality for the
  vector of minors leaves the new point a saving of
  `sigma - (p - K)` times the number of bits prime to 6 of the
  eliminated coordinates, with `sigma` the saving of the node in bits.
  On coordinates that are units at 2 and 3 the loss is nothing. On a
  quotient, a block that holds two tolls has a sum with more than
  `1.58 d` bits prime to 6, with d the depth of the absorbed run, when
  3 does not divide the second toll. Eliminating such coordinates can
  lose more than the whole saving, and with equal depths and a central
  K it does. The order cannot be reversed: on the split vector, where the coordinates
  are units, the nodes have no semistable weights with a saving that
  is independent of the scale, and eliminating there with the vector
  itself is the passage to the block sums.
- **The eliminated point may lie in the next exceptional space.** A
  block sum of the vector of minors can vanish, and then the point has
  image 0 in the quotient and the hypothesis of the lemma is not
  verified. There are explicit instances at nodes that are not
  semistable. At a semistable node there is neither an instance nor a
  proof that it cannot happen. The paper's results are for points
  outside the exceptional space only.

**Grade: closed by a missing step, not airtight.** The closure holds
for this recursion, and for any recursion on the systems `U_p` whose
reduction is that determinant inequality and whose count is the lemma
on a semistable quotient. It is not a proof that no recursion of this
kind exists. The inequality is an upper bound, with no instance in
which the eliminated point is shown not to be small. The step works on
unit and nearly unit coordinates. And the case of a semistable node in
the second point is undecided.

**What would justify digging here again.** Both of the following.

- A proof that the K smallest points at a semistable node of a
  crossing agree in their parts prime to 6 on `K - 1` coordinates, so
  that those parts divide every minor; or an inequality for the
  elimination on `U_p` that loses `o(sigma)` bits on coordinates that
  are not units.
- A proof that some eliminated point lies outside the next exceptional
  space at such a node.

Without both, nothing has changed. Each is a statement about several
small points of one crossing, and nothing on file gives one.

**Not established, and not to be cited.**

- The lemma itself.
- The constant `2 ln 2`: it is conditional on the lemma.
- A count of "at least `2.6^q/3` classes" for sorting the points
  inside an exceptional space, which one of the texts states. It
  counts subspaces with their labels. Up to the symmetries of `U_p`
  the types of system number `e^(O(sqrt(p)))`.

**No real crossing.** On the orbits of the odd numbers below `2^18` no
run start reaches 16 times the starting bit height, as the evidence of
L13500 records. So no crossing of a factor 16 is on record, and every
check named on this page tests the algebra of the reduction on small
windows and formal shapes, not the range of the theorem.

## Standing

- **Derived here.** The paragraph "What a better count would give".
- **Read once, not derived here.** Everything under "The route, and
  where it stops". It comes from the three working texts below.
- **Not rerun here.** The check programs of those texts.

The three texts are of 2026-12-02, and each has a check program. None
is a filed review. They read the paper in the library's transcription;
the page images were not opened.

- A derivation of the recursion with the lemma granted. Its verdict
  was that the recursion fails at its first elimination step.
- A reading of sections 9 to 11 and 15 to 18 of the paper on one
  vector of a crossing, by Claude Fable 5.2. Its verdict was that
  those sections support the lemma. It did not examine the
  elimination step.
- An adversarial reading of the first text. Its verdict was that the
  failure stands, as a missing step and not as a barrier. It corrected
  four statements of the first text.

## What would reopen the route

The two proofs under "What would justify digging here again", and a
proof of the lemma. All three are needed for a count `e^(o(r))`; the
lemma alone gives the first level and its constant.
