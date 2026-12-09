---
name: research/g2_divergence/growth_ceiling_l984/rational_twins_and_controls
title: Rational and p-adic controls for proofs of the linear floor
desc: |
  Reports on rational and p-adic starts with properties of an integer
  orbit that a proof might use, and too few even steps or gaps: a
  start in Z[1/p] with the real size and the valuation inequality of
  an integer; cycles of long period and small height at every
  density above 1 - log_3 2; negative rationals of fixed height;
  cycles on which the estimates of Simons and de Weger hold (now sharp
  to constant 1 by L13578 and classified for m <= 4 by L13579); a
  rational with five gaps; and proved (GF+) / (RF_(c_0)) bounds and
  witnesses (L13580–L13582). A proof must exclude each control.
tags: []
sources: []
created: 2026-12-04T02:06:29Z
updated: 2026-12-08T22:53:40Z
---

# Rational and p-adic controls for proofs of the linear floor

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page lists rational and p-adic starts that have the properties
of an integer orbit that a proof of the linear floor might use, and
that have too few even steps or too few gaps. A proof has to use a
property that each of them lacks. The page proves nothing about an
orbit.**

The linear floor (LF) of
[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_index|L13535 (tier 0), which has five equivalent forms of it]],
has no proof in the corpus. Each object below is a test for a
proposed argument: if every property of the start that the argument
uses also holds for the object, the argument proves something false.
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has the statements that are the floor in other words]],
and its notation is used here.

**Standing of what is here.** Every section is a report: a statement
and its argument, taken from working texts and restated in the
notation of this folder. A second reader is a reader who did not
write the text. Each section says whether a second reader confirmed
the statement by a proof or a program of its own. Where a section
says that the argument was checked line by line, the author of this
page checked every step as it stands here when the page was written.
Where it says that an object was recomputed, the author rebuilt it
from its definition with exact integers and fractions, by a program
that is not in the repository. Neither is a review, and nothing on
this page has a tier.

## Notation

`T` is the shortcut map on the rationals with odd denominator, with
the parity of the numerator: `T(x) = x/2` at an even x and
`(3x + 1)/2` at an odd x. Put `y = x + 1`, so that an odd step is
`y -> 3y/2` and an even step is `y -> (y + 1)/2`; a capital Y is a
value of y along an orbit. `E_t(x)` is the number of even terms
among the first t, `b(n)` the bit length of an integer, `v_2` and
`v_3` the 2-adic and the 3-adic valuation, `alpha = log2 3`, and
`c_0 = 1 - 1/alpha = 0.36907...` As on the page of equivalent forms,
(LF_c) is the floor `E_t(n) >= c t - B (1 + b(n))` on the positive
integers; a word is a sequence of letters O and E; a rational y with
odd denominator follows a word w of N letters exactly when
`y + S(w)` lies in `2^N Z_(2)`; and a gap, a run and the head of a
run are a block of even terms, a block of odd terms and its first
term.

- **The cycle of a word.** Let u be a word of n letters, K of them
  O, with a letter O, a letter E and `2^n > 3^K`. Then
  `y(u) = 3^K S(u)/(2^n - 3^K)` is a positive rational with odd
  denominator, `y(u) + S(u) = 2^n S(u)/(2^n - 3^K)` lies in
  `2^n Z_(2)`, so `y(u)` follows u, and it returns to itself after n
  steps because `y_n = 3^K 2^(-n) (y_0 + S(u))`. Its phases are the
  `y(u')` for the rotations `u'` of u. Every phase has `y > 1`, that
  is `x > 0`: a value in `(0, 1)` increases at each step, the value
  1 is fixed, and a value above 1 stays above 1. If u is not a power
  of a shorter word, the n phases are pairwise distinct.
- **The height.** For a positive rational x with odd denominator,
  `H(x)` is the larger of its numerator and its denominator in
  lowest terms, as on the card of L13553. If `y = x + 1 = P/s` in
  lowest terms, then `H(x) < P <= 2 H(x)`.
- **(RF_c), the rational floor.** There is B with
  `E_t(x) >= c t - B (1 + log2 H(x))` for every positive rational x
  with odd denominator and every `t >= 0`. Its case of the integers
  gives (LF_c), with the same B.
- **(V2), the valuation inequality.** `Y >= 2^(v_2(Y))`. For
  `Y = P/s` in lowest terms it says that the odd part of P is at
  least s. Every positive integer Y has it. At the head of a run of
  k odd terms, `Y = 2^k a` with `v_2(a) = 0`, and a is the
  **quotient** of the head.

**What a control is.** Let X be a set of starts with a size h that
agrees with the bit length on the positive integers, up to a
constant. If the floor with the size h fails on X, then no argument
proves (LF) that uses only properties that every member of X has.

## A start in Z[1/p]

Fix a prime `p >= 5`. For a start `y_0` in `Z[1/p]` and a window of
N steps, consider four properties.

- **(H1)** The orbit is that of the map itself: every correction is
  `+1`, at its own place.
- **(H2)** Every `y_i > 1`.
- **(H3)** Every `y_i` is in `Z[1/p]`, so that it has a residue
  modulo every integer prime to p.
- **(H4)** `y_i >= 2^(v_2(y_i)) 3^(v_3(y_i))` for every `i <= N`.

A positive integer `y_0 >= 2` has all four.

**Lemma 1 (the floor that these give).** Let `y_0 > 0` be rational
with odd denominator, with (V2) at every time before N, and let E be
the number of even letters among its first N. Then

    N <= E + log2(y_0) (alpha^(E+1) - 1)/(alpha - 1).

For a positive integer `n = y_0 - 1` this gives
`E_N(n) >= log_alpha(1 + (alpha - 1)(N - E)/b(n)) - 1`.

**Argument.** Write the first N letters as
`O^(r_0) E O^(r_1) E ... E O^(r_E)` with `r_j >= 0`, let `Y_j` be the
value at the start of the run j, and `L_j = log2 Y_j`. A run of
`r_j` odd letters needs `v_2(Y_j) >= r_j`, so (V2) gives
`r_j <= L_j`. The value at the end of the run is
`(3/2)^(r_j) Y_j >= 1`, and `(a + 1)/2 <= a` for `a >= 1`, so
`L_(j+1) <= L_j + (alpha - 1) r_j <= alpha L_j`. Hence
`r_j <= alpha^j L_0`, and `N - E` is the sum of the `r_j`.

**Lemma 2 (the control).** For every prime `p >= 5` and all integers
`b >= 4` and `E >= 0` there is `y_0` in `Z[1/p]` with
`2^b <= y_0 < 2^b + 1` that has (H1) to (H4) through N steps, with
exactly E even letters among the first N, where

    N >= E + (b - 4) (alpha^(E+1) - 1)/(alpha - 1).

**Argument.** *The word.* Put `r_0 = b`, `u_0 = 1`, and for `j < E`

    r_(j+1) = floor(log2(3^(r_j) u_j + 1)) - 1,        u_(j+1) = (3^(r_j) u_j + 1)/2^(r_(j+1) + 1).

Then `1 <= u_j < 2` and `r_(j+1) > alpha r_j - 2`. With
`gamma = 2/(alpha - 1) < 4` this is
`r_(j+1) - gamma > alpha (r_j - gamma)`, so
`r_j >= alpha^j (b - gamma) + gamma >= b`, and the sum of the `r_j`
is at least `(b - 4)` times the sum of the `alpha^j`. Let w be the
word `O^(r_0) E O^(r_1) E ... E O^(r_E)` and N its length.

*The start.* Let r be the least positive integer that follows the
word w E. Choose k with `p^k >= 3 * 2^(N+1)` and an integer a such
that `y_0 = r + 2^(N+1) a/p^k` lies in `[2^b, 2^b + 1)` and
`v_3(y_0) = 0`. This is possible: the interval holds three
consecutive values of a, and their `y_0` have three residues modulo
3. Since `a/p^k` is in `Z_(2)`, `y_0` follows w E.

*The properties.* At each time the value is an increasing affine
function of the start, and the real orbit of `2^b` along w has the
value `2^(r_j) u_j` at the start of the run j. So the value `Y_j` of
the orbit of `y_0` there is at least `2^(r_j) u_j`. The run j has
`r_j` odd letters and then a letter E, so `v_2(Y_j) = r_j` exactly:
`Y_j = 2^(r_j) U_j` with `v_2(U_j) = 0` and `U_j >= u_j >= 1`. For
`j >= 1`, `Y_j = (3^(r_(j-1)) U_(j-1) + 1)/2` is `1/2` modulo 3, so
`v_3(U_j) = 0`; and `v_3(U_0) = 0` by the choice of a. At the place
i of the run j the value is `2^(r_j - i) 3^i U_j`, with the
valuations `r_j - i` and i, and it is at least `2^(r_j - i) 3^i`.
That is (H4) at every time up to N, and (H2) follows. (H1) and (H3)
hold because the orbit is that of the map and stays in `Z[1/p]`.

**What it says.** On the starts with (H1) to (H4) the best floor is
a logarithm. Lemma 1 holds there. By Lemma 2, for `b >= 5` some such
start has `log2 y_0 < b + 1` and `E_N = E <= log_alpha(N/(b - 4))`.
So no argument that uses only the map, positivity, the real size of
the start, residues modulo integers prime to p, and (H4) at every
time proves the squared logarithm of
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0)]],
or (LF_c) for any `c > 0`, or more than `log_alpha(N/b) + O(1)` gaps
in a window. For each prime `p >= 5`, a proof of a floor beyond the
logarithm has to use a property of the integers that fails in
`Z[1/p]`.

**Where the start differs from an integer.** The construction takes
a denominator `p^k >= 3 * 2^(N+1)`. In the seven instances below the
denominator in lowest terms is still above `2^(N+1)`, so the height
is above `2^N`.
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|Clause (d) of L13555 (tier 0), the squared logarithm for positive rationals by the size of numerator plus denominator]],
says nothing at that height.

**On file.**
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|Clause (b) of L13560 (tier 0) has the logarithmic floor for positive rationals with the height in place of the real size]].
Lemma 1 has the real size and (V2) in its place.

**Instances, recomputed for this page.** The least is
`(p, b, E) = (5, 5, 3)`: the word is `O^5 E O^6 E O^9 E O^13`,
`N = 36`, and

    y_0 = 24529832518432/5^17 = 32.1517...

Seven starts were rebuilt and followed, with (H1) to (H4) checked at
every time.

| p | b | E | N | runs | denominator |
|---:|---:|---:|---:|---|---|
| 5 | 5 | 3 | 36 | 5, 6, 9, 13 | `5^17` |
| 7 | 5 | 4 | 57 | 5, 6, 9, 13, 20 | `7^22` |
| 13 | 5 | 5 | 89 | 5, 6, 9, 13, 20, 31 | `13^25` |
| 5 | 4 | 6 | 105 | 4, 5, 7, 10, 15, 23, 35 | `5^46` |
| 11 | 8 | 4 | 106 | 8, 11, 17, 26, 40 | `11^32` |
| 5 | 6 | 6 | 185 | 6, 8, 12, 18, 27, 42, 66 | `5^81` |
| 5 | 6 | 13 | 4382 | 6, 8, 12, ..., 1015, 1608 | `5^1888` |

**Standing.** *Report.* From a working text. A second reader
confirmed this by a program of its own, which rebuilt five starts,
and read the two lemmas line by line. The arguments on this page
were checked line by line when it was written.

## Height above the constant c_0

A start may be a positive rational of small height. Then the size
`log2 H(x)` stands in for the bit length, and the floor in question
is (RF_c).

### Cycles with one run

[[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|Clause (b) of L13553 (tier 0) has the cycles of the words `O^K E^(n-K)`, through `x = (3^K - 2^K)/(2^n - 3^K)`, whose even steps have any rational density in `(c_0, 1)`]].
So (RF_c) fails for every `c > c_0`. Two facts are added here.

- **The denominator can avoid any finite set of primes.** For a
  finite set of primes above 3, let m be the least common multiple
  of the `p - 1`. If `K = 0` and `n = 1` modulo m, then
  `2^n - 3^K = 1` modulo each p of the set. Recomputed:
  `(K, n) = (3180, 5041)` has a denominator of 5040 bits that is 1
  modulo 5, 7, 11 and 13, and even steps of density `0.36917...`
- **At `c_0` itself these starts are no control.** From the head x
  of such a cycle, `E_t(x) >= c_0 t - (1 + log2 H(x))` for every t.
  Indeed `x + 1` has a numerator divisible by `2^K`, so
  `K <= 1 + log2 H(x)`. For `t = j n + r` with `0 <= r < n`,
  `E_t(x) = j (n - K) + max(0, r - K)`. Here
  `j (n - K) >= c_0 j n`, because `n > alpha K`, and
  `max(0, r - K) - c_0 r >= -c_0 K`.

The numerator of `x + 1` on such a cycle has at most n bits, and
about n bits in the examples. So these cycles fail (RF_c) only on
windows of many periods, in which the values repeat.

### Superposition cycles

**The cells.** Fix integers `A >= 4` and G with `2^(A + G) > 3^A`;
then `G >= 3`. Put `n_0 = A + G` and `lambda = 3^A/2^(n_0)`, and

    W_0 = O^(A-1) E^(G-1) O E,        W_1 = O^(A-1) E^G O.

**The word.** Fix `k >= 1`, `m >= k` and distinct primes
`p_1, ..., p_k`. Put `g_l = m p_l` and `J = m p_1 ... p_k`. For
`0 <= j < J` let `f_j = 1` if `j = l - 1` modulo `g_l` for some l,
and `f_j = 0` otherwise. Let w be the word
`W_(f_0) W_(f_1) ... W_(f_(J-1))`, of `n = n_0 J` letters.

**Statement.** The cycle of w is a cycle of positive rationals with:

1. n pairwise distinct phases;
2. in lowest terms a denominator that divides the least common
   multiple of the numbers `D_g = 2^(n_0 g) - 3^(A g)` for g in
   `{1, g_1, ..., g_k}`, so that it has at most
   `n_0 (1 + g_1 + ... + g_k)` bits;
3. every phase `y < R`, with
   `R = (3/2)^A (k + 5)/(4 (1 - lambda)) + 2`;
4. even steps of density `G/n_0`.

**Argument.** *The cells.* After `O^(A-1) E^(G-1)` the value is
`u = ((3/2)^(A-1) y + 2^(G-1) - 1)/2^(G-1)`. Then O E gives
`3u/4 + 1/2` and E O gives `3u/4 + 3/4`. So in y the cell `W_f` is
`y -> lambda y + d_f`, with `d_1 - d_0 = 1/4` and
`d_0 = (3/4)(1 - 2^(1-G)) + 1/2`, which lies between `17/16` and
`5/4`.

*The phases at the starts of the cells.* They are the periodic
solution of `Y_(j+1) = lambda Y_j + d_(f_j)`, which is

    Y_j = d_0/(1 - lambda) + (1/4) sum over l of lambda^(i_l(j) - 1)/(1 - lambda^(g_l)),

where `1 <= i_l(j) <= g_l` is the distance back from j to the last
cell of the progression l.

*Part 2.* `1 - lambda^g = D_g/2^(n_0 g)`, so `Y_j` times the least
common multiple is in `Z[1/2]`. As the cycle point of a word, `Y_j`
has an odd denominator. So its denominator divides the least common
multiple, and the other phases, which are images of the `Y_j` under
the letters and have odd denominators too, have denominators that
divide it.

*Part 3.* `Y_j <= (d_0 + k/4)/(1 - lambda)`, which is below
`(k + 5)/(4 (1 - lambda))`, and inside a cell every value is below
`(3/2)^A Y_j + 2`.

*Part 1.* In each cell the first `A - 1` letters are O and the next
is E. The last letter of `W_1` is O, and the other letter O of
`W_0` stands between two letters E. So the runs of at least
`A - 1 >= 3` odd letters of w are the first runs of the cells, each
with one more letter in front after a cell `W_1`, and each is
followed by the letter E at the place `A - 1` of a cell. A rotation
of w that gives w back keeps those places, so it is a rotation by
whole cells, and then a period of the sequence f. The classes
`l - 1` modulo m hold the ones of f, with the densities `1/p_l`,
which are distinct. So a period of f keeps each of these classes,
is a multiple of m, and then is a multiple of every `g_l`, hence of
J. So w is not a power of a shorter word.

*Part 4.* Each cell has G letters E among `n_0`.

**Corollary.** For every `c > c_0` and every B there are a positive
rational x with odd denominator and a t such that the values
`x, T(x), ..., T^t(x)` are pairwise distinct and
`E_t(x) < c t - B (1 + log2 H(x))`.

**Argument.** The ratios `G/n_0` of the cells come as near to `c_0`
from above as wanted; take a cell with `G/n_0 < c`, `m = k` and the
first k odd primes. From any phase, the window of `t = n - 1` steps
has pairwise distinct values and
`c t - E_t >= (c - G/n_0) n - c`, with `n >= n_0 k 3^k`. And
`log2 H(x) < n_0 (1 + k^2 p_k) + log2 R`. The first grows like
`3^k` and the second like `k^2 p_k`.

**What it says.** Above `c_0` the rational floor fails also on
windows in which no value repeats, at heights that are small against
the length of the window. An argument that uses the height of the
start and the absence of a repeated value, and not that the
denominator is 1, proves (LF_c) for no `c > c_0`.

**Instances, recomputed for this page.** With `A = 5` and `G = 3`
the cells are `O^4 E^2 O E` and `O^4 E^3 O`, `lambda = 243/256`, and
the even steps have density `3/8`.

| m | primes | period n | denominator, bits | largest numerator of y, bits |
|---:|---|---:|---:|---:|
| 2 | 3, 5 | 240 | 113 | 119 |
| 2 | 11, 13 | 2288 | 371 | 378 |
| 3 | 5, 7, 11 | 9240 | 508 | 515 |
| 4 | 3, 5, 7, 11 | 36960 | 741 | 748 |

On the cycle of period 36960 every phase has `14.4 < y < 113.2`.
From any phase, the window of `t = 36959` steps has pairwise
distinct values and `(2/5) t - E_t > 923`, while the numerator P of
every phase has `1 + log2 P < 749`. So (RF_c) with `c = 2/5` fails
there for every `B <= 1.2`. On every window of that cycle
`c_0 t - E_t < 1.9`. (V2) fails at some phases of these four
cycles.

**Cells with short runs: computed instances only.** The construction
was also run with two cells of 138 letters, 87 of them O, in which no
run has more than two odd letters. They are the word of 46 blocks
O E E and O E O of the section "The list", and that word with two
neighbouring blocks exchanged. With `m = 2` and the primes 3, 5 the
cycle has the period 4140 and a denominator of 1933 bits. With
`m = 3` and the primes 5, 7, 11 it has the period 159390, a
denominator of 8698 bits, and numerators of at most 8709 bits. Both
have pairwise distinct positive phases, even steps of density
`51/138`, and `Y > 52 * 2^(v_2(Y))` at every phase. The statement
above is proved for the cells `W_0, W_1` only; for these two cells
there are these two instances, recomputed for this page.

**On file.**
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/mixed_exponent_prime_frontier/word_sensitive_selection/large_gcd_controls|A page of controls for the cycle question L526 has words that are the sum of two periodic sequences of blocks, with even steps of density `2/5`, whose cycle has a denominator far smaller than `2^n - 3^K`]].
The construction here is of the same kind. It has any number of
progressions, cells of density as near to `c_0` as wanted and
pairwise distinct phases, and it is set against the floor.

**Standing.** *Report.* From a working text. A second reader
checked the argument for the cells `W_0, W_1`, and confirmed the
cycles of the table and of the short cells by a program of its own.
The arguments on this page were checked line by line when it was
written.

### Small denominators

Two cycles show how early the failure begins. Both were recomputed
for this page.

- **Denominator 29.** The cycle through `x = 3811/29` has the period
  65, with 41 odd terms, so its even steps have the density
  `24/65 = 0.36923...` Its numerators are a cycle of integers under
  the maps `z -> z/2` and `z -> (3z + 29)/2`.
- **Denominator 5.** The cycle through `x = 187/5` has the period
  27, with 17 odd terms, so its even steps have the density
  `10/27 = 0.37037...`, a little further from `c_0`.

So an argument for (LF_c) with `c > 24/65` has to fail for the map
with `3x + 29` in the place of `3x + 1`, and with `c > 10/27` for
`3x + 5`.

### At the constant c_0 and below

**No control is known there.** Three things are on record.

**A periodic word below the density `c_0` has a negative cycle.** If
a word u with a letter E has `2^n < 3^K`, the fixed point
`3^K S(u)/(2^n - 3^K)` of its map is negative. The section "The
sign" shows that such a point forces the positive integer followers
up.

**What is proved on cycles.** On a cycle of positive rationals with
the phases `y = P_j/s`, the identity (1) of the page of equivalent
forms, which holds for positive rationals, gives for the window of
t steps from the phase j

    alpha (c_0 t - E_t) <= log2(y_(j+t)/y_j) <= log2(P_max/P_j).

So the floor with the constant `c_0` holds on the cycle, with a
constant B that is bounded when the numerators of the cycle are at
most a fixed power of the least one. That is so on the cycles with
one run and on the superposition cycles, where every phase is below
R. For every cycle of positive rationals it is not proved,
and the corpus has no proof of (RF_c) for any `c > 0`.

**Data and certified witness above 1.** Over every `y = P/s > 1` in
lowest terms with s odd and `P < 2^10`, followed for 400 steps, the
largest value of `(c_0 t - E_t)/(1 + log2 P)` is below 0.93 (at
`P/s = 384/275`, `t = 89`). At `P = 32768 = 2^15`,
[[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (3) (tier 0)]]
certifies in exact integer arithmetic that `y_0 = 32768/5921`
(`x_0 = 26847/5921`, `1 + log2 P = 16`, violating (V2) at `t = 0`)
attains `E_98 = 20` and `(98 c_0 - 20)/16 > 1.0105 > 1` (equivalently
`3^62 > 2^98`). Whether `(c_0 t - E_t)/(1 + log2 P)` is bounded over all
positive rationals with odd denominator remains open. For `c > c_0`,
Proposition 6(e) of
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/certificate_barriers|the page of barriers for certificates]]
(where the repetition parameter `m >= 2` is free) refutes `(RF_c)` for
every `c > c_0` and every `B >= 0`, while supplying no control at `c_0`
because its cell even density strictly exceeds `c_0`.

**Standing.** *Report.* The inequality for cycles is from a second
reader's text, and it was checked line by line when this page was
written.

## The sign

**Statement.**

1. `y = 0`, the start `x = -1`, follows the word `O^N` for every N.
2. `y = -4, -6, -9`, the cycle `x = -5, -7, -10`, has the word
   O O E, so even steps of density `1/3 < c_0`.
3. For `d >= 3` the rational `y = -2^(d-1)/(3^(d-1) - 2^d)` is
   negative, it is the fixed point of the map of the word
   `O^(d-1) E`, and it follows `(O^(d-1) E)^m` for every m. Its even
   steps have the density `1/d`, and its height does not change
   with m.
4. If `-P/s`, with integers `P, s >= 1` and s odd, follows a word of
   N letters, every positive integer y that follows the word has
   `s y + P` a positive multiple of `2^N`, so `y >= (2^N - P)/s`.

**Argument.** 1 and 2 are computations. For 3, the fixed point of
`y -> ((3/2)^(d-1) y + 1)/2` is the y given; `3^(d-1) > 2^d` for
`d >= 3`; and `v_2(y) = d - 1` exactly, so y has `d - 1` odd steps
and then an even one. For 4, y and `-P/s` are in one class modulo
`2^N Z_(2)`, so `s y + P` is an integer in `2^N Z_(2)`.

**What it says.**

- By 1, an argument that never uses `y != 0` proves no floor.
- By 2, an argument that holds for every nonzero integer gives
  (LF_c) for no `c > 1/3`.
  [[theory/g2_divergence/L13553_linear_floor_above_critical_density/_index|The card of L13553 has this as a remark, with the mirror cycle 4, 6, 9 of the walks that may subtract one]].
- By 3, the floor with the height in the place of the bit length
  fails for every `c > 0` on the nonzero rationals with odd
  denominator. An argument that uses the height and not the sign
  proves nothing. In integers: with `k = d - 1` and
  `q = 3^k - 2^(k+1)`, the positive integer `3^k - 2^k` lies on a
  cycle of `z -> z/2`, `z -> (3z - q)/2` of length `k + 1` with one
  even step. For `d = 4` the point is `x = -19/11`, with the cycle
  `-19/11, -23/11, -29/11, -38/11`.
- By 4, a negative follower of small height is a certificate for
  the integers and not a model of them: on the words
  `(O^(d-1) E)^m` every positive integer follower is at least
  `(2^(m d) - 2^(d-1))/(3^(d-1) - 2^d)`. Clauses (a) and (d) of
  L13560 have statements of this kind.

**Least numerators of positive rational followers (data).** For a
word w of N letters let `h(w)` be the least P such that `P/s`
follows w for some odd `1 <= s < P`: the least numerator of a
rational `y > 1` with odd denominator that follows w. The table
gives the least `h(w)` over the C words of N letters with at most e
letters E, with its denominator s and the positions of the letters
E of its word.

| N | e | C | least `h(w)` | s | letters E at | recomputed |
|---:|---:|---:|---:|---:|---|---|
| 16 | 2 | 137 | 32 | 13 | 5, 13 | yes |
| 24 | 2 | 301 | 512 | 157 | 9, 16 | yes |
| 32 | 2 | 529 | 8192 | 3117 | 13, 26 | yes |
| 40 | 2 | 821 | 32768 | 29077 | 15, 25 | yes |
| 48 | 2 | 1177 | 969280 | 231487 | 6, 24 | no |
| 64 | 2 | 2081 | 240939136 | 178296277 | 7, 39 | no |
| 16 | 3 | 697 | 32 | 13 | 5, 13 | yes |
| 24 | 3 | 2325 | 400 | 23 | 4, 15, 21 | yes |
| 32 | 3 | 5489 | 4096 | 2367 | 12, 16, 27 | yes |
| 40 | 3 | 10701 | 29504 | 10555 | 6, 15, 27 | no |
| 48 | 3 | 18473 | 229376 | 9907 | 15, 20, 39 | no |
| 24 | 4 | 12951 | 80 | 43 | 4, 10, 14, 15 | yes |
| 32 | 4 | 41449 | 592 | 471 | 4, 6, 16, 23 | yes |

In every row `log2` of the least `h(w)` is within 1.3 of
`(N - log2 C)/2 + 1`, the value at which a count of the pairs of a
word and a denominator expects a first follower. So at these sizes
the least height of a positive rational follower of a sparse word
is about the square root of `2^N/C`. A control for (RF_c) at a
small c would show as a least height of `2^(o(N))`, and none shows.
This is data. It proves nothing.

**Standing.** *Report.* The statement is from a working text, and a
second reader confirmed it by a proof of its own. The argument on
this page was checked line by line when it was written, and the
points of 3 were recomputed for `d <= 40`. The table was computed in
the working text. A second reader ran that program again and
confirmed the two rows with `N <= 24` and `e = 2` by a search of its
own. The nine rows marked were recomputed for this page by a search
over every word and every odd denominator; the other four were not.

## The valuation inequality on rational cycles

For a cycle of positive rationals with m runs, in cyclic order, let
the run i have `k_i` odd terms and the head `x_i`, with the quotient
`a_i`, so that `x_i + 1 = 2^(k_i) a_i`, and let `l_i` even terms
follow it. Put `K = k_1 + ... + k_m`, let n be the period,
`Lambda = n ln 2 - K ln 3`, and
`S_m = (alpha^m - 1)/(alpha - 1)`.

**Statement.**

1. On an orbit of a positive rational with odd denominator, (V2)
   holds at every point of a stretch if and only if the quotient is
   at least 1 at every head in the stretch, and at its first point
   read as a head.
2. On every cycle of positive rationals with odd denominator,
   `2^n/3^K` is the product over i of the factors
   `1 + (2^(l_i) - 1)/(3^(k_i) a_i)`, and `Lambda` is positive and
   less than the sum of the `1/x_i`.
3. If every `a_i >= 1`, then
   `log2(x_(i+1) + 1) <= alpha log2(x_i + 1)` for every i, and
   `K <= S_m log2(x_min + 1)`, with `x_min` the least head. Also
   `x_i >= 2^(k_i) - 1`, so `Lambda` is less than the sum of the
   `1/(2^(k_i) - 1)`.
4. Conditional on a lower bound for `Lambda`. Fix m, a real `mu` and
   `K_0 >= 1`. A cycle with m runs, every `a_i >= 1`, `K >= K_0` and
   `Lambda >= K^(-mu)` has `K < S_m log2(1 + m K^mu)`. So if every
   such cycle with `K >= K_0` has `Lambda >= K^(-mu)`, the cycles
   with m runs and every `a_i >= 1` are finitely many. With the
   bound of L328 as the hypothesis, every one of them has
   `K < S_m log2(1 + (360/ln 2) m K^(133/10))`.

**Argument.** *Part 1.* Inside a run from a head `Y = 2^k a` the
points are `3^j 2^(k-j) a`, with the valuation `k - j` and the
quotient `3^j a >= a`. At an even term `v_2(Y) = 0` and `Y > 1`.

*Part 2.* After the run i the value of y is `3^(k_i) a_i`, and the
`l_i` even steps give `x_(i+1) = (3^(k_i) a_i - 1)/2^(l_i)`. So

    2^(l_i + k_(i+1)) a_(i+1) = 3^(k_i) a_i + 2^(l_i) - 1.

Divide by `3^(k_i) a_i` and multiply over the cycle: the quotients
cancel, and the powers of 2 and of 3 give `2^n/3^K`. Since
`3^(k_i) a_i = 2^(l_i) x_(i+1) + 1` exceeds
`(2^(l_i) - 1) x_(i+1)`, each factor is below `1 + 1/x_(i+1)`, and
`ln(1 + u) < u`.

*Part 3.* `a_i >= 1` gives `2^(k_i) <= x_i + 1`, so
`3^(k_i) a_i = (x_i + 1)(2^(k_i))^(alpha - 1) <= (x_i + 1)^alpha`.
As `l_i >= 1`,
`x_(i+1) + 1 <= (3^(k_i) a_i + 1)/2 <= (x_i + 1)^alpha`. The least
head is the least element of the cycle. From it, the head j places
later has `k <= log2(x + 1) <= alpha^j log2(x_min + 1)`; sum over
`j < m`.

*Part 4.* By 2, `Lambda < m/x_min`, so `x_min < m K^mu`, and 3 gives
the bound, whose right side is at most
`S_m (log2(1 + m) + max(mu, 0) log2 K)`. So K is bounded. By 3 every
head is at least 1, so `Lambda < m` and `n < alpha K + m/ln 2`. A
word has at most one cycle, the fixed point of an affine map of
slope `3^K/2^n < 1`, and there are finitely many words.
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 (tier 1) puts `alpha` at a distance above `1/(360 q^(143/10))` from every `p/q` with integers p and `q >= 1`, derived from a proposition of Rhin]];
[[../library/rhin_1987_pade_effective_measures/proposition|the library has that proposition as a checked statement, used as published]].
With `p = n` and `q = K` it gives
`Lambda > (ln 2/360) K^(-133/10)` for every `K >= 1`, which is the
hypothesis with `mu = 143/10` and `K_0 = 520`.

**What it says.**

- **(V2) is not integrality.** By 1 it is the real inequality
  `a >= 1` at the heads. The cycle
  `23/5, 37/5, 58/5, 29/5, 46/5` has `Y/2^(v_2(Y)) >= 7/5` at each
  of its five points.
- **The estimates of Simons and de Weger hold on rational cycles.**
  Part 2 is Lemma 4 of
  [[../library/simons_de_weger_2010_mcycles_bounds/_index|their paper on cycles with m runs]].
  Part 3 is the argument of its Lemmas 6 and 7, without the bound
  from a verified range that the paper carries: those proofs use the
  quotients only through the estimate `a_i >= 1`. So the arguments
  above are the paper's, and they do not use that the `a_i` are
  integers.
- **Beside L116.**
  [[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|Clause (A) of L116 (tier 0) records that the run condition, that `2^(k_i)` divides `z_i + 1`, is the only integrality input of those estimates]].
  What is added here: the estimates use that condition only as
  `z_i + 1 >= 2^(k_i)`; some cycles of rationals that are not
  integers have it at every head; and the bound
  `K <= S_m log2(x_min + 1)` holds on them. So an argument whose
  only arithmetic input is `a_i >= 1` excludes no cycle of the four
  below.
- **Beside L1056.**
  [[theory/g0_cycles/L1056_small_raw_cycle_norm/_index|The word that refutes L1056, with 61 odd steps among 97, has a cycle of positive rationals with every quotient above 1 and runs of at most three odd terms]].
  The four cycles below have few runs, which grow from a short one.
- **Finitely many for each m, given the bound for `Lambda`.** Part 4
  is conditional on that bound and on nothing else. With L328 it
  leaves `K <= 96, 310, 693, 1356` for `m = 1, 2, 3, 4`, computed
  for this page. It excludes no cycle: the four below are among the
  finitely many. It is not uniform in m, since `S_m` grows like
  `alpha^m`: the word with 473 runs of 16 odd terms and gaps of 9
  or 10 even terms, `(K, n) = (7568, 11995)`, has a cycle with every
  quotient above `1.97`. And it needs the quotients: the word
  `O E^l` has the cycle through `1/(2^(l+1) - 3)` for every
  `l >= 2`, with `K = 1` and unbounded n.

**Four cycles, recomputed for this page.** Each is the cycle of the
word with the runs and gaps given. Each is positive, has pairwise
distinct phases, is not a cycle of integers, and has (V2) at every
point.

| m | K, n | runs `k_i` | gaps `l_i` | least `Y/2^(v_2(Y))` | `K/log2(x_min + 1)` | `S_m` |
|---:|---|---|---|---|---|---|
| 2 | 3, 5 | 2, 1 | 1, 1 | `7/5` | `1.2070...` | `2.5849...` |
| 3 | 17, 27 | 5, 5, 7 | 1, 2, 7 | `1.0069...` | `3.3932...` | `5.0970...` |
| 4 | 41, 65 | 6, 9, 13, 13 | 1, 1, 1, 21 | `1.0661...` | `6.2298...` | `9.0786...` |
| 6 | 94, 149 | 4, 8, 12, 18, 27, 25 | 1, 1, 1, 1, 1, 50 | `1.0296...` | `13.3899...` | `25.3915...` |

Their least heads are

    23/5,
    158534627/5077565,
    39843293281532157731/420491770248316829,
    857678326739035512117949213887841593768705097/6658797337875234031939788887132653648015943,

with the denominators `2^5 - 3^3`, `2^27 - 3^17`, `2^65 - 3^41` and
`2^149 - 3^94`, a number of 143 bits. The even steps have the
densities `2/5`, `10/27`, `24/65` and `55/149`. The ratio of the last
two columns is `0.46...`, `0.66...`, `0.68...` and `0.52...`
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (tier 0)]]
resolves the sharpness question for all `m`: primitive (V2) positive
rational cycles exist unconditionally for every `m >= 1` with
`K/(S_m log2(x_min + 1)) > 0.28`, and under `L328` they satisfy
`K/(S_m log2(x_min + 1)) >= 1 - 100/m -> 1` for every `m >= 650`. Thus
Simons and de Weger's constant `1` is asymptotically exact on (V2)
rational cycles, and no argument whose sole arithmetic input is (V2)
can improve `K <= S_m log2(x_min + 1)` by any constant factor below `1`.

**Complete classification for `m = 1, 2, 3, 4` under L328.**
[[theory/g0_cycles/L13579_v2_rational_cycle_classification_m4/_index|L13579 (tier 0)]]
completes and certifies in exact integer arithmetic the finite list of
all primitive (V2) positive rational cycles across all periods `n >= 1`
for `m <= 4` under L328: the joint filter `0 < Lambda < m` and
`K <= S_m log2(1 + m/Lambda)` leaves exactly `2, 11, 33, 84` surviving
`(K, n)` pairs (max surviving `K = 1, 10, 29, 46`), and exact
enumeration yields exactly `1, 5, 35, 1833` primitive (V2) cycles for
`m = 1, 2, 3, 4` respectively, with maximum realized `(K, n)` equal to
`(1, 2)`, `(5, 8)`, `(17, 27)`, and `(41, 65)` (including `122`
primitive cycles at `m = 4, n <= 25`, and `0, 1, 1, 6` non-primitive
cycles).

**Formalized works on rational cycles.** A scan of an outside
collection of formalized papers, made on 2026-12-06, found in its works
on rational and 2-adic cycles no family of the kind that the question
above asks for: by one reading, which was not checked against the Lean
text, what they state for rational cycles is that each periodic code is
the code of exactly one rational, which
[[theory/g0_cycles/L6_cycle_algebra_package/_index|parts (ii) and (iii) of L6 (tier 0) have]],
and the one cycle with every quotient at least 1 that they give is the
cycle through `23/5` of the table above
([[../library/paperlib_2026_formalized_papers_lean_library/_index|the card of the collection's library says what was read]]).

**Standing.** *Report.* From a working text. A second reader
confirmed parts 1 to 3 by a proof or a program of its own; its
program rebuilt the four cycles. Another second reader judged that
part 4 stands, as a statement conditional on the bound for `Lambda`.
It read Rhin's proposition in print, made the inequality strict,
and built the cycle with 473 runs; it did not check Rhin's proof or
the derivation of L328. The argument on this page was checked line
by line when it was written, and the cycle with 473 runs was built
again for part 4.

## What each input gives for the gaps of a window

The gap floor (GF) of the page of equivalent forms asks for more
than `c log2 N` gaps among the first N terms of n when
`N >= 10 (1 + b(n))`. This section says how many gaps each kind of
input gives at that ratio.

**Statement.**

1. **Sizes give four.** If the first N terms of an integer `n >= 1`
   hold s gaps, then
   `N <= log2(n + 1) (1 + alpha + ... + alpha^s) + s`. So
   `N >= 10 (1 + b(n))` forces `s >= 4`.
2. **The real size, the class modulo `2^N` and (V2) give no more
   than five.** Let w be a word `O^(k_1) E^(l_1) ... O^(k_r) E^(l_r)`
   of N letters, with all `k_i, l_i >= 1`, and let `Y* > 0` be a
   real number such that the real numbers `y_1 = Y*`,
   `y_(i+1) = ((3/2)^(k_i) y_i - 1)/2^(l_i) + 1` have
   `y_i >= 2^(k_i)` for every i. Then for every `t >= 1` there is a
   positive rational `Y = P/s` with `s = 2^(N+t) + 1` and
   `0 <= Y - Y* < 2^(-t)` that follows w and has (V2) at each of the
   N points of the window. For every `b >= 10` there is one with
   `2^(b-1) <= Y < 2^b + 1`, `N >= 10 (1 + b)` and exactly five
   gaps.
3. **A small height alone gives no more than eleven.** The cycle of
   `O^41 E^24`, through `x = (3^41 - 2^41)/(2^65 - 3^41)`, has
   `y = P/s` with P of 65 bits. Its first `N = 715` terms are eleven
   periods, `N >= 10 (1 + 65)`, and they hold eleven gaps. The same
   holds for every word `O^d E^g` with `2^(d+g) > 3^d` and
   `d + g >= 10`, while `log2 N` grows.

**Argument.** *Part 1.* Let `u_0, ..., u_s` be the lengths of the
runs, the first and the last possibly 0, `g_1, ..., g_s` those of
the gaps, and `U_j = u_0 + ... + u_j`, with `O_t` the number of odd
terms before the time t. The number `2^t y_t/3^(O_t)` does not
change at an odd step, and a gap of g even terms that begins at x, a
positive multiple of `2^g`, multiplies it by `(x + 2^g)/(x + 1)`,
which is below 2. So at the start of the run j,
`log2 y <= log2(n + 1) + j + (alpha - 1) U_(j-1) - (g_1 + ... + g_j)`.
There `2^(u_j)` divides the positive integer y, so
`u_j <= log2 y`. With `g_i >= 1` this gives
`U_j <= log2(n + 1) + alpha U_(j-1)`, so
`U_j <= log2(n + 1) (1 + ... + alpha^j)`. At the start of the last
run the same bound, with the gaps kept, is
`u_s + g_1 + ... + g_s <= log2(n + 1) + (alpha - 1) U_(s-1) + s`,
so `N <= log2(n + 1) + alpha U_(s-1) + s`; if the window ends inside
its last gap, the bound at the time N gives the same. And
`1 + alpha + alpha^2 + alpha^3 < 9.08`, while
`9.08 b + 3 < 10 (1 + b)` and `log2(n + 1) <= b(n)`.

*Part 2.* The rationals with odd denominator that follow w are one
class r modulo `2^N`. Let P be the least integer with `P >= Y* s` and
`P = r s` modulo `2^N`. Then `0 <= P/s - Y* < 2^N/s < 2^(-t)`, and
`P/s` follows w. Its heads satisfy the recursion of the `y_i` from a
first value that is at least `y_1`, and the maps increase, so the
head i is at least `y_i >= 2^(k_i)`; its valuation is `k_i`, because
w has `k_i` letters O there and then a letter E. So every quotient
is at least 1, and part 1 of the section before gives (V2) at every
point. For the last sentence take `Y* = 2^(b-1)`,
`k_i = floor(log2 y_i)` and `l_i = 1`. Then
`log2 y_(i+1) >= alpha log2 y_i - alpha`, so five runs, each with
its even letter, have more than
`(b - 1 - c) (1 + alpha + ... + alpha^4) + 5c` letters, with
`c = alpha/(alpha - 1)`, and this is at least `10 (1 + b)` for
`b >= 10`. The last run can be shortened to make `N = 10 (1 + b)`.

*Part 3.* `y = 2^d (2^g - 1)/(2^(d+g) - 3^d)` has a numerator below
`2^(d+g)`, and eleven periods are `11 (d + g) >= 10 (1 + d + g)`
terms.

**What it says.** Part 1 uses the real size and, at the head of
each run, (V2). By part 2 an argument with these inputs and the
class of the start modulo `2^N` gives at most five gaps at this
ratio, whatever N. By part 3 an argument that uses the height of the
start and nothing else gives at most eleven, and at most ten by the
cycles with `d = g = 4j` of the subsection below. The cycle of part 3
fails (V2) at its head, where the quotient is below `10^(-10)`; the
rational of part 2 has a denominator above `2^N`.

Three proved tier-0 claim cards narrow the combined "(V2) plus small
numerator" gap floor `(GF+)` (`N >= 10 (1 + log2 P_0)`):

- [[theory/g2_divergence/L13580_v2_subexponential_gap_floor/_index|L13580]]
  proves unconditionally that `(V2)` forces `y_0 = P_0/q >= 2` and
  `m > (1/log2 alpha) log2(N / log2(P_0/q)) - 3`, establishing `(GF+)`
  whenever `log2(P_0/q) <= N^(1 - eps)`.
- [[theory/g2_divergence/L13581_v2_cycle_full_period_gap_floor/_index|L13581]]
  proves under `L328` that every (V2) positive rational cycle satisfies
  `K < 100 m S_m`, `n < 273 m alpha^m`, and the full-period gap floor
  `rho_N > (1/log2 alpha) (log2 N - 2 log2 log2 N - 11.1)` for all
  `N >= max(n, 4)` from every starting phase.
- [[theory/g2_divergence/L13582_rational_long_gap_floors_and_rf_c0_witness/_index|L13582 (1)–(2)]]
  extends `L13557 (a)` and `L13564 (a)` to positive rationals via the
  second branch of `L13555 (a)` (`N >= 2^1000`, `N >= 5.05 (1 + log2 P_0)`,
  `log2 q <= 0.0033 N` under (V2) or for `L13557 (a)`, and `log2 q <= 0.0016 N`
  for general rationals in `L13564 (a)`).

**Instances and data, recomputed for this page.**

- **The rational of part 2.** With `Y* = 6144` and the runs 12, 18,
  28, 43, 34, each followed by one even letter: `N = 140`,
  `s = 2^146 + 1`, `P/s - 6144 = 0.0116...`, five gaps, `b = 13`,
  and the least `Y/2^(v_2(Y))` over the window is `1.0972...`
- **(V2) and a small height together.** Eleven periods of the cycle
  of 149 letters of the section before are `N = 1639` terms from a
  start with P of 150 bits, so `N >= 10 (1 + 150)`; they hold 66
  gaps and have (V2) at every point. So these two inputs together
  do not force more than `6.2 log2 N` gaps at this size. This is no
  control for (GF), which asks for `c log2 N` with some `c > 0`.
- **Integers.** Over all integers of b bits, the least number of
  gaps among the first `10 (1 + b)` terms is 26, 34 and 42 at
  `b = 10, 15, 20`, at the starts 703, 24271 and 1042431.

**Standing.** *Report.* Parts 1 and 2 are from working texts, and
part 3 is from a second reader's text. A second reader confirmed
part 2 by a proof or a program of its own; its program built two
such rationals. Part 1 was derived in two working texts by different
writers, and no further reader checked either. The arguments on
this page were checked line by line when it was written. The counts
for integers were first computed in a working text.

### The same objects against a floor with marked gaps

**(MG_r), with a size h of the start.** For an integer `r >= 1`:
there are `c > 0` and `N_0` such that, for every start, every
integer `N >= max(N_0, 10 (1 + h))` and every choice of r gaps of
its first N terms, if at most `N^(4/5)/10^7` of those terms are
even and outside the chosen gaps, then the first N terms hold more
than `c L/log2 L` gaps, with `L = log2(2N)`. For the positive
integers, with `h = b(n)`,
[[research/g2_divergence/growth_ceiling_l984/gap_counts|the page on the number of gaps reports the case of one chosen gap, with `c = 1/100` and `N_0 = 2^(2^200)`, and says that two are not treated]].
The corpus has no proof of (MG_r) for an `r >= 2`.

**Statement.**

1. **By the height, (MG_r) fails from ten gaps on.** Read (MG_r) for
   the positive rationals x with odd denominator, with
   `h = log2 P`, where P is the numerator of `x + 1` in lowest
   terms. For every `r >= 10`, every `c > 0` and every `N_0`, some x
   and some `N >= max(N_0, 10 (1 + log2 P))` have exactly r gaps
   among the first N terms, no even term outside them, and
   `r <= c L/log2 L`. The same holds with the bit length of P, or
   with `log2 H(x)`, in the place of `log2 P`.
2. **By the real size, (MG_2) fails in `Z[1/p]`.** For every prime
   `p >= 5`, every `c > 0` and every `N_0` there are `y_0` in
   `Z[1/p]` with `y_0 > 2` and an integer
   `N >= max(N_0, 10 (1 + log2 y_0))` such that the first N terms
   hold exactly five even terms, in five gaps of one term each,
   with (H1) to (H4) of the first section at every time up to N.
   With any two of the gaps chosen, three even terms are outside
   them, which is at most `N^(4/5)/10^7`, and `5 <= c L/log2 L`.
3. **And on a rational with the class of an integer.** For every
   `b >= 10` there is a rational `y_0` with odd denominator and
   `2^(b-1) <= y_0 < 2^(b-1) + 2^(-8)` whose first `N = 10 (1 + b)`
   terms hold exactly five even terms, in five gaps of one term
   each, with (V2) at each of the N points. For large b it
   contradicts (MG_2) with `h = log2 y_0` in the same way.

**Argument.** *Part 1.* The cycle of `O^d E^g` of part 3 above has
`y = 2^d (2^g - 1)/(2^(d+g) - 3^d)`. Its numerator, and the
numerator and the denominator of x, are below `2^(d+g)`. Its first
`N = r (d + g)` terms are r periods: they hold r gaps, and every
even term is in one of them. For `r >= 11`,
`N >= 10 (1 + d + g)` as soon as `d + g >= 10`. Take `g = d`, so
that `2^(2d) > 3^d`, and let d grow: N passes `N_0`, the number of
gaps stays r, and `L/log2 L` grows without bound. For `r = 10` take
`d = g = 4j`. Then 5 divides `16^j (16^j - 1)`, `81^j - 16^j` and
`256^j - 81^j`, so P and `H(x)` are below `2^(d+g)/5`, and ten
periods are more than `10 (1 + log2 P)` terms.

*Part 2.* Take `E = 5` in Lemma 2 of the first section, and for the
window the whole word `O^(r_0) E O^(r_1) E ... E O^(r_5)` of that
lemma, of N letters. The lemma gives `2^b <= y_0 < 2^b + 1`, the
properties (H1) to (H4), every `r_j >= b`, so that the five letters
E are five gaps of one term, and

    N >= 5 + (b - 4)(1 + alpha + ... + alpha^5) > 5 + 25.39 (b - 4).

For `b >= 8` this is at least `10 (b + 2)`, which is more than
`10 (1 + log2 y_0)`. Let b grow: N passes `N_0` and
`(3 * 10^7)^(5/4) < 2.3 * 10^9`, from where three even terms are at
most `N^(4/5)/10^7`, and `L/log2 L` passes `5/c`.

*Part 3.* Use part 2 of the first statement of this section, with
`Y* = 2^(b-1)`, `t = 8`, single even letters, and
`k_i = floor(log2 y_i)` for the first four runs. The recursion of
the `y_i` gives `y_(i+1) <= y_i^alpha`, so the first four runs with
their even letters have
`F <= (b - 1)(1 + alpha + alpha^2 + alpha^3) + 4 < 9.08 (b - 1) + 4`
letters. Give the fifth run `10 (1 + b) - F - 1` odd letters. That
number is at least 1, and it is at most `floor(log2 y_5)`, because
five runs of full length have at least `10 (1 + b)` letters, as the
argument before shows for `b >= 10`. So the shortened word meets
the condition `y_i >= 2^(k_i)`, and part 2 gives a rational that
follows it, with (V2) at its `10 (1 + b)` points. It is below `2^b`,
so `10 (1 + b) > 10 (1 + log2 y_0)`.

**What it says.**

- **Three kinds of argument for a floor with marked gaps prove
  something false.** One that uses of the start only what every
  positive rational of the same height has, for ten or more chosen
  gaps. One that uses only (H1) to (H4), for two. One that uses
  only the real size, the class modulo `2^N` and (V2), for two.
- **Nothing for or against (MG_r) on the integers.** The witnesses
  are not integers. And ten is what these cycles reach: it is not
  shown that nine chosen gaps are safe from a control by height.
- **Few gaps are not what the hypothesis asks.** It asks for few
  even terms outside the chosen gaps. The witnesses of parts 2 and
  3 have five even terms in all.
- **Two objects, not one.** The rational of part 3 lies in no
  `Z[1/p]`: at `b = 10` its runs are 9, 13, 19, 29, 35, and its
  denominator in lowest terms is `2^118 + 1`, which is not a power
  of a prime. The starts of part 2 have a denominator `p^k`.
- **(V2) fails on every cycle of part 1 but `{1, 2}`.** At the head
  of the cycle of `O^d E^g`, (V2) says
  `2^(d+g) - 2^g < 3^d < 2^(d+g)`. This holds at `(d, g) = (1, 1)`
  and at no other pair. Indeed it gives
  `0 < d + g - d alpha < -log2(1 - 2^(-d)) <= 2^(1-d)`, while
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|the measure of irrationality of `log2 3` of L328 (tier 1)]]
  gives `d + g - d alpha > 1/(360 d^(133/10))`. For `d >= 128` the
  two disagree, because `2^(d-1) > 360 d^14`; and for each
  `d < 128` only one g is possible, and only `(1, 1)` passes. So
  the list of the section before, of the cycles with one run and
  every quotient at least 1, holds at every length, and not only up
  to 4000 odd terms.

**Standing.** *Report.* From a working text. A second reader judged
that part 1 stands, and repaired part 2. The text cut the word of
the start in `Z[1/p]` at `10 (1 + b)` letters; when `y_0 > 2^b` that
window is too short for the size `log2 y_0`, and the repair takes
the whole word. For part 3 it added the bound for the first four
runs. The text had the statement for eleven gaps or more, and said
that ten would need the fraction to reduce; the same reader found
that it does, for `d = g = 4j`, and gave the argument that (V2)
fails for every d, with a scan of the pairs up to `d = 32768`. It
stepped eleven
periods at `d = g = 8192`, rebuilt starts in `Z[1/5]` up to 25966
letters, and rebuilt the rational of part 3 for `10 <= b <= 40`. At
the lengths where three even terms are within the budget, above
`2.2 * 10^9` letters, it checked both witnesses through identities
for powers and residues and did not step the letters. The argument
on this page was derived for it. Recomputed for this page: ten and
eleven periods of four of the cycles, starts in `Z[1/5]` and
`Z[1/7]` at `b = 8` and 9, the rationals of part 3 at
`b = 10, 11, 14`, and the pairs `(d, g)` up to `d = 3000`.

## The list

Each row is a start, or a family, with what it has and what it
lacks.

| Object | What it is | It has | It lacks, or where it tests |
|---|---|---|---|
| `x = -1` | fixed, no even step | the map, an integer | `y != 0` |
| `-5, -7, -10` | cycle, word O O E, density `1/3` | the map, integers | the sign |
| `-(3^k - 2^k)/(3^k - 2^(k+1))`, `k >= 2` | cycle of `O^k E`, density `1/(k + 1)` | the map, a fixed height | the sign |
| `23/5` | cycle of 5 terms, word O O E O E, density `2/5` | (V2) at every point | the denominator 1 |
| `283/13` | cycle of 8 terms, word O O O E O E O E, density `3/8` | (V2) at every point | the denominator 1 |
| `211/13` | cycle of `O^5 E^3`, density `3/8` | a small height | (V2), at `y = 224/13` |
| `203/13` | cycle of 24 terms through `131/13`, 9 even | a small height | (V2), at three points |
| `187/5` | cycle of 27 terms, 17 odd, density `10/27` | a small height | (V2), at `y = 192/5` |
| `3811/29` | cycle of 65 terms, 41 odd, density `24/65` | a small height | (V2), at `y = 3840/29` |
| cycles of 27, 65 and 149 letters | section on the valuation inequality | (V2) at every point, few runs | the denominator 1 |
| `(3^K - 2^K)/(2^n - 3^K)` | L13553 (b); denominator prime to a given finite set of primes | density near `c_0` | (V2); a small height on one period |
| superposition cycles | section on the height | a small height, no repeated value | the denominator 1 |
| cycles of blocks O E E and O E O | below | (V2), density near `c_0`, denominator prime to a given finite set of primes | a small height |
| the rational of five gaps | section on gaps | real size, class modulo `2^N`, (V2) | a small height |
| starts in `Z[1/p]` | first section | (H1) to (H4) | the denominator 1 at p |
| walks with a correction u | below | integers, the place of each correction | the unit coefficient |

**The cycle through `203/13`.** Its shifted value is `y = 216/13`.
With `w_i = 3^(E_i) y_i` along 24 steps from it, the sum of the
`w_i` over `i = 0, 1, 5, 6, 7, 11` is equal to the sum over
`i = 3, 8, 9, 10`; both are 2187. The cycle repeats with every
`w_i` multiplied by `3^9`, so after k periods `2^k` subsets of the
`w_i` have one sum. The source used it against a count of such
sums that is not restated here. Recomputed.

**Cycles of blocks O E E and O E O.** *Report, not derived here.*
Two working texts state: for every finite set of primes there are
cycles of positive rationals that are not cycles of integers, whose
denominator in lowest terms is prime to every prime of the set,
whose least phase tends to infinity, and for which `n - K alpha`
is positive and tends to 0. The construction takes L blocks, of
which `2L - K` are O E E and `K - L` are O E O. The block i, for
`0 <= i < L`, is O E O when `floor((i + 1)(K - L)/L)` exceeds
`floor(i (K - L)/L)`, and if needed two neighbouring blocks are
exchanged. L is a multiple of the least common multiple m of the
`p - 1` for the primes p of the set above 3, K is 1 modulo m, and
`L log_3 8 - K` is small and positive. Then `8^L - 3^K` is `-2`
modulo each of those primes. A second reader of one of those texts
judged that the construction stands, in this form: for every finite
set of primes, every H and every `eps > 0` there is such a cycle
whose common denominator in lowest terms is above 1 and prime to 6
and to the primes of the set, whose phases are all above H, and
which has `0 < n - K alpha < eps` on its least period. The same
reader says what the construction does not show: that the data of
such a cycle at the primes of the set are those of a cycle of
integers, or that no test at one fixed prime tells it from one. The
argument was not derived for this page.
Two instances were recomputed, here and by a second reader. At
`(L, K) = (46, 87)`: 138 pairwise distinct phases, a denominator of
135 bits, the least phase `x = 211.41...`, and
`Y >= 47 * 2^(v_2(Y)) 3^(v_3(Y))` at every phase. At
`(L, K) = (2004, 3793)`: 6012 phases, a denominator of 6010 bits
with the residues 1, 3, 5 modulo 3, 5, 7, the least phase
`x = 4160.42...`, even steps of density `2219/6012 = 0.36909...`,
and `Y >= 924 * 2^(v_2(Y)) 3^(v_3(Y))` at every phase. So (V2), and
(H4), hold on cycles of positive rationals whose density is as near
to `c_0` as these.

**Walks with a correction u.** *Report.* For every `g >= 2` there is
a sequence of `g^2` steps on the positive integers from `y = 2`, in
g blocks: one step `y -> (y + u)/2`, with the integer
`1 <= u <= 2^g` for which `2^g` divides `y + u`, and then `g - 1`
steps `y -> 3y/2`, which are exact because `2^(g-1)` divides
`(y + u)/2`. It has g steps with a correction among `g^2`. So a
floor with a constant `c > 0` fails for the walks whose corrections
may be any integers between 1 and `2^g`: an argument has to use that
each correction is 1. The construction is from a working text that
no second reader has read. It was checked when this page was
written, and the walks were recomputed for `g <= 64`.
[[theory/g2_divergence/L13563_power_of_three_correction_walks/_index|Clauses (b) and (c) of L13563 (tier 0)]]
and
[[theory/g2_divergence/L13566_slowly_displaced_correction_exponents/_index|L13566 (tier 0)]]
have walks of this kind with other corrections.

## What was recomputed

For this page, with exact integers and fractions: the seven starts
in `Z[1/p]`; the cycle `(K, n) = (3180, 5041)`; the four
superposition cycles and the two with short cells; the cycles
through `3811/29`, `187/5`, `283/13`, `211/13`, `203/13` and `23/5`;
the scan at `c_0`; the negative points for `d <= 40`; nine rows of
the table of least numerators; the four cycles with (V2) and eleven
periods of the last; the rational of five gaps; the cycle of
`O^41 E^24` over eleven periods; the least numbers of gaps of
integers at `b = 10, 15, 20`; the two cycles of blocks; and the
walks for `g <= 64`. Not recomputed: four rows of the table of least
numerators and the lists of cycles with every `a_i >= 1`. The
program is not in the repository, and its output is no evidence in
the corpus's sense.

## What this page does not give

- **No bound on any orbit, and nothing for or against (LF).** A
  control shows that one kind of argument cannot work. It does not
  show that the floor is false, or that it is true.
- **No control at or below `c_0` for the rational floor.** None is
  known, and none is excluded.
- **No statement that these are all the properties a proof needs.**
  The page names properties that a proof must use. It does not say
  that using them is enough.
- **No review.** The arguments were checked by the author of this
  page where a section says so, and by a second reader where a
  section says so. No record of a review is filed.
