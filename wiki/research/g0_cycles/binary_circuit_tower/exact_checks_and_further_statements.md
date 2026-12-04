---
name: research/g0_cycles/binary_circuit_tower/exact_checks_and_further_statements
title: Exact checks and further statements of the binary circuit tower
desc: |
  Computed exact checks for cycle words in the circuits 110 and 10 (no
  order closes at (K, n) = (306, 485); no single switched excursion at
  two strict records), given as reported with no rerun on file, and
  further statements that the other pages use: the unit flip, the
  divisor identity at coprime counts, masks on one flank, the grouped
  word, and the second cycle of L2926.
tags: []
sources: []
created: 2026-12-04T03:11:29Z
updated: 2026-12-04T03:11:29Z
---

# Exact checks and further statements of the binary circuit tower

[[research/g0_cycles/binary_circuit_tower/_index|..]]

***

**This page reports exact checks at fixed counts, as computed
figures, and further statements of the write-ups that the other pages
use. The checks are finite statements at the counts named and give no
threshold as the margin tends to 0.**
[[research/g0_cycles/binary_circuit_tower/_index|The index page has the alphabet, the coordinates, the notation and displays (1) to (3)]].

## Exact checks at fixed counts

These are computed figures. The programs are not in the repository,
and no rerun is on file.

**All orders at `(K, n) = (306, 485)`.** This is a strict record,
with `m = 179`, `a = 127` and `b = 52`. By `h_0 < K/(18 Lambda)` and
`Lambda > Delta/2^n`, the least phase of an integral lap is at most
`floor(K 2^n/(18 Delta))`, reported as 16638. It is `15 mod 24`, which
leaves 693 integers. Each is decoded forward and backward by the four
residue tests.

| Letters decoded in both directions | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Integers that survive | 693 | 115 | 20 | 3 | 2 | 0 |

So no order of the letters closes integrally at these counts.

**A small first block.** For a single switched excursion with first
letter A and last pair `AB`, the first climb block fixes `h` modulo
16384 and the last pair gives `h = 6 mod 27`. For the four possible
first blocks, `c` equal to 9131, 8483, 7907 and 7395, the least
solutions modulo 442368 are reported as 208743, 340287, 162303 and
397311. So by (3) no such excursion is integral when
`1 - u^s v^t >= 4/162303`, whatever the number of blocks. At
`(s, t) = (514, 555)`, where `(K, n) = (6291, 9971)`, the cap (3) is
reported as 6357; among the integers `15 mod 24` below it only 4095
passes a first block that begins with A, and `32 * 4095 = 9 mod 27`,
while a last pair `AB` needs `32 h = 3 mod 27`.

**All orientations free.** For `0 < h < 2^112`, no integer passes nine
climb blocks forward and three pairs backward from the same `h`. Eight
blocks fix `h` modulo `16384^8 = 2^112`, so the search is over the
`5^8` strings of eight orientations.

| Climb blocks forward | Pairs backward | Integers left |
| ---: | ---: | ---: |
| 8 | 0 | 390625 |
| 8 | 1 | 28974 |
| 9 | 1 | 4 |
| 9 | 2 | 1 |
| 9 | 3 | 0 |

The one integer of the fourth line is
1056160230706961655991509701882175. Its first three backward tests
meet the residues 6, 17 and 23 modulo 27, and a backward pair needs 6
or 17.

**Two strict records.** The write-up reports that the check above
excludes every single switched excursion at the two counts of the
table.

| `K` | `n` |
| ---: | ---: |
| 35270892459770675836042178475339 | 55903041915705101922536695520222 |
| 253438635377865553122983825848491 | 401690733307859070263635245069941 |

For both, `s = (5K - 3n)/3` and `t = (9n - 14K)/3` are integers above
9, `gcd(K, n) = 1`, and `5 * 2^(-112) < Lambda < (ln 2)/K`. The lower
bound puts the cap (3) below `2^112`. The upper bound makes `K` a
strict record: if some `k < K` had a positive margin `n' - k alpha`
at most `eta`, the nonzero integer `K n' - k n`, which equals
`K (n' - k alpha) - k eta`, would lie strictly between `-1` and 1.
The two bounds on `Lambda` are reported as exact rational comparisons,
with `ln 2` and `ln 3` enclosed by 128 terms of the series of the
inverse hyperbolic tangent and a geometric tail.

**Standing.** *Report, not derived here.* Computed. The second reader
of the valleys and the cut count recomputed the cap 6357 and the one
candidate 4095 at `(s, t) = (514, 555)`, and says that it did not
examine the exclusion at `(306, 485)` or at the two strict records.
No second reader has read the programs or the other reductions. The exclusions
are finite statements at the counts named and give no threshold as the
margin tends to 0.

## Further statements of the same write-ups

These are used on the other pages, or complete the picture. They are
given more briefly.

**A flip changes `S` by a unit.** Fix a cut that is not inside the
pair. Changing one pair `AB` into `BA`, where `T_i` steps and `k_i`
odd steps stand before the pair, adds `2^(T_i) 3^(K - k_i - 3)` to
`S`: the pair `AB` contributes `3 * 2^(T_i) 3^(K - k_i - 3)` and the
pair `BA` contributes `4 * 2^(T_i) 3^(K - k_i - 3)`. This number is a
unit modulo `Delta`. So if a word closes integrally and `Delta > 1`,
each word obtained from it by one flip has `q = Delta`. Pairing the
words by one free flip shows that at most half of the orientations of
a switched family are integral.

**Random orientations.** Fix a word except for the orientations of
`r_0 >= 1` disjoint pairs `AB` or `BA`, and choose these independently
and evenly. Then for every divisor `d_0` of `Delta` and every residue,
`S` falls in that residue modulo `d_0` with probability at most
`1/d_0 + C/sqrt(r_0)`, and the expected number of bits of
`gcd(Delta, S)` is at most `C (log(2m))^2 + C (log2 Delta)/sqrt(r_0)`.
The argument, compressed: `S` is a constant plus a sum of independent
terms that are units modulo `Delta`; Fourier inversion on the residues
modulo `d_0` and Hölder's inequality reduce the probability to the
mean of `|cos(pi j/d_0)|^(r_0)` over `j`, which a comparison with a
Gaussian sum bounds; and the logarithm of the common divisor is a sum
over the prime powers that divide `Delta`. This says that most
orientations have a large `q`. It allows one orientation with `q = 1`.

**Few integral words at given counts.** An integral lap is determined
by its least state, which is below `K n^(13.3)/3` by Rhin's
inequality. So at given counts at most `C m^(14.3)` primitive words,
counted up to rotation, close integrally.

**The whole divisor at coprime counts.** Suppose `gcd(a, b) = 1`,
which is `gcd(K, n) = 1`. Put `e_i = K T_i - n k_i` minus the least of
these numbers over the cuts; the `e_i` are the **levels**. A letter A
changes the level by `-b` and a letter B by `+a`, so the levels are
the `m` residues modulo `m`, once each. Let `Gamma` be the set of the
numbers `e_i + m j` with `j >= 0`, let `G` be the set of nonnegative
integers outside `Gamma`, the **missing levels**, and put

    Phi(X) = 1 + (X - 1) sum over g in G of X^g,    F(X) = sum over i of X^(e_i) = (1 + X + ... + X^(m-1)) Phi(X).

`Gamma` is closed under adding `a` and `b`, so `G` is finite and
`Phi` has degree at most `(a - 1)(b - 1)`. Modulo `Delta` put
`U = 4/3` and `V = 9/8`; then `U^b = V^a`. With `a i_0 + b j_0 = 1`
and `tau = U^(i_0) V^(j_0)`, one has `tau^a = U`, `tau^b = V`,
`tau^K = 2` and `tau^n = 3`, and the weights `2^(T_i) 3^(-k_i)` are
the powers `tau^(e_i)` up to one unit. Summing the weights around the
lap gives `3 F(tau) = 4 sum over the letters A of tau^(e_i)`, and
`(tau - 1)(1 + ... + tau^(m-1)) = 1/2` is a unit. Hence

    gcd(Delta, S) = gcd(Delta, Phi(tau)).    (14)

If `Phi` divides `X^N - 1`, then `g = gcd(Delta, S)` has
`log2 g <= 2 sqrt(alpha N/3)`. For this, the pairs `(i, j)` with
`2^i 3^j = 1` modulo `g` form a lattice of index at most `N`; it has
no nonzero point in the hexagon `|i| <= B`, `|alpha j| <= B`,
`|i + alpha j| <= B` with `B = log2 g`, since such a point would give
two distinct positive integers at most `g` in one residue; and the
hexagon has area `3 B^2/alpha`, so a quarter of it is at most `N`.
The write-up reports a check of (14) on all 4568 rooted mixed words
with coprime counts of at most 12 letters, and one guarded switched
word at `(K, n) = (576, 913)` whose `Delta/q` is the prime 56633, with
`Phi` of degree 7039 and `tau` of order 56632 modulo that prime. No
rerun is on file.

**Filters on one flank.** Write a flank of the single switched
excursion as `Q_F z_(i+1) = P_F z_i + f_i`, as on [[research/g0_cycles/binary_circuit_tower/columns_and_descent|the page of the columns, which has the table of `P_F`, `Q_F`, `f_i` and `g_F` for the two flanks]], and
let `D_0` be the largest `|f_i|`. Here a mask `xi = (xi_0, ..., xi_N)`
acts on consecutive blocks from block `J`, with
`Xi(Z) = sum over i of xi_i Z^i`.

- If `sum over i of xi_i f_(J+i+j) = 0` for `0 <= j < L`, then
  `Q_F^L` divides `q V` with `V = sum over i of xi_i z_(J+i)`. Apply
  the recurrence `L` times to the sums over `i`.
- If such a mask has `Xi(g_F) = 0` and entries below
  `Q_F^L/((N + 1) D_0)`, then `Xi = (Q_F Z - P_F) Xi_1` with integer
  coefficients no larger, and `Xi_1` annihilates the same rows. So one
  may suppose `Xi(g_F) != 0`.
- With the sums `u_j = sum over i of xi_i f_(J+j+i)` and
  `T_k = sum over j < k of P_F^(k - 1 - j) Q_F^j u_(L+j)`, the number
  `Q_F^k` fails to divide `T_k` exactly when `Q_F^(L+k)` fails to
  divide `q V`. So a nonzero residue of `T_k` shows `V != 0`, and
  then the first item gives `q >= Q_F^L/|V|`.
- A necessary rank. Put
  `J = floor(log base g_F of ((1 - lambda)(Q_F/g_F)^L))`, and suppose
  `J >= 0` and that `J + 2L` blocks lie on the flank. On an integral
  lap the square matrix `(f_(J+i+j))` with `0 <= i, j < L` has rank at
  least `L - C sqrt(L log(2L))`. For a rational lap, a rank deficit
  `c_0` above that bound gives `q >= c 2^(c_0/16)/L`.

The argument for the rank, compressed. Extend the digits by any legal
ones. Then `z_j = g_F^j x_0 + w_j`, where `x_0` is of the order of
`1/(1 - lambda)` and `w_j` is bounded and obeys the same recurrence.
For a mask that annihilates `L` rows, the recurrence gives
`sum of xi_i w_(J+i) = g_F^(-L) sum of xi_i w_(J+L+i)`, which is
exponentially small. Drop the last columns of the matrix, in number
half the deficit. A count of values gives a nonzero mask on the
remaining columns with small entries that annihilates all `L` rows;
strip its factors `Q_F Z - P_F`. By the choice of `J` its state sum is
then not zero and is smaller than `Q_F^L` by a factor exponential in
the number of dropped columns, and the first item bounds `q`.

**The grouped word.** For the word `A^a B^b`, with all the letters A
first, the phase `h` at the valley satisfies
`(1 - lambda)(h + 1) = 1 - (3/4)^b`. The climb multiplies `h + 1` by
`(9/8)^a`, so `8^a` divides `q (h + 1)`, and therefore
`q > 8^a (1 - lambda)`. By Rhin's inequality this is exponential in
`a` up to a power of `n`. One write-up uses this word as the example
of what a rational lap must pay: every part of the computation uses
the true denominator. For integer cycles the corpus has a bound of
its own:
[[theory/g0_cycles/L13562_block_power_cycle_word_length/_index|L13562 (tier 0) bounds the length of a cycle whose word is two repeated blocks]],
and for this word it gives `n <= 540`.

**A second cycle with a comparable spread.**
[[theory/g0_cycles/L2926_isolated_one_block_descent/_index|L2926 (tier 0) supplies the substitution used here]]:
it replaces each stretch of letters A with the letter B that ends it,
and carries the state `x` at a cut that follows a letter B to
`(7x + 2)/9`. The result is a different nontrivial cycle with a
smaller least element. One write-up adds a bound for that cycle. Let
`x_min` be the least and `x_max` the greatest state at a cut. The cut
of `x_min` follows a letter B. A letter B follows the cut of `x_max`
and ends at the state `(3 x_max + 1)/4`. The images of these two
states are run starts of the new cycle, in a ratio of

    ((7 (3 x_max + 1)/4 + 2)/9) / ((7 x_min + 2)/9) > (7/12) x_max/x_min >= (7/12) 2^H.

So, by L2926, a nontrivial cycle whose least element is the least
over all nontrivial cycles is not in this alphabet, and a tower in
this alphabet gives a tower outside it. The new cycle has an exponent
3, so the substitution cannot be repeated, and the existence of the
first cycle is not decided.

**Standing.** *Report, not derived here.* No second reader has read
the arguments of this section, with one exception: the second
reader of the valleys restated the bound `q > 8^a (1 - lambda)` for
the grouped word with its argument. That reader says that it did not
examine the bound for random orientations. The bounds for the integral words
at given counts and for the grouped word use Rhin's inequality. The
last two paragraphs lean on L13562 and L2926, which are claims of
tier 0; what the write-ups add to them is a report.
