---
name: theory/g2_divergence/L13504_wide_band_endpoint_count
desc: |
  The endpoint count of L13503 for wider bands. For bands [L, 5L) the
  odd-clock paths of length ceil((4/3) log3 Y) that stay near height Y,
  with few steps outside one band, have at most Y^(0.4995 + eta) distinct
  endpoints near Y, so an orbit with distinct values cannot spend about
  sqrt(X) consecutive odd steps almost wholly in such bands; for bands
  [L, 8L) the exponent is 0.6204. Asymptotic and not effective; it rests
  on a published Subspace theorem and on an exact finite count.
tags: []
sources: []
id: L13504
statement: |
  For an odd positive integer z put O(z) = (3z + 1) / 2^(v2(3z + 1)). A
  path of length n is a sequence z_0, ..., z_n of odd positive integers
  with z_(i+1) = O(z_i). Let R be 5 or 8. A band system of width R is a
  finite list of reals L_1 < ... < L_J with L_1 >= 1 and
  L_(j+1) >= 2 R L_j; its bands are the intervals [L_j, R L_j), U is
  their union, and it is below X when R L_J <= X. A step of a path is
  bad when its two values lie in no common band. Put alpha = log2 3,
  d_5 = 285 / (360 alpha) = 0.49948... and
  d_8 = 354 / (360 alpha) = 0.62041....
  (a) For each R and every eta > 0 there are reals rho > 0, eps > 0 and
  Y_0 such that, for every real Y >= Y_0 and every band system of width
  R, with k = ceil((4/3) log3 Y): the paths of length k whose values all
  lie in [Y^(1-rho), Y^(1+rho)] and that have at most eps k bad steps
  have at most Y^(d_R + eta) distinct endpoints z_k in [Y, 2Y).
  (b) For each R, every real sigma with d_R < sigma <= 1 and every
  c > 0 there are delta > 0 and X_0 such that, for every real X >= X_0
  and every band system of width R below X: if N >= c X^sigma
  consecutive values of an orbit of O are pairwise distinct, then more
  than delta N of them lie outside U. For R = 5 this includes
  sigma = 1/2.
  (c) There is z_0 such that, if O permutes cyclically a set of K odd
  positive integers that all lie in [z, 5z), for a real z >= z_0, then
  K <= z^0.4998 and K (n - K alpha) < z^(-0.0004), where n is the sum
  of v2(3x + 1) over the set.
  No threshold is effective, and nothing is asserted at any explicit
  size. The proof uses the finite-place rational Subspace theorem with
  two variables and the places infinity, 2 and 3, as published, and an
  exact finite computation.
  [map: odd-point Syracuse map]
status: proved
tier: 1
depends_on: []
created: 2026-11-30T02:06:34Z
updated: 2026-12-04T03:54:25Z
---

# theory/g2_divergence/L13504_wide_band_endpoint_count

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13504_wide_band_endpoint_count/_proof|_proof]]: Proof of the endpoint count in bands of width five and eight: three
labels and the affine identity, clean edges, phases and their records,
words, charts and carries, the finite certificate at block length 120,
the records of a path and their number, a separation lemma from the
finite-place Subspace theorem in two variables, the four pieces and
their sizes, the energy of a piece through blocks, the count and its
exponent, the sampling clause, the cycle clause, and what the proof
does not give.

[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/_index|evidence/]]: Exact checks for the endpoint count in bands of width five and eight:
the finite certificate of the proof, E_3 below 2^285 and 2^354 on every
phase cell at block length 120, by a recurrence over carries; the same
count by a second recurrence and by direct enumeration on short
records; the exponents in ball arithmetic; the three-label identity on
true paths; a carry example; and controls.

***

## Statement

**The odd map.** For an odd positive integer z put

    O(z) = (3z + 1) / 2^(v2(3z + 1)),

the next odd value of the orbit of z. A **path** of length n is a
sequence `z_0, ..., z_n` of odd positive integers with
`z_(i+1) = O(z_i)`.

**Bands.** Let R be 5 or 8. A **band system of width R** is a finite
list of reals `L_1 < ... < L_J` with

    L_1 >= 1,    L_(j+1) >= 2 R L_j.

Its **bands** are the intervals `[L_j, R L_j)`, and U is their union.
Consecutive bands are at least one octave apart. The system is **below
X** when `R L_J <= X`. A step of a path is **bad** when its two values
lie in no common band.

**The exponents.** Put `alpha = log2 3` and

    d_5 = 285 / (360 alpha) = 0.49948...,
    d_8 = 354 / (360 alpha) = 0.62041... .

**Claim.**

- **(a), the count.** For each R and every `eta > 0` there are reals
  `rho > 0`, `eps > 0` and `Y_0` such that the following holds for every
  real `Y >= Y_0` and every band system of width R. Put
  `k = ceil((4/3) log3 Y)`. The paths of length k whose values all lie
  in `[Y^(1-rho), Y^(1+rho)]`, and that have at most `eps k` bad steps,
  have at most `Y^(d_R + eta)` distinct endpoints `z_k` in `[Y, 2Y)`.
- **(b), residence.** For each R, every real `sigma` with
  `d_R < sigma <= 1` and every `c > 0` there are `delta > 0` and `X_0`
  such that the following holds for every real `X >= X_0` and every
  band system of width R below X. If `N >= c X^sigma` consecutive
  values of an orbit of O are pairwise distinct, then more than
  `delta N` of them lie outside U. For `R = 5` this includes
  `sigma = 1/2`.
- **(c), cycles.** There is `z_0` such that, if O permutes cyclically a
  set of K odd positive integers that all lie in `[z, 5z)`, for a real
  `z >= z_0`, then `K <= z^0.4998` and
  `K (n - K alpha) < z^(-0.0004)`, where n is the sum of `v2(3x + 1)`
  over the set, that is the number of points of the corresponding cycle
  of the shortcut map.

No threshold is effective, and nothing is asserted at any explicit size.
The proof uses one published theorem and one exact finite computation,
both named under Standing.

**Standing and dependencies.** Proved, tier 1, as a theorem conditional
on one published theorem whose own proof the library has not verified.
On 2026-11-30 a fresh-context reviewer (Claude Opus 5.5), not the
author and given only its assignment, the review contract and a frozen
extraction of this claim, was charged to refute it and returned the
verdict **refutation-failed**. A separate fresh-context grader (Claude
Opus 5.5), distinct from the author and the reviewer, graded the report
**pass**, accepted that verdict and asserted tier 1 as of 2026-11-30 on
the conditions its grade lists.
[[theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim. No Lean
declaration covers the claim. The proof uses no claim of the corpus:
every identity it needs is proved on the [proof page](_proof.md). It
rests on two things outside its own text.

- [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem, which confines the integer vectors of a small product of linear forms to finitely many subspaces]].
  It is used once, with two variables, the places infinity, 2 and 3,
  the forms `x` and `x - y` at infinity and `x` and `y` at 2 and at 3,
  on integer vectors that need not be primitive; section 6 of the proof
  page states the theorem and checks these hypotheses. The library holds
  the statement at read status *claims checked*, compared with the page
  image of its source; the proof of the theorem is not verified in the
  corpus.
- An exact finite count, the certificate of section 4 of the proof page:
  a number `E_3` of coincidences among the label words of a block of 120
  steps is below `2^285` for width five and below `2^354` for width
  eight, on every one of the 242 and 121 cases that can occur. The
  [evidence program](evidence/main.py) computes it in exact integers.
  The exponents `d_5` and `d_8` are these two bounds divided by
  `360 alpha`. The reviewer and the grader each recomputed it by a
  program of a different structure; the grader's agrees with the
  evidence program on every case, value by value.

**What the tier does not cover.** The published theorem is assumed as
the library states it; neither the review nor the grade verified its
proof. The tier covers the reviewed text only: the statement field, the
Statement section, the proof page and the evidence as they were read.
It does not cover the other paragraphs of this page, among them the
paragraphs on the corpus and on the literature. Neither the reviewer
nor the grader could check what section 12 of the proof page says about
L13503 and about seeds that are not integers; those remarks are marked
there as outside the claim. The tier says nothing at any explicit size:
the review found that one step of the proof fails at `Y = 3^27`, which
the proof allows below its threshold, and that one explicit inequality
of the proof, at the most favourable tolerance it allows, first holds
only near `log2 Y = 6080`. The threshold that is not effective comes on
top of that.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-30; the record keeps a snapshot. The statement field is
unchanged. The grade gave five corrections, each word for word and none
in the statement field, and called all of them optional. All five are
made, and no other reviewed text has changed:

- proof page, section 3: the least gap between cuts is said to depend
  on the width as well as on the length;
- proof page, section 4: the two-site example of carries is said to
  have a record that occurs only at width 8;
- proof page, section 12, "Other widths": the constant c is rescaled to
  `c 5^(-sigma)`, and for width eight X becomes `8X` and c becomes
  `c 8^(-sigma)`;
- evidence index, item 6: the paths are said to start in a band of one
  of the two band systems.

No line of the evidence program changes.

**What it says.** L13503 counts endpoints for bands that cover two
octaves. This claim does the same for bands of width five, which reach a
quarter of the way into a third octave, and of width eight, which cover
three. Clause (a) counts the odd numbers near Y that end a stretch of
about `0.841 log2 Y` odd steps staying near height Y and, apart from a
few steps, inside bands. For width five there are fewer than the square
root of Y, by a very small power; for width eight the exponent is about
0.62. Clause (b) turns the count into a statement about one orbit, with
no restriction on how high its excursions outside the bands go. Clause
(c) is the count on a cycle that lies in one band `[z, 5z)`.

**The method.** It is that of
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1, conditional on the same published theorem)]]:
labels for the octave of each value inside its band, an affine identity
that makes the endpoint a least residue modulo a power of 3, four
interior pieces of the path, the published theorem to turn agreement of
rounded sums into equality of integers, and a fourth moment. Two things
are new with a third label. The tolls are 4, 2 and 1, and equal sums of
two tolls no longer force equal tolls position by position: carries
pass along the path. So the count of coincidences is not a closed
formula; it is computed exactly, over the carries, on blocks of 120
steps, and it must be taken modulo `3^120`, not as an equality of
integers, because a carry can enter a block from its right. And a step
between bands can now have advance `-1`, which the identities absorb in
a factor 4.

**What must not be concluded.**

- **Nothing at any explicit X, Y or z.** The thresholds are not
  effective, and the tolerances `rho` and `eps` of clause (a) are very
  small. The same proof step fails at every computable size for L13503,
  as that claim's review found.
- **The margin at width five is thin.** `1/2 - d_5` is about 0.00051.
  It rests on `E_3 < 2^285`, where the largest value is about
  `0.947 * 2^285`, and on `2^285 < 3^180`.
- **Width eight does not reach the square root.** For `R = 8` clause
  (b) holds only for `sigma` above 0.6204.
- **Not L528, and no conjunct of it.** As with L13503, clause (b)
  excludes one pattern of slow growth for every orbit with distinct
  values, whatever its depths. No reduction of
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the open claim on bounded-depth subsequences of a divergent orbit]],
  to residence in bands is on file.
- **Not that a cycle in a band of width five is impossible.** Clause
  (c) bounds its number of odd values.
- **Not unconditional.** The published theorem is imported as stated.

**Relation to the corpus.** L13503 is the case of width four, with
another clock and with no restriction on the intermediate values; its
proof needs no finite computation. Its clause (b) is quantitative,
`N <= 2 X^0.499 + ...`; clause (b) here is stated with constants that
the proof does not make explicit. A union of bands of width four with
lower edges a factor 10 apart is covered by both claims; this one adds
the bands up to width five and, with the weaker exponent, up to width
eight.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0) bounds the number of values at most V of a divergent orbit by a multiple of V^(19/20)]],
without any hypothesis on where the values lie. For clause (c),
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1) gives every cycle a margin below 1/4, given the verification below 2^68]].

**Relation to the literature.** The literature search reported on
L13503's card, made through 2026-11-29, covered this statement as well
and did not find it. That is a statement about the search, not a claim
that no one has it. The nearest result that was read is the same,
[[../library/garcia_tal_1999_dossier/_index|Garcia and Tal's Theorem 1]],
a power saving for the visits of one orbit to any interval, with
exponents that are not explicit. The sources that L13503's card lists as
not read were not read for this claim either.

**How to verify.** Read the [proof page](_proof.md): clause (a) is its
sections 1 to 9, the finite count enters in section 4 and the published
theorem in section 6 only. Then rerun the evidence from the repository
root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13504_wide_band_endpoint_count/evidence/main.py

The full run takes about a minute. It recomputes the finite
count on every case, checks it against two other ways of counting on
short blocks, checks the exponents in ball arithmetic and the
identities on true paths, and runs controls. Apart from the finite
count, no computation tests the claim; the
[evidence page](evidence/_index.md) says what the checks can and cannot
show.

## Roadmap

No mathematical gap is known in the proof as written, and the review
found none. Three things stay on record. The claim is conditional on a
published theorem whose proof the corpus has not verified. Its
thresholds are not effective. And at width eight the exponent 0.6204 is
above `1/2`: whether residence of length about `sqrt(X)` in bands of
width eight can be excluded is open.

**Width eight in another claim.** With pd times and H1 as
[[theory/spine_potential/L527_g1_tower_kill/_index|L527 defines them for the shortcut map]],
[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|L13569 (tier 0, author-recorded) settles the question above for an orbit with H1 and says what is left without it]].

- *Width eight under H1.* By clause (a) of L13569, on an orbit with
  H1 a stretch of N consecutive odd values with at most `N/20` of them
  outside a band system of width 8 below X has
  `N <= 12 log2(X + 1) + 20 K_0 + 108`, where `K_0` is the number of
  odd pd times of depth at most 6, finite by H1.
- *Width eight on any orbit.* By clauses (b1) and (b2) of L13569, a
  stretch of `N >= c sqrt(X)` consecutive distinct odd values, almost
  all in the bands, has more than `lambda N` values that are pd of
  depth exactly one, for each
  `lambda < (alpha/2 - 67/120)/4 = 0.0585...`, and at least `N/20`
  such values at which the halving sums of the n steps before and the
  n steps after differ, for every shift, at more than `n/10` indices.
  So the open question above is equivalent to its restriction to such
  stretches. Clause (b2) is conditional on a published bound, through
  L328.

**Reported, not derived here.** The items below are reports on
[[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|the page on the count of this claim at width eight, which gives each statement with its argument and says what stands behind it]].
None is a claim, none has a tier, and none changes this card's
statement or standing.

- *The limit of this count.* With `h = 133/120`, the estimate of this
  proof (four pieces, a fourth moment for each, and the size test of
  Lemma 7.1) gives no exponent below `(4h/alpha - 1)/3 = 0.59904...`
  at width eight, at any clock and for any lengths of the pieces. So
  it cannot reach `1/2`, and `d_8 = 0.62041...` is close to its limit.
  An estimate that uses the four pieces jointly is not covered. A
  second reader judged the write-up correct as written.
- *A lower bound at a shorter clock.* For arbitrarily large X the one
  band `[X/8, X)` holds at least `X^(133/(120 alpha) - o(1))`
  endpoints of clean paths of `floor(log3(X/4))` steps, three quarters
  of the clock of clause (a); the exponent is `0.69928...`. So no
  count of endpoints at that clock excludes residence of length about
  `sqrt(X)`. This does not conflict with clause (a), which counts at
  the longer clock. A second reader judged the write-up correct as
  written; it rests on a computed count whose program is not in the
  repository.
- *Heights, and a next lemma.* If `N >= c sqrt(X)` consecutive
  distinct values have `o(N)` outside bands of width eight, then for
  each `tau < 30 alpha/59 = 0.80591...` only `o(N)` of them are at
  most `X^tau`; the argument uses clause (a) and section 10 of the
  proof page. A bound `P^(1/2 - delta)`, with `P = 3^n`, for the
  integers that pass two residue tests at one middle value, against
  the n steps before it and the n steps after it, would exclude such
  stretches; the corpus has no proof of that bound. A second reader
  judged the consequence correct and the lemma correct as a sufficient
  condition.
- *Precedents.* The paragraph on the literature above does not name
  two published counts of numbers confined to an interval or to a set
  of digits, by Flatto, Lagarias and Pollington (1995) and by Abram
  and Lagarias (2014). That research page names them with the
  library's pages for their theorems.
