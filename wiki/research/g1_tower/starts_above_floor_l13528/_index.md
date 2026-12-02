---
name: research/g1_tower/starts_above_floor_l13528
desc: |
  The starts whose orbit stays above a floor, as a route to the open
  step of L13523: what is measured on whole shells of 18 to 32 bits,
  five exponents for the count of L13529 side by side, two routes to a
  bound that are closed (copying one orbit, and counting arrivals), and
  a barrier: a head of half the bits need not reach the same last term.
  Each result is marked as derived again or read once. No bound for the
  count below the exponent 0.96446 is proved.
tags: []
sources: []
created: 2026-12-01T15:06:49Z
updated: 2026-12-02T09:47:43Z
---

# research/g1_tower/starts_above_floor_l13528

[[research/g1_tower/_index|..]]

[[research/g1_tower/starts_above_floor_l13528/evidence/_index|evidence/]]: Checks for the research page on starts above a floor: the row of 18
bits of its table and the figures drawn from the table, the lemma on
excursions in a small case, the family 2^d k - 1 at 240 bits, the
constants and a literal case at 400 bits of the lower bound for a
prescribed word, the finite facts at 263, the constants of the
inverse moment, and a family of starts at 46 bits. The statements of
the page are asymptotic.

***

These notes concern six claims.
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0) counts, with no hypothesis, the odd starts whose odd terms stay above a floor]].
[[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 (tier 0) ties the slope `16/7` of L13523 to the starts with a long core above half their bit length]].
[[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530 is the open statement that there is no such start]].
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 (tier 0) lowers the exponent of the count at the half floor, with a second window of parities longer than the bit length]].
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (tier 0) lowers it again, to `0.96928`, with the energy of blocks of letters]].
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0) lowers it to `0.9654`, by separating many pieces of the word at once and charging them together]].
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0) lowers it to `0.96446`, with the same estimate and other parameters]].
The cards own the statements and the proofs. This page records what is
measured, where the count stands, which ways to bound it are closed,
and one barrier. It proves nothing about L527.

**Standing of what is here.** The results come from work by an outside
model on the open step of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]],
and from two adversarial readings of that work, on 2026-12-01, by the
same model in fresh sessions; those readings are not independent in
the sense of the corpus, and they are not filed reviews. Below, *derived
again* means that the argument was worked out again for this page by a
model of another family and that the page gives its outline; *read
once* means that each step was followed, no defect was found, and the
argument was not written out again. Nothing on this page has a tier.

## The count

For odd y, `y_0 = y, y_1, ...` are the odd terms of its orbit, `G_i` is
the number of gaps before the i-th, and `b(y)` is the bit length. A
*core* of length j at y is the list of its first j odd terms, consumed
before any repeat, with `j - i > (9/4)(G_(j-1) - G_i)` for every
`i < j`. It is *above the half floor* when every term is at least
`2^(floor(b(y)/2))`. `D(h)` is the number of odd y of h bits with a
core above the half floor of length `j >= 16 h` and `16 G_(j-1) <= 7 j`.
L13530 says `D(h) = 0` for every h.

## Measured on whole shells

For the odd starts of H bits and the floor `M = 2^(floor(H/2))`:

- **A** is the largest number of starts that reach one odd w within 3H
  odd steps with every odd term through arrival at least M.
- **C** is the largest number of starts that meet one orbit at an odd
  term before any of their odd terms is below M, at any clock. The
  column beside it gives the first term of that orbit that is the last
  high term of a start.
- **J** is the longest core above the half floor with `16 G <= 7 j`.

| H | A | at w | C | first high term | J |
|---:|---:|---:|---:|---:|---:|
| 18 | 1,419 | 7,381 | 2,008 | 2,693 | 119 |
| 20 | 4,106 | 3,797 | 6,156 | 1,193 | 141 |
| 21 | 8,106 | 3,797 | 12,464 | 1,193 | 170 |
| 22 | 7,899 | 3,349 | 16,064 | 4,997 | 191 |
| 24 | 21,937 | 6,365 | 33,176 | 8,605 | 214 |
| 26 | 38,940 | 15,157 | 63,866 | 19,565 | 291 |
| 28 | 89,411 | 21,001 | 168,594 | 83,173 | 293 |
| 30 | 201,756 | 63,893 | 299,659 | 642,325 | 304 |
| 31 | 403,521 | 63,893 | 598,884 | 642,325 | 312 |
| 32 | 464,759 | 1,490,987 | 654,003 | 84,925 | 328 |

The table is the reading's: ten whole shells, 1,969,029,120 starts.
The corpus has recomputed the rows of 18 to 26 bits with its own
program and finds every figure again: the rows of 18 to 22 bits at
each run of the evidence of L13528 and L13529, and the rows of 24 and
26 bits by one call of the same functions. The rows of 28 to 32 bits
are not recomputed.

- **The growth.** From 18 to 32 bits A and C grow with exponents
  `0.5968...` and `0.5962...` per bit. Clause (c) of L13528 gives the
  limit `1/2` for A. Over this range the counts vary too much from
  shell to shell to show a rate: from 30 to 31 bits the floor does not
  move and both about double.
- **No long core.** J is below 11.2 terms per bit in every row,
  against the 16 that `D(H) > 0` needs. The longest core the reading
  found at any size has 683 terms at 53 bits, `12.88...` per bit; its
  searches went to 1537 bits.
- **Below `2^40`** no start has 16 odd terms per bit before its first
  1, by the census of
  [[research/g1_tower/power_saving_count_l13523/_index|the research page of L13523's count]];
  so `D(h) = 0` for `h <= 40` for a reason that has nothing to do with
  floors.
- **The surplus at the slope `16/7`.** Clause (a) of L13529 would
  bound `O_t - (16/7) N_t` by `32 b(n)` on every orbit. Measured on the
  orbit of every n below `2^20`, at every time up to the first repeat,
  the largest value of `(O_t - (16/7) N_t) / b(n)` is
  `123/70 = 1.757...`, at `n = 1,042,431` and `t = 252`; below `2^18`
  it is `73/42 = 1.738...`, at `n = 63` and `t = 43`. At the time of
  the first repeat the largest values are `6/7`, `23/18` and `197/140`
  below `2^14`, `2^18` and `2^20`. The evidence of L13529 recomputes
  the figures below `2^14` at each run; the others come from one call
  of its function `surplus`. These are short orbits, on which the
  hypothesis of the clause is known to hold: the figures measure how
  much room the constant 32 leaves, and test nothing beyond that.

## Five exponents

The upper exponent of `D(h)`, that is, the upper limit of
`log2(1 + D(h)) / h`:

| What | Value | Kind |
|---|---|---|
| Proved, with no hypothesis | at most `0.96446`; at most `0.97518` by an elementary argument | theorems |
| The least that separate fourth moments of chunks can give | `(1 + 2E)/3 = 0.96663...`, with `E = 0.94995...` | the ceiling of a calculation, which the first row has passed |
| Enough for the slope `16/7` and L527 | any value below `21/64 = 0.328125` | a threshold |
| The least that one block of free parities can give | about `0.9499...` | the ceiling of a method |
| The model of independent parities | no such start at large size | a heuristic |

The first row is
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0)]],
which gives `0.96446` with the estimate of L13533 at the horizon
`171/100`, the moments of blocks of 8, 14 and 16 letters and a finer
clock, after
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]],
whose clause (d) gives `0.9654` with a constant that is not
effective, after
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (tier 0)]],
whose clause (b) gives `0.96928`, and
[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 (tier 0)]]:
its clause (c) gives `0.9739` with a constant that is not effective,
and its clause (b) gives `0.97518` with an effective one. The second
row is the remark on the card of L13532: its calculation bounds each
chunk of the second window apart from the others, and no bound of
that form gives less. The third row is clause (b) of
L13529. The card of L13530 explains the fourth and the fifth: a count
that charges one word of free parities is limited
by the words on which an orbit does not descend, which are a
proportion `2^(-0.05004... q)` of all words of length q, a count that
[[../library/lagarias_1985_generalizations/_index|goes back to Theorem D of Lagarias's 1985 survey]];
and in the model a start of h bits must pay about `1.062... h` bits of
probability to keep 16 odd terms per bit above half its bits. The
distance to cover is from the first row to the third.

## Two windows

A start of h bits has h free parities: its first h letters can be any
word, and each word comes from one start. L13531 reads a second
window, of `q = h + (1 + d) r` letters with r about `h/14`, longer
than the bit length. The start then lies in an interval of relative
length `2^(h - q)` among the residues of the words of q letters. The
residue is a sum of contributions of the pieces of the word, and when
four pieces are regular the number of words in the interval is bounded
through the additive energy of each piece: clause (a) of L13531 bounds
that energy, and a separation lemma, from a published Subspace
theorem, turns an approximate additive relation between four offsets
into an exact one. The saving is almost the whole of one piece,
`0.9976... r` bits at `z = 3/2`. It is the first count on these pages
that uses letters which are not free. It holds from a size that is not
effective, and a case with `h = 90` in the evidence of L13531 shows
that the separation fails at small sizes.

**What it gains.** For the count of the first row above, `0.0013`:
from `0.97518` to `0.9739`. That is far from the ceiling of one block.

**The same window, sharpened.** L13532 keeps the plan and changes
three steps. The energy of the parity words is taken on blocks of 16
letters, where it is computed exactly: the saving per letter rises
from `0.24949...` to `0.24992...` of a bit at `z = 1.48`. The last of
the four chunks starts at the bit length, where its bin is its exact
residue, so it needs neither a bound on its offset nor the separation
lemma. The other three are cut to the suffix on which no suffix has a
drift above the largest one, and the letters cut are paid by an
identity on the suffix that attains it. The exponent becomes
`0.96928`. The ceiling of the second row says that this plan has
`0.0026` left to give.

**Many pieces, charged together.** L13533 reads `5/3` of the bit
length and gives up the plan of four chunks. Three things change.

- **The separation holds for several pieces at once**, by the same
  Subspace theorem in more variables: differences of offsets that are
  small against the gaps between the pieces, and small together
  against the relative length of the interval, cannot cancel.
- **The pieces are charged through projections.** A pair of words
  that falls in one bin is known from its differences on any set of
  pieces whose complement is narrow enough. Averaging over such sets,
  a piece kept one time in k is charged a moment of order k of its
  pairs: the order 1 costs every word and no width, and the largest
  orders cost about the square root of the number of words and the
  whole width of the piece. A budget of widths, `2 (1 - 1/L)` per
  letter at the horizon L, says how the orders can be mixed.
- **Every word is treated.** A word is cut at a scale where its
  blocks have a nearly constant density, and the cost of each block
  depends on its density only. The estimate needs no condition on the
  head and holds on every set of `2^h` consecutive integers.

The exponent becomes `0.9654`, which is `0.0012` below the ceiling of
the second row. The certificate is a finite computation on blocks of 8
letters, with twelve orders; what the method can reach with other
parameters is not known.
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0) changes the parameters: the horizon `171/100`, blocks of 8, 14 and 16 letters, and a clock of 10,000 cells whose thresholds lie between the points of the table of rates]].
The exponent becomes `0.96446`, a gain of `0.00094`.
[[research/g1_tower/mixed_mass_past_bit_length/_index|The same estimate bounds the sum over the interval at the horizons `1.33` and `1.81`, and the page says why no estimate of this kind reaches the horizon 3]].

**The visits of one orbit.** For the number of terms below X of a list
of distinct terms of one orbit, the same two windows do pass the
ceiling:

| Exponent | Where | Constant |
|---|---|---|
| any exponent above `0.94995...` | L12950, every list of distinct terms | computable |
| `0.94995...` itself | L980, divergent orbits only | `9.03`, for every X |
| `0.94932` | L13531, clause (d), every list of distinct terms | not effective |

[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]]
and
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
bound the visits by the number of words of k letters on which an orbit
does not descend, whose exact exponent is `H_2(1/log2 3) = 0.94995...`
All three rows are upper bounds for the visits, and none says that an
orbit attains its bound, so the third does not contradict the first
two. It is smaller by a little over `0.0006`, and it says nothing below
a size that is not known. No bound below `0.94995...` for an orbit that
is not confined to bands was found in the corpus or in print.

## Closed: many starts through one orbit

L13523 makes its own count large, when a slope fails, by copying one
long core: the predecessors of one small target, counted by
[[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522]],
all run through it. That count has no floor. With the floor the same
plan fails, by L13528:

- **One target** is reached above the floor `2^(tau H)`, within
  `2^(o(H))` odd steps, by at most `2^((1 - tau + o(1)) H)` starts of H
  bits, and by that many; at the half floor, `2^(H/2)`. A family of
  `2^(H - o(H))` starts therefore needs `2^(H/2 - o(H))` targets.
- **One orbit**, met at any of its terms and at any clock, is met above
  the floor by at most `O(H^2 2^((1 - tau/40) H))` starts of H bits:
  `2^(79H/80)` at the half floor. A family of `2^(H - o(H))` starts
  needs `2^((1/80 - o(1)) H)` orbits.

Both are derived again, on the proof page of L13528. They restrict how
starts above a floor can be produced. They say nothing about one start.

**Two exact forms, for consecutive starts.** The plan has another
shape: copy one path to a block of consecutive starts through a common
affine map, and fill an interval with the starts of one root. Two
facts bound it.

- **A block with one slope is short.** Among `2^d` consecutive
  integers one is divisible by `2^d` and begins with d even steps, and
  one is `-1` modulo `2^d` and begins with d odd steps. If the two have
  the same number of odd terms among their first s, with `s >= d`,
  that number is at least d and at most `s - d`, so `2d <= s`. A block
  of consecutive integers that share the slope `3^a/2^s` at the clock
  s therefore has fewer than `2^(floor(s/2) + 1)` members.
- **Two roots look alike.** The integers 5 and 85 are one odd step from
  1, since `3*5 + 1 = 16` and `3*85 + 1 = 256`. So no orbit holds both,
  and the starts that reach 5 and the starts that reach 85 are
  disjoint sets. Neither root is divisible by 3. By
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 (tier 0)]]
  each set holds a positive share of `[X/32, X)` for every large X. A
  count that fills an interval with the starts of one root, and uses
  of the root only what 5 and 85 share, is therefore false for both.

## Closed: arrivals as a source of the estimate

A bound for `D(h)` below `2^(21 h/64)` cannot come from counting the
starts that arrive somewhere, even with a stretch of the orbit
prescribed after the arrival.

- **A word of `H/100` parities** *(derived again)*. For every large H
  and every word of `l <= H/100` parities that begins with an odd
  letter, some odd w whose orbit begins with that word receives more
  than `2^(H/3)` odd starts of H bits, all with the same number of odd
  steps and of halvings to w, each staying above `2^(H/2)` through the
  end of the word and without repeat. *Outline.* Put
  `q = floor(19H/20)` and `o = floor(3H/10)`. At least `C(q, o)/q`
  words of length q with o odd letters have at least `i o/q` odd
  letters in each prefix of length i: rotate any word after the least
  value of its running sum. Follow such a word by the prescribed word
  and by `2l + 4` even letters. Each of these words of at most `H - 1`
  parities is the word of exactly `2^(H - 1 - q - 3l - 4)` starts of H
  bits, by the bijection of clause (A) of
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]. The
  prefix condition keeps the orbit at or above `3^o x / 2^q` for q
  steps, so `w = T^q(x)` has about `(1/20 + (3/10) log2 3) H` bits,
  which is `0.5254... H`; the orbit stays above `2^(H/2)` through the
  word; and the even tail ends below every earlier value, which
  excludes a repeat. The pigeonhole over w leaves an exponent
  `(19/20) H_2(6/19) - (3/10) log2 3 - 3/100 = 0.34926...` per bit,
  above `1/3` and above `21/64`.
- **A short word** *(read once)*. For a word of at most
  `(1 - zeta) log2 H` parities, one target carrying the word receives
  `2^((1 - tau - o(1)) H)` starts within 3H odd steps, the exponent of
  clause (c) of L13528: almost every arrival is followed by the word
  soon after.
- **Pairs** *(read once)*. The same holds for pairs of starts `x` and
  `x + 2` that reach one target with equal numbers of odd steps and
  first share an odd term only after a prescribed number `o(H)` of
  steps, and for pairs at one common even difference up to `2^(h/5)`
  whose first common odd term comes after more than `h/1000` odd
  steps: `2^((1/2 - o(1)) h)` such pairs at the half floor. The
  literature has early mergers of n and `n + 1` only, and the corpus
  has
  [[theory/models_computation/source_elimination/L12442_almost_sure_affine_coalescence/_index|L12442, an almost sure merger of X and X + c at equal clocks in the 2-adic integers]],
  with no count of integers.

- **Starts that pass every test on about h letters** *(derived again,
  except the last sentence)*. For every large h, at least
  `5^(floor((h - 21)/5))` odd starts of h bits have all of these: their
  first `floor(9h/8)` shortcut terms are distinct and at least the
  start; at every horizon up to `9h/8` more than `1/log2 3` of the
  letters are odd; and their odd terms among the first `h - 1` letters,
  at least `4(h - 1)/5` of them, form a core in which every suffix has
  a score fraction at least `7/16` and `16 G <= 7 j`. *Outline.*
  Prescribe `h - 1` letters: ten odd ones, then `floor((h - 21)/5)`
  blocks of five letters with one even letter each, in any of the five
  places, then odd ones. Every prefix and every suffix of the word has
  at least four odd letters for each even one, and the word is that of
  one start of h bits. By clause (i) of
  [[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982]],
  `x_t + 1 >= (x_0 + 1) 3^(O_t) / 2^t`; up to `9h/8` at least `32/45`
  of the letters are odd, so the terms stay above the start. A gap
  needs an even letter, which gives the score. A repeat would be a
  cycle above `2^(h-1)` with `0 < l - a log2 3 << l 2^(-h)`, against
  the lower bound `1/(360 a^13.3)` of
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]. The
  number of these starts has the exponent `(log2 5)/5 = 0.4643...`,
  above `21/64`. So the tests of L13531 on the first h and q letters,
  and a real score on a core of `0.8 h` terms, cannot by themselves
  bring the count below the threshold: nothing is known about these
  starts after `9h/8` steps. The text also shows that distinct words
  end at distinct odd terms, so that the odd terms at which such cores
  end have, in their own bit length, a number with the exponent
  `(log2 5)/(4 log2 3) = 0.3662...`, also above `21/64`.

So neither the number of arrivals at a target, nor a stretch of the
orbit after it of length up to `H/100`, nor the lateness of mergers,
nor a test on the first `9h/8` letters of the start separates the
starts with a long core from the others. What a bound must use is the
score of the core over its whole length.

## A barrier: half the bits, the same last term

One way to prove L13530 would be to replace a long core at a head y by
a core from a head of about half the bits that ends at the same odd
term, and to repeat. The two results below show that the last term
cannot be kept.

**Out of reach from below** *(derived again)*. For every large B, with
`d = floor(B/12)`, at least `2^(B-d-2) - (B + 1) 2^(floor(7B/8))` odd
starts x of B bits have these two properties: the first d odd terms of
x follow one another with no gap, so they form a core of score d; and
no positive integer up to `2^(floor(7B/8))` has the last of them on
its orbit, at any time. *Outline.* A lemma first: for a bound Y and a
number of steps R, among the integers above Y that fall to `[1, Y]`
within R steps, at most `R Y` lie on the orbit of an integer up to Y;
for such a w is one of the last R terms of the excursion above Y that
starts at the last term up to Y before it. This is the counting device
of Remark 5.1 of
[[../library/tao_2019_almost_all_orbits/_index|Tao's paper on almost all orbits]],
used there for periodic orbits. Then the family `x = 2^d k - 1` with
`2^(B-d-1) < k <= 2^(B-d)`: its terms are `T^i(x) = 3^i 2^(d-i) k - 1`,
odd for `i < d`, the last odd one is `w = 2 * 3^(d-1) k - 1`, and
`T(w) = 3^d k - 1` runs through every residue modulo `2^(B-d-1)` as k
varies. For the half of the k whose next `B - d - 1` parities have at
most half odd letters, the orbit falls to `2^(floor(7B/8))` within
those steps, since `13 log2(3)/24 < 7/8`, that is `3^13 < 2^21`. The
lemma removes at most `(B + 1) 2^(floor(7B/8))` of these w.

**A last term with a short route and no core from below** *(read
once; its finite facts are recomputed here)*. Fix `c >= 0` and
`0 < s < 1`. For every large h there are at least `c_0 2^h` odd w in
`[(17/2) 2^h, 9 * 2^h]`, with `c_0 > 0` absolute, such that:

1. an odd head below `2^h` reaches w in fourteen odd steps;
2. w is the last term of a core without repeat, of score fraction at
   least s, at a head of B bits with `floor(B/2 + c) = h`, of length
   comparable to B;
3. no head below `2^h` has a core that ends at w, of any length.

So halving the bit length of the head, up to any fixed number c of
bits, can remove every core with the same last term, although smaller
starts do reach that term. The argument takes w in the class of 263
modulo a power of 3. The fourteen steps are those of the orbit of 27,
lifted. For the third property it bounds the inverse words that end at
w by a moment: with `P = 2^E / 3^k` for a word of k inverse steps of
total exponent E, the mean over the 3-adic integers of the sum of
`P^(-3/2)` over the admissible words of length k is `a^k`, with
`a = sqrt(3)/(2^(3/2) - 1) = 0.94729...`, which is the identity of
[[theory/g0_cycles/L937_haar_green_branch_concentration/_index|L937]]
at the exponent `3/2`; a cheap inverse word is then rare, and a long
last excursion is rare by a binomial tail. The evidence here checks
the finite facts: among the odd heads below 32 only 27 and 31 reach
263; their common stretch from 161 has nine terms and four gaps, so
score zero, and no list from below 32 to 263 passes; the fourteen
exponents from 27 sum to 19, with `9 * 2^19 < 3^14`; the constants of
the moment; and the two small cores that end at 263, from 675
(fourteen terms, four gaps) and from 1807.

**On a divergent orbit with H1** *(read once; conditional)*. Suppose a
divergent orbit has the property H1 of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], and let v be
the least odd integer prime to 3 among all integers that share a
future with it. The text shows that the orbit of v has, arbitrarily
far out, cores of j terms with score at least `j/32`, and that for one
such core with last term w and every h with `2^h >= 32 D v` and
`5454 h <= j`, at least `2^h / (D v^(25/11))` odd starts in
`[2^h/32, 2^h)` reach v and run through the core to w, with score
fraction at least `1/64`; here D is the constant of L13522. All these
starts have the same least term v and the same last term w, and no
integer below the least member of the class reaches any term of the
class. So a counterexample to L527 of this kind would feed its long
cores, from a positive proportion of the starts of growing bit
lengths, through one minimum, and the replacement of a head by a
shorter one would stop at v. The argument uses L13522 and the verified
range of
[[theory/g2_divergence/b1/L9_bad_set_structure/_index|L9]].

**Related barriers in the corpus.**
[[theory/g2_divergence/L11813_least_ancestor_clean_rises/_index|L11813 gives one sparse family of starts that no smaller start joins before a given term]],
and
[[theory/models_computation/source_elimination/L5283_equal_clock_capture_and_obstruction/_index|L5283 treats smaller starts at the same clock]].
Neither counts last terms, and neither concerns cores.

## What stays open

[[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]]:
that no odd y has a core above its half floor of at least `16 b(y)`
terms with `16 G <= 7 j`. Short of it, an upper exponent for `D(h)`
below `21/64`.

## What must not be concluded

- **Nothing about L527.** The page records limits of two methods and
  one barrier. No case of L527 is removed.
- **The table is data.** It shows no start with a long core up to 32
  bits, and the census shows none up to 40 bits for another reason.
  Neither says anything about large sizes.
- **The barrier does not refute L13530.** It shows that one way to
  prove it, by keeping the last term, is not available. The starts it
  constructs have cores of length proportional to their bit length
  with a small constant, far below 16 per bit.
- **The ceiling of a method and the model are not theorems.**
- **The items marked "read once" are not derived again**, and the
  reading that confirmed them is by the model that wrote them.

## How to verify

    uv run --no-sync python \
      wiki/research/g1_tower/starts_above_floor_l13528/evidence/main.py

The run recomputes the row of 18 bits and the figures drawn from the
table, the lemma on excursions in a small case, the family
`2^d k - 1` at 240 bits, the constants and a literal case of the word
of `H/100` parities at 400 bits, the finite facts at 263, and the
3,125 starts built from blocks of five letters at 46 bits. The
evidence of L13528 and of L13529 recomputes the rows of 18 to 22 bits,
and the evidence of L13531 the schedules and the energy of the two
windows.
