---
name: theory/spine_potential/L13531_two_parity_windows_half_floor
desc: |
  The odd starts of H bits whose first 16H odd terms stay above half
  their bit length number O(H^3 2^(0.97518 H)) by an elementary
  argument and O(H^c 2^(0.9739 H)) by one that reads more parities than
  the start has bits; and one orbit with distinct values has at most
  C X^0.94932 terms below X. The second and third bounds rest on a
  bound for the additive energy of parity words and on a published
  Subspace theorem, and their constants are not effective.
tags: []
sources: []
id: L13531
statement: |
  T is the shortcut map on the positive integers: T(x) = x/2 for even x
  and (3x + 1)/2 for odd x. For odd x, y_0 = x, y_1, ... are the odd
  terms of its orbit in order. N(H) is the number of odd x with
  2^(H-1) <= x < 2^H and y_i >= 2^(floor(H/2)) for every 0 <= i < 16 H.
  The word of n of length r is the list of the parities of
  T^0(n), ..., T^(r-1)(n).
  (a) For reals z_0, ..., z_(r-1) >= 0, give each residue n modulo 2^r
  the weight w(n), the product of the z_i over the positions i at which
  its word has an odd letter. Then the sum of
  w(n_1) w(n_2) w(n_3) w(n_4) over the quadruples of residues with
  n_1 + n_2 = n_3 + n_4 (mod 2^r) is at most the product over i of
  1 + 6 z_i^2 + z_i^4.
  (b) N(H) <= C_1 H^3 2^((48759/50000) H) for every H >= 1, with an
  effective absolute constant C_1.
  (c) N(H) <= C_2 H^c 2^((9739/10000) H) for every H >= 1, with absolute
  constants C_2 and c; C_2 is not effective.
  (d) There is an absolute constant C_3, not effective, such that every
  finite list x_0, ..., x_L of pairwise distinct positive integers with
  x_(i+1) = T(x_i) has at most C_3 X^0.94932 terms below X, for every
  real X >= 2.
  Clauses (c) and (d) use the finite-place rational Subspace theorem
  with two variables and the places infinity, 2 and 3, as published.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13528]
created: 2026-12-01T18:08:51Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L13531_two_parity_windows_half_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13531_two_parity_windows_half_floor/_proof|_proof]]: Proof of the claim: words, offsets and pieces; the energy of a
cylinder; the elementary bound with one window and a threshold in two
heights; the separation lemma for a modulus that is a power of 2; the
letters beyond the bit length; the words inside the free window; one
stage with two windows and its two schedules; the visits of one orbit;
the programs; and what the argument uses.

[[theory/spine_potential/L13531_two_parity_windows_half_floor/evidence/_index|evidence/]]: Exact checks for the claim on two windows of parities: the offsets of
words and of their pieces, the energy of a cylinder at 12 and 15
letters, the offsets of regular words, the margins of the separation
and a small case where it fails, the calculus of the rates, the three
schedules in fractions, and the exponents of the visits. Clauses (b),
(c) and (d) are asymptotic and cannot be tested.

***

## Statement

`T(x) = x/2` for even x and `(3x + 1)/2` for odd x. For odd x,
`y_0 = x, y_1, ...` are the odd terms of its orbit in order. An odd
start of H bits is an odd x with `2^(H-1) <= x < 2^H`.

**The count.** `N(H)` is the number of odd starts x of H bits with
`y_i >= 2^(floor(H/2))` for every `0 <= i < 16 H`: the starts whose
first 16H odd terms stay above half the bit length. It is the count of
clause (d) of
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528]]
at the half floor.

**Words.** The word of n of length r is the list of the parities of
`T^0(n), ..., T^(r-1)(n)`. It depends only on n modulo `2^r`, and every
word of r letters is the word of exactly one residue.

**Claim.**

- **(a) The energy of a cylinder.** For reals
  `z_0, ..., z_(r-1) >= 0`, give each residue n modulo `2^r` the weight
  `w(n)`, the product of the `z_i` over the positions i at which its
  word has an odd letter. Then the sum of
  `w(n_1) w(n_2) w(n_3) w(n_4)` over the quadruples of residues with
  `n_1 + n_2 = n_3 + n_4 (mod 2^r)` is at most the product over i of
  `1 + 6 z_i^2 + z_i^4`.
- **(b) One window.** `N(H) <= C_1 H^3 2^((48759/50000) H)` for every
  `H >= 1`, with an effective absolute constant `C_1`.
- **(c) Two windows.** `N(H) <= C_2 H^c 2^((9739/10000) H)` for every
  `H >= 1`, with absolute constants `C_2` and c. `C_2` is not
  effective.
- **(d) The visits of one orbit.** There is an absolute constant
  `C_3`, not effective, such that every finite list `x_0, ..., x_L` of
  pairwise distinct positive integers with `x_(i+1) = T(x_i)` has at
  most `C_3 X^0.94932` terms below X, for every real `X >= 2`.

At all `z_i = 1` the bound of (a) is the exact number `8^r` of the
quadruples. The exponents of (b) and (c) are `0.97518` and `0.9739`.
The proof is on the [proof page](_proof.md).

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim.

**Where the bound is not effective.** Clauses (c) and (d) hold from a
size `h_0` that comes from the Subspace theorem and cannot be computed
from it: the theorem confines certain integer vectors to finitely many
lines without naming the lines. So `C_2` and `C_3` exist and are not
known, and the two clauses assert nothing at any explicit H or X.
Clauses (a) and (b) do not use the theorem; (a) is exact and (b) is
effective. The step that needs the theorem holds "for all large h"
and not for all h: the evidence records a case with `h = 90` in which
it fails, four regular words whose bins are in additive relation and
whose offsets are not. The step is elementary, at every size, when
`3^(a_t) < M/8`, with `a_t` the number of ones before the end of the
chunk and `1/M` the relative length of the interval:
[[research/g1_tower/mixed_mass_past_bit_length/_index|the page on the mixed mass past the bit length proves this in three lines]].
In the layout of this proof every chunk that the step treats has
`3^(a_t) > M`, so that range is never met and no part of clauses (c)
and (d) becomes effective by it.

**What clause (a) uses.** One property of the words: changing the
binary digit of n at the position t changes the letter at t and no
earlier letter. The bound therefore holds for every labelling of the
residues modulo `2^r` with that property, the binary digits
themselves among them, and says nothing special about the map. That
makes it robust, and it also limits it: by itself it cannot tell this
map from another. What is special to the map is the use of the bound
in clauses (c) and (d), through the offsets of the words and the
separation.

**The visits of one orbit, clause (d).** Three numbers, for the number
of terms below X of a list of distinct terms of one orbit:

| Exponent | Where | Constant |
|---|---|---|
| `0.94995...`, any exponent above it | L12950, every list of distinct terms | computable from its proof |
| `0.94995...` itself | L980, divergent orbits only | `9.03`, explicit, for every X |
| `0.94932` | clause (d), every list of distinct terms | not effective |

All three are upper bounds for the same kind of count, so the smaller
exponent contradicts nothing: neither L12950 nor L980 says that some
orbit has that many terms below X. The value
`H_2(1/log2 3) = 0.94995...` is exact for another count, the words of
k letters on which an orbit does not descend, that is, with more than
`k / log2 3` odd letters; L12950 and L980 bound the visits of one
orbit by that number of words, which is why they stop there. Clause
(d) asks for two windows with many odd letters, of h and of q letters
from the same term, and the second window lowers the number by a
factor `2^(0.0006 h)`. The margin is `0.94995... - 0.94932`, a little
over `0.0006`. For every X below a size that is not known, L980 and
L12950 remain the only bounds that say anything.

**Dependency roles.**

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), supplies the bijection between residues modulo `2^r` and words of r parities]].
  It is used by its statement throughout, and its proof by lifting one
  binary digit is repeated as Lemma 1.2 of the proof page, because
  clause (a) needs the lift itself. L118 is at tier 0.
- [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (a), counts the starts behind a least odd term]]:
  at most `2 + 2^(H-1) p / M` starts reach one target at one clock
  above a floor. It is used by its statement in the proofs of (b) and
  (c); the product of its proof page is used for the height after a
  window. L13528 is at tier 0.
- [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem confines the integer vectors of a small product of linear forms to finitely many subspaces]].
  It is used once, in Lemma 4.1 of the proof page, with two variables,
  the places infinity, 2 and 3, the forms `x` and `x - y` at infinity
  and `x` and `y` at 2 and at 3, on integer vectors that need not be
  primitive. The library holds the statement at read status *claims
  checked*; the proof of the theorem is not verified in the corpus.
  Clauses (c) and (d) rest on it. Clauses (a) and (b) do not.

**What is taken from L13503.** Two lemmas of the proof of
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 (tier 1)]],
both restated and proved on the proof page here, so the claim does not
depend on L13503.

- **Its Lemma 8.4**, on the convolution of four functions and their
  energies. It is a general fact and is used as stated.
- **Its Lemma 7.1**, the separation: an integer w that is small
  against a modulus P, a multiplier D and a bin count M, with
  `D^(-1) w / P` within `4/M` of an integer, is 0. There P is a power
  of 3 and D a power of 2. Here the modulus is a power of 2 and the
  multiplier a power of 3. That is outside the stated hypotheses of
  Lemma 7.1. The text from which this claim derives cited Lemma 7.1
  for this case, with the remark that its proof is symmetric in the
  two primes. The proof page here does not cite it: it states the
  lemma for a modulus that is a power of 2 and proves it from the
  Subspace theorem, as Lemma 4.1. The proof is that of Lemma 7.1 with
  the places 2 and 3 exchanged.
  [[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770 (tier 0) implies Lemma 4.1 by its statement]];
  the proof page shows how.

**Derived again for this card.** Every clause.

- Clause (a): the lift of a quadruple by one digit, the two cosets,
  and the difference `(1 - z)^4`.
- Clause (b): the count of the high words of one window with a
  threshold `A h + B H`, the height after a window, the run of heads,
  the schedule and the pullback.
- Clause (c): the offset of a word and of its pieces; the bound on
  the offset of a regular word; the bins, the convolution and the
  passage from bins in relation to offsets in relation; the tails and
  the worst suffix; the two classes of one stage and the two
  inequalities; the energy of a chunk with a high suffix, with its
  second derivative; the charge of the chunks that fail at the
  previous cutoff; and the run.
- Clause (d): the count of the integers with two high windows, and
  the recurrence.
- By program, written from the descriptions and not from the programs
  of the source or of its reading: the three schedules, the exact
  energy on cylinders of 12 and 15 letters, and the constants. The
  two schedules with two windows give, to the last digit, the figures
  of the reading named below.

**Read once and not derived again.** Nothing in the claim. The text
from which the claim was derived also has a family of starts that
stay above themselves for `9h/8` steps; it is on the
[[research/g1_tower/starts_above_floor_l13528/_index|research page]],
with its standing.

**On record.** The statements and a first proof of each clause come
from work by an outside model on the open step of L13523. One full
adversarial reading of that text was made on 2026-12-01, in a fresh
session, charged to assume the argument broken. It is by the same
outside model, `gpt-6.2-astra`, so it is not an independent reading in
the sense of the corpus. It is not a filed review and gives no tier.
The derivation on the proof page is by a model of another family,
Claude Fable 5.2, which wrote none of that text.

- **Its verdict** was that the bounds stand.
- **What it supplied.** The certificate of the second schedule: the
  table of 39 stages was missing from what it was given, and it built
  one of its own, with final height `0.499780954249` and clock
  `15.872135842069`. The proof page uses that table, and the evidence
  recomputes it.
- **What it found.** That the separation fails at small sizes: a case
  with `h = 90` in which four regular words have bins in additive
  relation and offsets that are not. So the words "for all large h"
  cannot be dropped, and no computation on small cylinders can test
  the separation. The evidence recomputes the case.
- **Its computations.** The energy on the cylinder of 15 letters,
  exactly; all `2^31` odd starts below `2^32`, none with 16 odd terms
  per bit above the half floor; three blocks of `2^22` consecutive
  starts of 43, 67 and 83 bits; 1,207 window identities and 123
  decompositions into four chunks on 166 starts of 83 to 4,099 bits;
  and five families of controls, each failing at a named line.
- **What it left open.** Whether the number of starts with a long
  core above the half floor has an exponent below `21/64`; see
  [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]].
  By
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0), an exponent below `1/2` is enough for L527]].

**What it says.** A start of h bits has h free parities: its first h
letters are any word, and each word comes once. Beyond h the letters
are fixed by the start, and no count of words bounds them. Clause (b)
uses the free letters only, with a threshold for the number of odd
letters that depends on the current height and on the initial one, so
that the number of bad heads is the same at every height. Clauses (c)
and (d) read past the bit length. The start lies in an interval of
relative length `2^(h-q)` among the residues of the words of q
letters, and the residue of a word is a sum of contributions of its
pieces. If four pieces are regular, the number of words whose sum
falls in the interval is controlled by the additive energy of each
piece, and the energy of a set of words is small by clause (a),
provided that an approximate additive relation between four offsets
is an exact one. That last step is the separation, and it is where
the Subspace theorem enters. The gain is almost one piece's worth of
the interval, and it lowers the exponents a little: by about `0.0013`
in (c), and in (d) by about `0.0006` below the entropy bound of one
window.

**Relation to the literature.** A search on 2026-12-01 found no
statement of clauses (a), (c) or (d), and these neighbours.

- **Clause (a).** No bound for the additive energy of the residues of
  parity words was found.
  [[../library/tao_2019_almost_all_orbits/_index|Tao's paper on almost all orbits]]
  bounds second moments of the offsets of the odd-step map modulo
  powers of 3 and has no fourth moment. For subsets A of `{0,1}^n`,
  with addition in the integers, Kane and Tao prove that the additive
  energy is at most `|A|^(log2 6)` by an induction on n ("A bound on
  partitioning clusters", arXiv:1702.00912, Theorem 7; not held in the
  library). The induction of clause (a) is of that kind, on the
  residues modulo `2^r` with carries and with weights. It uses one
  property of the words: the word of `n + 2^t` agrees with that of n
  before the position t and differs at it. So clause (a) holds for
  every labelling of the residues with that property, the binary
  digits among them, and is not special to the map. The quotient
  `(1 + 6 z^2 + z^4)/(1 + z)^4 = (1 + (2p - 1)^4)/2` is the
  probability that two independent copies of the sum modulo 2 of two
  letters agree.
- **Clause (b)** descends from
  [[../library/lagarias_1985_generalizations/_index|Theorem D of Lagarias's 1985 survey]],
  as clause (d) of L13528 does. No explicit exponent for a floor at
  half the bits was found.
- **Clause (c).** What is published about the letters beyond the bit
  length concerns typical starts:
  [[../library/tao_2019_almost_all_orbits/proposition_1_11|Tao's Proposition 1.11]]
  and the theorems of Inselmann's preprint (arXiv:2402.03276) give
  savings that are not explicit, and none counts the starts with a
  prescribed excess of odd letters.
- **The separation.** The published theorems of this kind are stronger
  and more general, for instance the main theorem of Corvaja and
  Zannier on the distance to the nearest integer of `q u` for u in a
  finitely generated group (Acta Mathematica 193, 2004). Lemma 4.1 is
  a direct use of the Subspace theorem. No use of that theorem, or of
  Ridout's, was found in the refereed literature on the map.
- **Clause (d).** The survey of 1985 has `c x^(1 - eta)`,
  `eta = 0.05004...`, for the terms of a divergent trajectory that
  never return below themselves (its display (2.32)). No bound for all
  the terms of one trajectory was found, and none with an exponent
  below `0.94995...`

**Relation to the corpus.**

- [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (d), has the exponent `0.98547...` for the same count]],
  from one window with a fixed threshold `3/5`. Clause (b) here is
  that argument with the threshold tuned at each stage, and (c) adds
  the second window.
  [[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529, clause (c),]]
  takes its bound from L13528; at the half floor the count of L13529
  is at most `N(h)`, so its upper exponent is at most `0.9739`.
  [[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (tier 0) lowers the exponent of `N(H)` to `0.96928`]],
  with the lemmas of the proof page here and the energy taken on
  blocks of letters.
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0) lowers it to `0.9654`]],
  with the separation lemma of the proof page here extended to
  several pieces at once.
  [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530 sets the exponents side by side]].
- **The energy.**
  [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503 bounds an energy of strings of tolls]],
  for the odd-step map, without weights, by counting the exact
  additive relations position by position. Clause (a) is for parity
  words on the residues modulo `2^r`, with weights, and needs no
  separation.
  [[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_index|L11962 has the Fourier recursion of the same weighted law on the residues]],
  and no bound for its fourth moment.
- **Past the bit length.**
  [[theory/models_computation/non_well_founded_loop_exclusion/L5354_biased_parity_block_mixing/_index|L5354 shows that the leading bits of the residue of a random word tend to the uniform law]],
  for a fixed number of bits and with no rate. Proposition 5.2 of the
  proof page is a count of that kind with a rate, for an interval
  whose length is a power of the modulus.
- **The visits of one orbit.**
  [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950 gives every exponent above `H_2(1/log2 3) = 0.94995...`]],
  with a constant that its proof makes computable, and
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980 gives that exponent itself for divergent orbits, with the constant `9.03`]].
  Clause (d) is below that value, by `0.0006`, for every list of
  distinct terms, with a constant that is not effective.
  [[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503, clause (b),]]
  has a much smaller exponent for stretches confined to bands.

**What must not be concluded.**

- **Nothing about L527.** The count `N(H)` is an upper bound for the
  count of L13529. The exponent that L13529 asks for is `21/64`, and by
  L15000 one below `1/2` is enough. The distance is from `0.9739`
  here, `0.9654` by L13533 and `0.96446` by L13537, to `1/2`.
- **Nothing at any explicit size in (c) and (d).**
- **The second window is not a large gain.** What is new is that a
  proved count uses letters beyond the bit length at all.
- **No start is excluded,** and nothing is said of the score of a
  core.
- **Only the half floor.** The schedules are computed for it.
- **Nothing for other maps.** The offsets are those of the map with
  `3x + 1`.

**How to verify.** Read the [proof page](_proof.md), with the library
page of the Subspace theorem for section 4. Then rerun the evidence
from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L13531_two_parity_windows_half_floor/evidence/main.py

## Roadmap

To raise the standing: an independent review of sections 5 to 9 of the
proof page. To go further: more than four pieces, or a use of the
letters beyond the bit length at every stage of an orbit and not at
one head. Whether the method can bring the exponent of `N(H)` below
`0.94995...` is not known.
