---
name: theory/g2_divergence/L13503_fourfold_band_endpoint_count
desc: |
  For large X, the odd-clock paths of length ceil(0.7 log2 X) that start
  and end in a union of separated bands [L, 4L) below X, with few steps
  outside one band, have at most X^0.499 distinct endpoints. So an orbit
  with distinct values cannot spend about sqrt(X) consecutive odd steps
  almost wholly in such bands, and a cycle inside one band [z, 4z) has at
  most (4z)^0.499 odd values. Asymptotic, with a threshold that is not
  effective; it rests on a published Subspace theorem.
tags: []
sources: []
id: L13503
statement: |
  For an odd positive integer z put O(z) = (3z + 1) / 2^(v2(3z + 1)). A
  path of length n is a sequence z_0, ..., z_n of odd positive integers
  with z_(i+1) = O(z_i). For a real X >= 2, a band system below X is a
  finite list of reals L_1 < ... < L_J with L_1 >= 1, L_(j+1) >= 8 L_j
  and 4 L_J <= X; its bands are the intervals [L_j, 4 L_j) and U is their
  union. The step of a path from z_i to z_(i+1) is clean when both
  values lie in one band, and exceptional otherwise. Put
  k = ceil((7/10) log2 X) and, for eps > 0, let E(X, U, eps) be the set
  of the endpoints z_k of the paths of length k with z_0 and z_k in U and
  with at most eps k exceptional steps; the other values of such a path
  are not restricted. There are reals eps_0, with 0 < eps_0 <= 10^-4, and
  X_0 such that, for every real X >= X_0 and every band system below X:
  (a) E(X, U, eps_0) has at most X^0.499 elements.
  (b) If z_0, z_1, ... is an orbit of O with pairwise distinct values,
  in particular one that tends to infinity, and at most eps_0 N / 16 of
  N consecutive indices have their value outside U, then
  N <= 2 X^0.499 + 2k + 2J / eps_0.
  (c) If O permutes cyclically a set of K odd positive integers that all
  lie in [z, 4z), for a real z >= X_0 / 4, then K <= (4z)^0.499 and
  K (n - K log2 3) < 2 z^(-0.002), where n is the sum of v2(3x + 1) over
  the set.
  X_0 is not effective, and nothing is asserted at any explicit X. The
  proof uses the finite-place rational Subspace theorem with two
  variables and the places infinity, 2 and 3, as published.
  [map: odd-point Syracuse map]
status: proved
tier: 1
depends_on: []
created: 2026-11-29T23:41:52Z
updated: 2026-12-04T03:27:45Z
---

# theory/g2_divergence/L13503_fourfold_band_endpoint_count

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof|_proof]]: Proof of the endpoint count in fourfold bands: the labels and the affine
identity, the least residue, the advances of a clean block and their
schedules, records and their number, the label strings of a piece, the
small endpoints, a separation lemma from the finite-place Subspace
theorem in two variables, the four pieces and their numerators, the
fourth moment, the target bins, the exponents and the order of choices,
the sampling clause, the cycle clause, and what the proof does not give.

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/_index|evidence/]]: Exact checks for the endpoint count in fourfold bands: the constants
and exponents in ball arithmetic, the clock window, the local counts 6
and 15, the schedule facts and identities on true paths with and
without exceptional edges, pinned endpoint counts, the table of a fixed
schedule, the energies of the four pieces, an admissible tolerance, and
controls, among them the failure of the energy bound at X = 2^48.

***

## Statement

**The odd map.** For an odd positive integer z put

    O(z) = (3z + 1) / 2^(v2(3z + 1)),

the next odd value of the orbit of z. A **path** of length n is a
sequence `z_0, ..., z_n` of odd positive integers with
`z_(i+1) = O(z_i)`.

**Bands.** For a real `X >= 2`, a **band system below X** is a finite
list of reals `L_1 < ... < L_J` with

    L_1 >= 1,    L_(j+1) >= 8 L_j,    4 L_J <= X.

Its **bands** are the intervals `[L_j, 4 L_j)`, and U is their union. A
band covers two octaves, and consecutive bands are at least one octave
apart. The step of a path from `z_i` to `z_(i+1)` is **clean** when
both values lie in one band, and **exceptional** otherwise.

**The counted set.** Put `k = ceil((7/10) log2 X)`. For `eps > 0` let
`E(X, U, eps)` be the set of the endpoints `z_k` of the paths of length
k with `z_0` and `z_k` in U and with at most `eps k` exceptional steps.
The other values of such a path are not restricted: they may lie outside
U and above X.

**Claim.** There are reals `eps_0`, with `0 < eps_0 <= 10^-4`, and `X_0`
such that the following hold for every real `X >= X_0` and every band
system below X.

- **(a), the count.** `E(X, U, eps_0)` has at most `X^0.499` elements.
- **(b), sampling.** Let `z_0, z_1, ...` be an orbit of O with pairwise
  distinct values; an orbit that tends to infinity is one. If at most
  `eps_0 N / 16` of N consecutive indices have their value outside U,
  then

      N <= 2 X^0.499 + 2k + 2J / eps_0.

- **(c), cycles.** If O permutes cyclically a set of K odd positive
  integers that all lie in `[z, 4z)`, for a real `z >= X_0 / 4`, then
  `K <= (4z)^0.499` and `K (n - K log2 3) < 2 z^(-0.002)`, where n is
  the sum of `v2(3x + 1)` over the set, that is the number of points of
  the corresponding cycle of the shortcut map.

`X_0` is not effective, and nothing is asserted at any explicit X. The
proof uses one published theorem, named under Standing.

**Standing and dependencies.** Proved, tier 1, as a theorem conditional
on one published theorem whose own proof the library has not verified.
On 2026-11-30 a fresh-context reviewer (Claude Opus 5.5), not the
author and given only its assignment, the review contract and a frozen
extraction of this claim, was charged to refute it and returned the
verdict **refutation-failed**. A separate fresh-context grader (Claude
Opus 5.5), distinct from the author and the reviewer, graded the report
**pass**, accepted that verdict and asserted tier 1 as of 2026-11-30 on
the conditions its grade lists.
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/verify/refutation_review/_index|The filed record]]
holds the report, the grade and their programs. The reviewer and the
grader were each shown, unasked, a general instruction file for agents
that carries no mathematics and nothing about this claim. One exposure
is on the record: the library's page for the published theorem was
given to the reviewer whole, and it carries, beside the statement, a
paragraph on how this claim's proof applies the theorem and a paragraph
on three other claims. The grade rules that this was excluded material
and that the exposure is immaterial, since the first paragraph restates
section 7 of the proof page and the report uses neither. No Lean
declaration covers the claim. The proof uses no claim of the corpus:
every identity it needs is proved on the [proof page](_proof.md). It
rests on
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|the finite-place rational Subspace theorem, which confines the integer vectors of a small product of linear forms to finitely many subspaces]].
It is used once, with two variables, the places infinity, 2 and 3, the
forms `x` and `x - y` at infinity and `x` and `y` at 2 and at 3, and
the exponent `delta = 0.003 / 8`, on integer vectors that need not be
primitive; section 7 of the proof page states the theorem and checks
these hypotheses. The library holds the statement at read status
*claims checked*, compared with the page image of its source; the proof
of the theorem is not verified in the corpus.

**What the tier does not cover.** The published theorem is assumed as
the library's page states it; neither the review nor the grade verified
its proof. The tier covers the reviewed text only: the statement field,
the Statement section, the proof page and the evidence as they were
read. It does not cover the other paragraphs of this page, among them
the remark on convergents under "Relation to the corpus" and the
paragraph on the literature. It says nothing at any explicit X: the
review found that one step of the proof fails at every size it could
compute, up to `X = 2^153`, which the proof allows below its threshold,
and it estimated from the proof's own constants that the argument takes
hold only for `log2 X` above about `7.8 * 10^7`.

**Where the text differs from the reviewed text.** The review read the
statement field and the Statement section of this page, the proof page,
the evidence index and the evidence program as they stood on
2026-11-30; the record keeps a snapshot. The statement field is
unchanged. The grade gave seven corrections, each word for word and
none in the statement field; it recommended the first and called the
others optional. All seven are made, and no other reviewed text has
changed:

- proof page, section 10: the false inequality `8 L_j > 2 * 4 L_j`
  became `2 z < 8 L_j <= L_(j+1)` for z in the band;
- proof page, section 12, "Nothing at an explicit size": the energy of
  the piece is given in the proof's own terms, 420 against 216 over all
  8 strings, and the numbers 156 against 90 are said to belong to the
  evidence's pairing of position 8 with position 9;
- proof page, section 12, "The map 5x + 1": the count is restricted to
  clocks `k >= ceil(log5(4X))` and to paths with no exceptional edge;
- evidence index, items 7 and 10: each says that its numbers belong to
  a model that pairs each position of advance 1 with the next, and that
  the proof's own count of pairs is 0 on those short pieces;
- evidence program, docstring, items 7 and 10: the same two notes. No
  line of code changes.

**What it says.** Follow an orbit on the odd clock for about
`0.7 log2 X` steps, a little longer than the `log3 X` steps it takes
`3^k` to reach X. Ask which odd numbers below X can be reached at the
end of such a stretch that stays, apart from a few steps, in bands of
width a factor 4. Clause (a) says: fewer than the square root of X, by
a small power. Clause (b) turns that into a statement about one orbit:
its values are distinct, so it cannot supply more endpoints than there
are, and so it cannot stay in such bands for about `sqrt(X)`
consecutive odd steps. Clause (c) is the same count on a cycle, whose
odd values are each the end of a clean stretch.

**The method.** With a label for the octave of each value inside its
band, the endpoint satisfies an affine identity whose constant term is
a sum of powers of 3 and 2 weighted by tolls 1 or 2. Modulo `3^k` the
start drops out, so the endpoint is a least residue of that sum. At
this clock `3^k` exceeds X by a factor about `X^0.109`, so the least
residue must fall in a short window, and that is the condition the
proof exploits. Inside one band the powers of 2 follow a schedule with
few possibilities, and on about a fraction `d = 2 - log2 3` of the
steps one of the four label pairs is forbidden. The proof cuts out four
interior pieces of the path and bounds how often their four
contributions can sum into the window, through the fourth moment of
each. The published theorem enters once: it shows that two pairs of
contributions whose rounded sums agree have equal integer numerators.
Equality of numerators then forces equal toll sums at every position,
because the sums 2, 3, 4 of two tolls are distinct modulo 3, and the
count of such coincidences is 6 at a free position and 15 on a pair
with a forbidden state. For four pieces of r steps each, the saving is
about `1.25 r` bits.

**What must not be concluded.**

- **Nothing at any explicit X or z.** `X_0` is not effective: it
  depends on finitely many exceptional lines that the published theorem
  provides without a way to compute them. One step of the proof is
  false at an explicit size: at `X = 2^48` the energy bound of its
  Lemma 8.3 fails on true paths, and the evidence reproduces the
  failure. So the result cannot be combined with a finite verification
  bound.
- **Not a tolerance for many visits outside.** The proof gives
  `eps_0 = 10^-9`, so clause (b) tolerates a fraction below `10^-10` of
  values outside the bands.
- **Not L528, and no conjunct of it.**
  [[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528, the open claim that no divergent orbit has a bounded-depth subsequence of present-dominated times]],
  speaks of depths. Clause (b) excludes one pattern of slow growth for
  every orbit with distinct values, whatever its depths. A divergent
  orbit escapes it by growing faster, so that it never spends about
  `sqrt(X)` odd steps below X, or by spending more than the tolerated
  fraction of its steps outside every band system. No reduction of L528
  to residence in bands is on file.
- **Not that a cycle in a fourfold band is impossible.** Clause (c)
  bounds its number of odd values. It says nothing about cycles that
  spread over more than a factor 4.
- **Nothing at another clock or for wider bands.** The arrangement of
  the proof closes only for clocks between about `0.693 log2 X` and
  `0.709 log2 X`. With three octaves in a band the tolls 1, 2, 4 have
  sums that collide modulo 3, and the argument stops. Section 12 of the
  proof page gives both computations.
- **Not unconditional.** The published theorem is imported as stated.

**Relation to the corpus.**
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504 (tier 1, conditional on the same published theorem and on an exact finite count) carries the count to bands of width five, and with the weaker exponent 0.6204 to width eight]],
by a longer argument at another clock, with the intermediate values
kept near the height of the endpoint.
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 (tier 0) bounds the number of values at most V of a divergent orbit by a multiple of V^(19/20)]],
without any hypothesis on where the values lie. Clause (b) has the
exponent `0.499` in place of `19/20` for stretches that stay in bands,
and only for large X.
[[theory/g2_divergence/L874_divergent_orbit_positional_sparsity/_index|L874 (tier 0) is about the fractional parts of log2 along a divergent orbit]];
the proof here follows the same quantity inside one band, in Lemma 3.2,
and does not use L874. For clause (c),
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496 (tier 1) gives every cycle a margin below 1/4, given the verification below 2^68]],
and its card notes that this does not make `n / K` a convergent of
`log2 3`. For a cycle inside one band `[z, 4z)` with `z >= X_0 / 4` and
`2 z^(-0.002) < 1/2`, clause (c) gives `K (n - K log2 3) < 1/2`, and
then the reduced form of `n / K` is a convergent, by
[[../library/khinchin_continued_fractions/theorem_19|Legendre's criterion, Theorem 19 of Khinchin's book]].
That remark is not part of the claim.

**Relation to the literature.** A literature search through 2026-11-29
found the ingredients of the method in print and did not find the
statement. That is a statement about the search, not a claim that no
one has it. The nearest result that was read is
[[../library/garcia_tal_1999_dossier/_index|Garcia and Tal's Theorem 1]],
for a family of maps that includes the `3x + 1` map. Display (6) of its
proof bounds the number of points of a set of representatives in every
interval of length k by `2 (floor(log_d k) + 1) (k^(1 - delta_1) + g(k))`,
with `g(k) = O(k^(delta_2))` and exponents `delta_1`, `delta_2` in
`(0, 1)` that are not explicit, and its Corollary 1 puts an infinite
orbit inside such a set. So the visits of one orbit to any interval
have a power saving, with no confinement to bands. That is a bound for
one orbit, not a count of endpoints over all starts, and its exponent
is not shown to be below `1/2`. Verger-Gaugry, *Divergent trajectories
in the 3x + 1 problem and a S-units equation* (arXiv:2611.14569v1),
uses an S-unit equation on a hypothetical divergent
trajectory for a conclusion about primes. The published theorem named
under Standing is the only outside input of the proof; the
fourth-moment count and Hölder's inequality on a cyclic group are
standard tools. Not read: Mahler (1957) on the fractional parts of the
powers of a rational number, which the search names as a precedent for
a separation of this kind; Tao (2022), Proposition 1.17; the 2026
preprints of Curry and of De Jesus on windowed sparsity; and Lagarias
and Soundararajan (2006).

**How to verify.** Read the [proof page](_proof.md): clause (a) is its
sections 1 to 9, and the published theorem enters in section 7 only.
Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13503_fourfold_band_endpoint_count/evidence/main.py

The run takes about three seconds. It checks the constants and
exponents in ball arithmetic, the identities and the local counts on
true paths, pinned endpoint counts at sizes up to `2^24`, an admissible
tolerance, and controls. No finite computation tests the claim itself;
the [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No mathematical gap is known in the proof as written, and the standing
is tier 1 by the filed review. Three things stay on record. The claim
is conditional on a published theorem whose proof the corpus has not
verified. Its threshold is not effective, so it gives nothing at any
explicit size. And the tolerance `eps_0` is about `10^-9`; whether a
different coding of the schedules gives a tolerance of practical size
is open.

- [ ] [[research/g2_divergence/band_residence/count_of_l13504_at_width_eight|A research page reports, without deriving it, a lower bound at a shorter clock at width four]]:
  for arbitrarily large X the band `[X/4, X)` holds at least
  `X^(0.52224... - o(1))` endpoints of paths of `floor(log3(X/4))`
  steps that stay in the band. No second reader has read that
  argument. It does not conflict with this claim, whose clock is
  longer; section 12 of the proof page has one computed case at the
  shorter clock.
