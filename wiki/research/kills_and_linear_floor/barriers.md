---
name: research/kills_and_linear_floor/barriers
title: What a proof of the linear floor or of a floor for gaps must use
desc: |
  The properties of a start that a proof of the linear floor, or of a
  floor for the gaps of a window, has to use, each with the object
  that an argument without it would also cover: the start -1 and
  negative rationals of fixed height, starts in Z[1/p], rational
  cycles at every density above 1 - log_3 2, walks with other
  corrections, the mirror interval. Proved claims are cited; the rest
  is reported on the pages linked, with their standing. The page
  derives nothing.
tags: []
sources: []
created: 2026-12-04T03:05:49Z
updated: 2026-12-05T09:35:23Z
---

# What a proof of the linear floor or of a floor for gaps must use

[[research/kills_and_linear_floor/_index|..]]

***

**This page lists what an argument for the linear floor, or for a
floor on the gaps of a window, has to use, by naming the objects on
which an argument that does not use it would prove a false statement.
It derives nothing and proves nothing about an orbit.** Notation is
that of
[[research/kills_and_linear_floor/targets|the page of targets]]:
`y = x + 1`, `alpha = log2 3`, `c_0 = 1 - 1/alpha`, (LF_c) the linear
floor with the constant c, words with 1 for odd and 0 for even.

**How to read a barrier.**
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls says what a control is]]:
a set X of starts with a size that agrees with the bit length on the
positive integers, up to a constant, on which the floor read with that
size fails. No argument that uses only properties that every member of
X has proves the floor. A barrier closes a class of arguments and says
nothing about the truth of the target.

**Standing.** A statement with a claim id is proved in the corpus at
the tier named. Every other statement below is a report on a research
page of the corpus, which is linked and holds the object and the
argument; the standing given here is that page's own. On the two
pages used most, each section says whether a second reader confirmed
it, and where a section says that an object was recomputed, that
page's author rebuilt it with exact integers by a program that is not
in the repository. Neither is a review, and no report has a tier.

## Summary

| A proof of | must use | or it also covers | Standing |
| --- | --- | --- | --- |
| (LF_c), any `c > 0` | that `y` is not 0 | the start `-1`, which has no even step | reported, page of rational controls |
| (LF_c), any `c > 0`, by height | the sign | `y = -2^(d-1)/(3^(d-1) - 2^d)`, of fixed height and even density `1/d` | reported, same page |
| (LF_c), `c > 1/3` | the sign, and that one is added at every halving | the cycle `-5, -7, -10`; the walk `4, 6, 9` | a remark on the card of L13553 |
| a floor beyond a logarithm | for each prime `p >= 5`, a property of the integers that fails in `Z[1/p]` | a start in `Z[1/p]` with the real size and the valuations of an integer | reported, same page |
| (LF_c), `c > c_0` | that the start is an integer | `(3^K - 2^K)/(2^N - 3^K)` | proved, L13553 (b), tier 0 |
| (LF_c), `c > 24/65` | something that fails for the map with `3x + 29` | the cycle through `3811/29` | reported, same page |
| (LF_c), any `c > 0` | the exact exponent of almost every correction `3^j` | walks with displaced or smaller corrections; sums of terms with no order | proved, L13566, L13563, L1457, tier 0 |
| a floor for gaps at ten times the bit length | more than the height | eleven periods of `1^41 0^24` | reported, same page |
| the same | more than the real size, the class modulo `2^N` and `Y >= 2^(v_2(Y))` | a rational with five gaps | reported, same page |
| a count over starts | that the interval is the first one | the mirror interval and the start `-1` | proved, L13538 (c), L13536 (e), tier 0 |
| step B on every word of 1s and 2s that the exclusions for L526 leave | that those exclusions leave no such word | an integral word of 1s and 2s other than `(2, ..., 2)`, which has no nonnegative dual vector of height strictly between 0 and 1 | proved, L13570 (d), (e), tier 0 |

## One word at one cut has one invariant

**Reported.**
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has the statement and its argument, under "One window has one invariant"]].
Fix a word w of N letters; the integers y that follow it are one class
modulo `2^N`, with least positive member `r(w)`. Take the polynomial
congruences modulo powers of 2 that hold at every follower: an
integer fails one of them if and only if it lies outside that class.
And for a set I of consecutive integers, a pair of integers `(a, b)`
with `a + b y = 0 (mod 2^N)` at every follower and
`0 < |a + b y| < 2^N` on I exists if and only if I holds no follower;
then a pair with `b = 1` does it. *Standing:* a report; a second
reader confirmed both parts by a proof of its own.

**What that page says it means.** Congruences on one word, of any
degree and in any number, carry one number, the class of `r(w)`, and
there is no second small quantity on the same word among them. "Every
word with few even letters has a row that does not vanish at a small
follower" is (LF), in both directions. The statement puts no bound on
a and b: a row with small coefficients, or one that comes from
polynomials of bounded degree and height, asks for more, and that page
says nothing for or against the existence of such a row.

**On file in other words.**
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|Clause (f) of L13535 (tier 0): the 2-adic valuation of `y + sum of 3^(j-1) (2/3)^(p_j)` is the first time at which the orbit of `y - 1` leaves the word that is even exactly at the `p_j`]].
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|Clause (d) of L13560 (tier 0): if an integer n follows a word of L letters and a pair `(p, s)` of the word has `p != n s`, then `(|n| + 1) max(|p|, |s|) >= 2^L`]].
[[theory/g2_divergence/L1014_seed_certificate_characterization/_index|L1014 (tier 0): for a 2-adic integer, forms `A nu + B` in `2^M Z_2` of small height that are nonzero at every positive integer exist at unbounded M exactly when `nu` is not a positive integer]].

**Two reports of the same kind at a cut and at a junction.**
[[research/g2_divergence/growth_ceiling_l984/sparse_tilt_cut_forms_and_smaller_starts|A page reports the linear forms that the runs of a window give at its middle]]:
with Y the value of y after h of the 2h steps and `Q = 2^h 3^(O_h)`,
the integer combinations of the rows of all the runs and of `(0, Q)`
are exactly the forms `d Y + f` that vanish modulo Q. So the runs
give every form of one residue and no other. A second reader judged
that it stands.
[[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|A page reports a limit of polynomial tests at the junction of two long gaps]].
A test there is a polynomial that is divisible as the class of the
junction asks and small on the starts below the entrance. On a family
of words with two long first gaps, `o(log N)` gaps and even density
tending to `c_0`, every test of low degree vanishes at one rational
`p/b` with `b > 1`, so two tests have a common zero. One test of
degree 1 exists, and it shows that no start below the entrance
follows those words. A second reader judged that the statements stand
as written. The same page reports rows at a cut inside a long gap. On
a second family of words, with k long gaps and many short ones, a
start a below the entrance follows all but the last letter, and
every small row at a cut inside a long gap is 0 at a; so no such row
shows that no start below the entrance follows the word, which is
true. A row divided by the common factor of its coefficients escapes.
A second reader judged that this stands for that family, those cuts
and rows divided by powers of 3 only. The page says that the question
is not decided for a word that a start below the entrance follows.

## The sign

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls has these under "The sign"]].
*Standing:* a report; a second reader confirmed the statement by a
proof of its own, and the rational points were recomputed for that
page for `d <= 40`.

- **The start `-1`.** `x = -1`, that is `y = 0`, follows the word
  `1^N` for every N. An argument that never uses `y != 0` proves no
  floor.
- **A cycle of negative integers.** `-5, -7, -10` has the word
  `1 1 0`: one even step in three, and `1/3 < c_0`. So an argument
  that holds for every nonzero integer gives (LF_c) for no `c > 1/3`.
  [[theory/g0_cycles/L3_cycle_product_identity/_index|Clause (v) of L3 (tier 0) records that the cycles of negative integers have `2^n < 3^k`, and that the consequences of positivity do not transfer]].
- **The sign of the correction.**
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|The card of L13553 has this as a remark beside its claim]]:
  if an odd y may go to `(y + 1)/2` or to `(y - 1)/2`, among positive
  integers, then `4 -> 6 -> 9 -> 4` is a cycle with one halving in
  three steps. So an argument for a constant above `1/3` has to use
  that one is added at every halving. The cycle is checked in that
  claim's evidence.
- **Height without sign.** For `d >= 3` the rational
  `y = -2^(d-1)/(3^(d-1) - 2^d)` is negative and follows
  `(1^(d-1) 0)^m` for every m; its even density is `1/d` and its
  height does not change with m. So the floor read by height fails for
  every `c > 0` on the nonzero rationals with odd denominator: an
  argument that uses the height and not the sign proves nothing.
- **A negative follower is a certificate, not a model.** If a negative
  rational `-P/s` follows a word of N letters, every positive integer
  y that follows it has `y >= (2^N - P)/s`.

**What is proved that does not use the sign.**
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (b) of L13555 (tier 0): the squared-logarithm floor holds, with the constant `1/400`, for every positive walk that may subtract one at an odd state]].
So the best floor on file does not use the sign of the correction.
[[research/g2_divergence/growth_ceiling_l984/finite_game_and_transform|The page on the game of L13506 notes that the game does not see the sign either: the maps `x -> (9x - 15)/8` and `x -> (9x - 21)/8`, which fix 15 and 21, are paid moves of the game]].

## Integrality at each prime from 5 on

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls has this under "A start in Z[1/p]"]].
Fix a prime `p >= 5`. For a start `y_0` in `Z[1/p]` and a window of N
steps the page takes four properties: the orbit is that of the map
itself; every `y_i > 1`; every `y_i` is in `Z[1/p]`, so that it has a
residue modulo every integer prime to p; and
`y_i >= 2^(v_2(y_i)) 3^(v_3(y_i))` for every `i <= N`. A positive
integer has all four.

- **The floor that these give.** Let a positive rational `y_0` with
  odd denominator have `y_i >= 2^(v_2(y_i))` at every time before N,
  and E even letters among its first N. Then N is at most
  `E + log2(y_0) (alpha^(E+1) - 1)/(alpha - 1)`: a logarithmic floor
  for E.
- **The control.** For every prime `p >= 5` and all integers `b >= 4`
  and `E >= 0` there is `y_0` in `Z[1/p]` with `2^b <= y_0 < 2^b + 1`
  that has the four properties through N steps, with exactly E even
  letters among the first N, for an N that is at least
  `E + (b - 4)(alpha^(E+1) - 1)/(alpha - 1)`, close to that bound.

So, in that page's words, on such starts the best floor is a
logarithm: no argument that uses only the map, positivity, the real
size of the start, residues modulo integers prime to p and the fourth
property proves the squared logarithm of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]],
or (LF_c) for any `c > 0`, or more than `log_alpha(N/b) + O(1)` gaps
in a window. For each prime `p >= 5`, a proof of a floor beyond the
logarithm has to use a property of the integers that fails in
`Z[1/p]`. The page notes where the start differs from an integer: in
its instances the denominator in lowest terms is above `2^(N+1)`.
*Standing:* a report; a second reader confirmed it by a program of
its own, which rebuilt five starts, and read the two lemmas line by
line; seven starts were recomputed for that page, the largest with
`p = 5`, `b = 6`, `E = 13` and `N = 4382`.

[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|Clause (b) of L13560 (tier 0) is the logarithmic floor for positive rationals, with the height in the place of the real size]].
[[research/spine_potential/no_nontrivial_t_cycles_l526/doors/wild_primes/_index|A door of the research on L526 records the same absence for cycles: at every prime `p >= 5` the word map is a p-adic isometry, and no instrument in the corpus reads it]].

## The denominator, above the constant

A start may be a positive rational of small height, with `log2 H(x)`
in the place of the bit length.

- **One run (proved).**
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|L13553 (b), tier 0]]:
  for `2^N > 3^K` the point `x = (3^K - 2^K)/(2^N - 3^K)` is positive
  and periodic with the word `1^K 0^(N-K)`. So the floor by height
  fails for every `c > c_0` and every B. The card says that an
  argument that is to reach a constant above `c_0` has to use that the
  start is an integer, and has to fail on these rationals.
- **Two facts added by the page of rational controls (reported).**
  The denominator of such a point can be taken prime to any finite
  set of primes above 3. And at `c_0` itself these points are no
  control: from the first term x of such a cycle,
  `E_t(x) >= c_0 t - (1 + log2 H(x))` for every t.
- **Long periods, small heights, no repeated value (reported).** The
  same page builds cycles of positive rationals from two cells of
  `n_0` letters with one multiplier, placed along several
  progressions. Its corollary: for every `c > c_0` and every B there
  are a positive rational x with odd denominator and a t such that
  `x, T(x), ..., T^t(x)` are pairwise distinct and
  `E_t(x) < c t - B (1 + log2 H(x))`. So an argument that uses the
  height of the start and the absence of a repeated value, and not
  that the denominator is 1, proves (LF_c) for no `c > c_0`.
  *Standing:* a report; the statement is proved there for one pair of
  cells only; a second reader checked that argument and confirmed the
  cycles of the page's table by a program of its own.
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/large_gcd_controls|A page of controls for L526 has words of the same kind, with two progressions and even density `2/5`]].
- **Small denominators (reported, recomputed for that page).** The
  cycle through `3811/29` has period 65 with 41 odd terms, so even
  density `24/65 = 0.36923...`; the cycle through `187/5` has period
  27 with 17 odd terms, so even density `10/27 = 0.37037...` So an
  argument for (LF_c) with `c > 24/65` has to fail for the map with
  `3x + 29` in the place of `3x + 1`, and with `c > 10/27` for the
  map with `3x + 5`.

**At the constant and below, no control is known.** The page of
rational controls records three things there. A periodic word of even
density below `c_0` has a negative fixed point, which by the last item
of "The sign" forces the positive integer followers up;
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|clauses (a) and (d) of L13560 (tier 0) have statements of this kind, and (d) has one for positive rational followers: if the least positive rational height `h_+(w)` is below the least integer follower `n_w`, then `n_w h_+(w) > 2^L`]].
On a cycle of positive rationals the floor at `c_0` holds with a
constant that is bounded when the numerators of the cycle are at most
a fixed power of the least one, which is so on the two families above
and is not proved for every cycle. And over the positive rationals
with numerator below `2^10`, followed for 400 steps, the defect
`c_0 t - E_t` stays below `1 + log2` of the numerator; the page calls
this data on small starts and no more. Under "The sign" the same page
has a table of least numerators of positive rational followers of
sparse words, computed and in part recomputed there: the least height
is about the square root of `2^N/C`, with C the number of the words
counted. The page calls it data that proves nothing.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (d) of L13555 (tier 0) is what is proved for every positive rational `p/s` with odd s: the squared-logarithm floor, with `log2(p + s)` in the place of the bit length]].
So the best floor on file holds on this class too.

## The corrections of the walk

[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|Clause (a) of L13563 (tier 0)]]:
the sequence `W_s = 3^(E_s) (T^s(n) + 1)` satisfies
`2 W_(s+1) = 3 W_s + a_(s+1)`, with `a = 0` at an odd step, and at the
j-th even step the correction `a = 3^j`. Each feature of that
correction is needed.

- **Its exponent (proved).**
  [[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|L13566 (tier 0)]]:
  for every nondecreasing unbounded g there is a permutation `pi` of
  the indices with `|pi(j) - j| <= g(j)` such that the walk from 2
  whose j-th correction has the exponent `pi(j)` has a share of
  payments tending to 0; and `pi(j) = j` outside a set of density 0.
  The page on the growth ceiling reads it so: a proof has to use the
  exact exponent of almost every correction.
- **Its size and sign (proved).**
  [[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|L13563 (b), (c), (d)]]:
  from `3^k` there is a walk with k paid edges whose j-th correction
  is an odd integer of absolute value at most `3^j`, of length above
  `log2(3) k (k + 1)/2`; one whose j-th correction is `3^c` or `-3^c`
  with `c <= j`, of length at least about `k log2 k`; and from 5 one
  correction `3^c` can be followed by any number of free edges.
- **The unit coefficient (reported).**
  [[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls, under "The list", has walks on the positive integers from `y = 2` with steps `y -> (y + u)/2` for integers `1 <= u <= 2^g` in the place of `u = 1`: g steps with a correction among `g^2`]].
  *Standing:* from a working text that no second reader has read;
  checked when that page was written, and recomputed there for g up
  to 64.
- **The order of the terms (proved).**
  [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457 (tier 0)]]:
  for sums of positive integers `2^a 3^b` with no order, a bound for
  the 2-adic valuation of the sum that is linear in the number of
  terms cannot hold. Its statement adds that the examples are not
  asserted to satisfy the identities of an orbit.

## For floors on gaps and circuits

The **gap floor at the entrance C** asks for `c > 0` and `N_0` such
that every `n >= 1` and every `N >= max(N_0, C (1 + b(n)))` have more
than `c log2 N` gaps among the first N terms.
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps states it and says that the corpus has no proof of it at any entrance]].

**What each input gives at the entrance 10 (reported).**
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls has three statements, under "What each input gives for the gaps of a window"]].

- **Sizes give four.** If the first N terms of an integer `n >= 1`
  hold s gaps, then
  `N <= log2(n + 1) (1 + alpha + ... + alpha^s) + s`, so
  `N >= 10 (1 + b(n))` forces `s >= 4`.
- **The real size, the class modulo `2^N` and `Y >= 2^(v_2(Y))` give
  no more than five.** For every `b >= 10` there is a positive
  rational Y with `2^(b-1) <= Y < 2^b + 1` that has the inequality at
  each point of a window of `N >= 10 (1 + b)` letters with exactly
  five gaps. Its denominator is above `2^N`.
- **A small height alone gives no more than eleven.** The cycle of
  `1^41 0^24` has a numerator of 65 bits, and its first 715 terms are
  eleven periods with eleven gaps. This cycle fails
  `Y >= 2^(v_2(Y))` at the first term of its run. The page adds that
  cycles of `1^d 0^d` with 4 dividing d bring this down to ten.
- **Both together, at one size.** Eleven periods of a cycle of 149
  letters, from a start with a numerator of 150 bits, are 1639 terms
  with 66 gaps and the inequality at every point. The page says that
  this is no control for the gap floor, which asks for `c log2 N` with
  some `c > 0`.
- **Integers.** Over all integers of b bits, the least number of gaps
  among the first `10 (1 + b)` terms is 26, 34 and 42 at b equal to
  10, 15 and 20.

*Standing:* a report; a second reader confirmed the second statement
by a proof or a program of its own; the first was derived in two
working texts and no further reader checked either; the instances and
the counts for integers were recomputed for that page.

**What two long gaps leave free (reported).**
[[research/g2_divergence/growth_ceiling_l984/two_long_gaps|The page on windows with two long gaps states the floor (G2), the gap floor asked only of the windows that hold two gaps of at least `N^(4/5)` terms]].
For each word of at least `floor(N/10) - 1` letters, at most one
start below the entrance follows it. After two runs of prescribed
lengths `h_1` and `h_2`, each with a long gap after it, the value can
be any odd integer below `3^(h_1 + h_2)` that 3 does not divide. So,
in that page's words, the two long gaps fix nothing about the value
at their end beyond its size, its parity and its class modulo 3. And
read on positive rationals with odd denominator, some periodic orbits
have a linear floor at `c_0` and windows with `o(log N)` gaps, all of
them long. *Standing:* a report; a second reader judged that the
statements stand after two repairs.

**A floor with marked gaps (reported).**
[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls tests the same objects against (MG_r), a floor for a window with few even terms outside r chosen gaps]].
Read by the height, it fails on positive rationals from ten chosen
gaps on. Read by the real size, it fails for two chosen gaps on
starts in `Z[1/p]` and on rationals with the class of an integer,
which have the properties named above. So an argument for such a
floor has to use more than the height, for ten gaps or more, and more
than those properties, for two. *Standing:* a report; a second reader
judged that the first statement stands and repaired the second. Entry
3 of the page of open statements has (MG_r) and the statements.

**The inequality `Y >= 2^(v_2(Y))` is not integrality (reported).**
At the first term x of a run of k odd terms, `x + 1 = 2^k a` with
`v_2(a) = 0`, and the same page calls a the quotient there; along an
orbit, the inequality at every point says `a >= 1` at the first term
of every run.
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|Clause (A) of L116 (tier 0) records that the run condition `2^(k_i) | z_i + 1` is the sole integrality input of the estimates of Simons and de Weger]].
The page of rational controls adds that those estimates use the
condition only as `z_i + 1 >= 2^(k_i)`; that on a cycle of positive
rationals with m runs and every quotient at least 1,
`K <= S_m log2(x_min + 1)` with `S_m = (alpha^m - 1)/(alpha - 1)`;
and that four cycles of positive rationals, with 2, 3, 4 and 6 runs,
have the inequality at every point and are not cycles of integers.
The first is `23/5, 37/5, 58/5, 29/5, 46/5`. So an argument whose only
arithmetic input is `a >= 1` excludes none of them. *Standing:* a
report; a second reader confirmed it by a proof or a program of its
own, and its program rebuilt the four cycles. A fourth part of that
section is conditional on a lower bound for
`Lambda = n ln 2 - K ln 3`: a cycle with m runs, every quotient at
least 1 and `Lambda >= K^(-mu)` has `K < S_m log2(1 + m K^mu)`, so
with such a bound these cycles are finitely many for each m. With the
bound of L328 (tier 1) it leaves `K <= 96, 310, 693, 1356` for
`m = 1, 2, 3, 4`. It excludes no cycle and is not uniform in m.
Another second reader judged that it stands, as a conditional
statement.
[[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|L1056, which is refuted, is a statement about rational periodic orbits with every such quotient at least 1]].

**What a law for consecutive circuits is worth (reported).**
[[research/g2_divergence/growth_ceiling_l984/gap_counts|The page on lower bounds for the number of gaps has a lemma on consecutive circuits]]:
if at every circuit the next k runs fit in the bits of the cofactor,
up to s bits, then on a cycle with K odd elements and m circuits
`m >= (k + 1)(log2 K)(1/log2(alpha))(1 - o(1))`, with
`1/log2(alpha) = 1.5050...`; with `k = 0` there is no law, and this is
the elementary bound. The page proves no such law for any `k >= 1`.
*Standing:* a report; a second reader confirmed the lemma by a proof
of its own.
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|Clause (i) of L13499 (tier 1) bounds the odd terms of any fixed number r of runs by `lam h(z) + C(r, lam)`, with a constant that is not effective]];
[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0)]]
and
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0) bound the growth of the bit height over M runs, and give on cycles `ln K < 1070 m/ln(2 + m)` and, for large K, `m > (ln K)(ln ln K)/(C + delta)`]].

**A second grid for the even counts (reported).**
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has four reports on a second grid in the argument of L13534]]:
pairs of complementary degrees that lie on one line, sparse words
that no two grids fit, solutions of the congruence when the second
exponents have no order, and integer constants that are large on
rational cycles of even density tending to `c_0`.
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the cone clause has the statement that such a grid would need]];
[[research/kills_and_linear_floor/routes_tried|the page of routes says where it stands]].

## The first interval, and dilates by units

- [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|Clause (c) of L13538 (tier 0)]]:
  for every tilt `z > 1`, every horizon `L > 2 kappa` with
  `kappa = 1/(2 - alpha)`, and every large h, some set of `2^h`
  consecutive positive integers has mixed mass at least
  `2^((1 - eta) h) z^((L - kappa) h)`. So a bound that holds on every
  such set has a loss above what the criterion of the same claim
  allows, by `(2/5)(L - 2 kappa) log2 z`.
- [[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|Clause (e) of L13536 (tier 0)]]:
  each of its sums over `0 <= n < 2^h` is at least 1 when it is taken
  over the integers `-2^h <= n <= -1` instead. The Roadmap of that
  claim names the count that is missing at the clock `7h`: a bound for
  the number of short intervals of endpoints that the starts of
  `[0, 2^h)` with few even steps reach, which with clause (e) would
  bound the whole sum at the tilt `8/5`.
  [[research/g2_divergence/growth_ceiling_l984/counting_methods|The page on counting methods reports a count at that clock, by the two orders of the proof of L13534]]:
  at most `(2^136 (s + 1)^2)^s` starts below `2^h` have s even steps
  among their first `7h`, and their values of
  `n + floor(S_(7h)(n))` are at most as many; and for every
  `sigma > 2/7` the sum of `h^(-sigma E_(7h)(n))` over those starts
  is at most `exp(-c (ln h)^2)` for large h. A second reader judged
  that both stand. The page says that this gives no bound `C^s` with
  a fixed base and no bound for the sum at a fixed tilt such as
  `8/5`; the Roadmap of L13536 keeps its item.
- [[research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass has the two limits of arguments that treat every interval alike, and why a bound must use that the interval is the first one]].
- [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|The page on amplification and a count in the log-depth family has a proved obstruction of the same kind for dilates: by a remark in the proof of L13507 the set of followers has unit dilates with many small elements, so a bound that is unchanged under multiplication by units gives nothing]].

## One integer that a count leaves

A count bounds how many words or starts pass a test. A positive
integer with a given word is one start, and a count does not exclude
it. The pages say this where their routes stop.
[[research/g2_divergence/growth_ceiling_l984/counting_methods|The page on counting methods]]:
counting the starts with a given prefix gives densities and never
emptiness.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family]]:
[[theory/g1_tower/L13502_depth_change_deviation_count/_index|L13502 (tier 0)]]
excludes in frequency only, and at a change of depth every attempt
ended at one candidate integer that no count excludes. The page on
amplification and a count: a count of exceptional plateau words does
not decide the family, since a positive integer with the word needs
only one exceptional plateau word at each late depth.
[[research/spine_potential/g1_tower_kill_l527/log_depth_case/rational_followers|The page on rational followers of that family reports five mechanisms that act on one integer, with where each stops]]:
the first four gain from a first failure of the integer, or from a
second object beside it, and give nothing for an integer that never
fails; the fifth is an open target. No second reader has read those
arguments.

## The number of terms

[[research/spine_potential/g1_tower_kill_l527/log_depth_case/_index|The page of the log-depth family says it for its own target]].
It names three things that a proof there must use at once: that the
multiplier is 1, that the denominator is 1, and that one constant is
the same at every block. The tools on file that use all three are the
Subspace theorem, linear forms in logarithms and rows of bounded
degree; each is limited by the number of terms, and no tool on file
uses all three with a number of terms that grows with the depth. A
report on that page adds a fourth thing, that the exponents of 2 rise
by a or `a + 1` from one block to the next; no second reader has read
it. On
file, each at a fixed number of terms or with a rate far below
linear:
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (i)]],
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]],
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521]],
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]],
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493]]
and
[[theory/g0_cycles/L13500_fast_height_crossing_count/_index|L13500]].
The argument of L13534 reads a number of positions that grows, and the
page on the growth ceiling records where it stops: its hypotheses fail
on a sparse set of positions that no grid fits. A count of solutions
does not bound a height either:
[[theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611 (tier 1) imports the uniform bound `exp((6n)^(3n) (r + 1))` for the number of nondegenerate solutions of an equation in n terms from a group of rank r, and records that it bounds no coordinate height and no location of a solution]].
[[research/g2_divergence/growth_ceiling_l984/outside_counts|A page reports what that count gives for a window of an orbit]]:
for two fixed ends `u, v > 1` and a fixed number `rho` of gaps, at
most `exp((6d)^(3d) (d + 1))` words, with `d = 2 rho + 1`, are
followed by u with the value v at their end, over all lengths. For
one start that says nothing, since at most two lengths can occur; and
the count bounds no length and excludes no single window. *Standing:*
a report; a second reader judged the statement and repaired it, by
fixing the two ends and supplying two steps.

## Readers of fixed size

Several classes of ranks and certificates read from the digits by a
structure of fixed size are closed, each by its own proof:
[[theory/g2_divergence/L13542_discrete_digit_rank_obstruction/_index|digit readers with values in a lattice (L13542)]],
[[theory/g2_divergence/L13554_top_reader_maximum_rank_obstruction/_index|maxima of signed edge sums of one automaton that reads from the top (L13554)]],
[[theory/g2_divergence/L13556_three_state_usage_record_pair/_index|functions of the usage of automata with at most three states, on one record pair (L13556)]],
[[theory/models_computation/non_well_founded_loop_exclusion/L13517_signed_loop_certificate_obstruction/_index|weak signed assignments for the rewriting system, in every dimension (L13517)]],
[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|squared norms of affine readers in dimension at most 3 (L13518)]],
and the automaton weights of
[[theory/models_computation/weak_proper_interpretations/L5301_natural_weak_properness_obstruction/_index|L5301]],
[[theory/models_computation/weak_proper_interpretations/L5336_real_max_plus_obstruction/_index|L5336]],
[[theory/models_computation/weak_proper_interpretations/L5342_sparse_real_min_plus_obstruction/_index|L5342]]
and
[[theory/models_computation/non_well_founded_loop_exclusion/L5358_prefix_monotone_potential_obstruction/_index|L5358]],
all of tier 0; the statement of L5301 names the results it assumes.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions has four reports on ranks beyond these, and says which classes stay outside]].
[[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|A page reports that no rank is a real matrix reader of the digits of `n + 1` whose least dimension is at most four]]:
the matrices may be singular and need not commute, and the values
need not lie in a lattice. A second reader judged that it stands. The
page claims nothing in dimension five or more.
[[research/g2_divergence/growth_ceiling_l984/deletion_scores_and_digit_sums|A page has four reports on scores read from the digits with no machine of fixed size]].
The score that counts the binary ones that can be deleted has gains
at even steps that its value at the start does not bound, and with
any fixed weights its gain at one even step is unbounded. The binary
digit sums of fixed multiples of `n + 1` rise by a bounded amount at
even steps and by unbounded amounts at odd steps. A second reader
judged each statement, two of them after a repair. The page says that
it has no statement about every score read from the digits.
These say what a certificate cannot be. They do not say that the floor
needs one.

## For L526: a nonnegative dual vector on words of 1s and 2s

This barrier is for a route to L526, not for the floor.
[[research/spine_potential/no_nontrivial_t_cycles_l526/whole_conductor_proof_map|Section B of the map of candidate proofs for L526 has step B: for a cycle word, a nonnegative vector of the dual lattice of height strictly between 0 and 1, which shows that the word is not integral]].
[[theory/g0_cycles/L13570_step_b_criterion_on_one_two_words/_index|L13570 (tier 0): on a word of 1s and 2s with positive conductor such vectors are one for each position with the letters (1, 2) and state below 3, and an integral word of 1s and 2s other than `(2, ..., 2)` has every state at least 3]].
So a proof that step B holds on every word of 1s and 2s that the
exclusions on file leave would have to prove that they leave none:
step B covers that residual only if it is empty. This closes one use
of the lattice and not the lattice. The second reader of the claim's
argument notes that the lattice as a whole detects integrality: every
vector of it has an integer height exactly when every state is an
integer. *Standing:* proved, tier 0; the argument is from the closing
text of working notes, a second reader read it line by line and
repaired its count of classes, and a further reader found that the
repair stands.

## The list of controls

[[research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls|The page of rational controls ends with one list: each start or family, what it has and what it lacks]].
It is the list against which an argument for a floor should be read.
The same page says what the list does not give: no bound on any orbit,
no control at or below `c_0` for the floor on rationals, and no
statement that the properties named are all that a proof needs.

One computation on other multipliers is not on that list.
[[research/g2_divergence/growth_ceiling_l984/reported_obstructions|The page of reported obstructions records it as an earlier computation, not rerun there]]:
for the maps that send an odd x to `(a x + 1)/2` with a = 5, 7 and 9,
the least start whose first T letters have s even ones has about as
many binary digits as for a = 3, at the three clocks tested. So that
computation finds no sign that the multiplier 3 matters to (LF).

## The search behind "no control is known"

That sentence is the page of rational controls' own.
[[research/kills_and_linear_floor/targets|The page of targets records the search that was run again for it]]:
none of the lines read has a family of positive rationals on which the
floor by height fails at a constant `c <= c_0`. No search of the
literature was run for this page.
