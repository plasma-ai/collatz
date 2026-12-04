---
name: research/g0_cycles/binary_circuit_tower/limits_of_later_methods
title: Four limits of the later methods for the binary circuit tower
desc: |
  Four limits of the later methods for cycle words in the circuits 110
  and 10: words that are not integral pass the size test on every pair
  of cuts; signed certificates need many shifts; one integer candidate
  is bracketed by closed rational words; digit streams of full rank
  defeat the test by further digits. No second reader has read them,
  and they exclude nothing.
tags: []
sources: []
created: 2026-12-04T03:11:29Z
updated: 2026-12-04T03:11:29Z
---

# Four limits of the later methods for the binary circuit tower

[[research/g0_cycles/binary_circuit_tower/_index|..]]

***

**This page reports four limits of the later methods: each says that
a test which an integer cycle must pass is also passed by words that
are not integral, or cannot decide one integer. They are limits of
the methods and exclude nothing.**
[[research/g0_cycles/binary_circuit_tower/_index|The index page has the alphabet, the coordinates, the notation and displays (1) to (3)]].

## Four limits of the later methods

The four statements below are from the latest of the write-ups. Each
says that a test which an integer cycle must pass is also passed by
words that are not integral, or cannot decide one integer.

They use one family of words. Take strict records with
`eta <= 1/K`; there are infinitely many, since the upper convergents
of `alpha` have `0 < n - alpha K < 1/K`, and the best upper margin up
to the denominator of each is a strict record. At such a record take
the padded excursion of "At the strict records" on [[research/g0_cycles/binary_circuit_tower/columns_and_descent|the page of the columns, which builds that excursion at a strict record]], with `s` climb
blocks, `e` letters A and `t` descent pairs. Fix the orientations of
the first and last 100 blocks of each flank, and choose every other
orientation independently and evenly. Call these the **random record
words**. Each is primitive and tall. Each has `N(D) <= C (1 + D)`, with the count `N(D)` of [[research/g0_cycles/binary_circuit_tower/valleys_and_cut_count|the page of the valleys and the cut count, which defines it as the number of cuts of height at most `D`]]:
from the designated cut the phases grow at least like `u^j` along the
climb and like `2^(-eta) w^k` with `k` pairs to go on the descent, so
only the blocks within a distance of the order of `1 + D` from the two
ends of the lap can have height at most `D`. The least phase begins a
letter A, and its correction in (1) gives
`h_0 >= 1/(9 (2^eta - 1))`, which is at least `c m`. By the unit
flip of [[research/g0_cycles/binary_circuit_tower/exact_checks_and_further_statements|the page of exact checks and further statements, where a flip of one pair changes `S` by a unit]], at most half of the random record words are integral.

The second reader of the cut count rederived the bound on `N(D)` for
padded excursions at strict records, and reports one instance: at the
record `(K, n) = (47468, 75235)`, a word with `m = 27767` has a
height `H` with integer part 1026, `N(0) = 1`, `N(1) = 22` and
`N(2) = 45`. That reader says that it did not examine the argument on
pairs of cuts below. No second reader has read any of the four
limits.

### Every pair of cuts can pass the size test

For two distinct cuts `i` and `j`, let `T_+(i, j)` be the number of
steps of the longest string of letters common to their futures, let
`k_-(i, j)` be the number of odd steps of the longest string common
to their pasts, and put

    M_ij = 2^(T_+(i, j)) 3^(k_-(i, j)).

On an integral lap `M_ij` divides `h_i - h_j`, which is not zero. So
one pair with `0 < |h_i - h_j| < M_ij` excludes an integer closure.
This is part (i) of the valley statement, on the page of the valleys, for every pair of cuts, and
it rests on the same subtraction as L13519.

**Statement.** At infinitely many strict records, a proportion at
least `1/2 - o(1)` of the random record words are not integral, have
a polynomial `Phi`, defined with the levels among the further statements, that divides no `X^N - 1`, and satisfy

    |h_i - h_j| > M_ij    for every pair of distinct cuts.

So the size test on all pairs at once does not separate these words
from integer cycles.

**Argument.** *The polynomial.* The extreme levels of the word lie in
the fixed end blocks: divided by `K`, the level falls by more than
`1/5` on each climb block and rises by more than `1/5` on each descent
pair, and a part of a block changes it by less than 5. Flipping one
free pair from `AB` to `BA` raises one level by `m` and adds one
missing level, and the degree of `Phi` does not change. If `Phi`
divides some `X^N - 1`, it equals its reversal, because its roots are
roots of unity other than 1 and `Phi(0) = 1`; comparing derivatives at
1, a polynomial `Phi` equal to its reversal has a degree equal to
twice its number of missing levels. For a fixed climb only one number
of pairs `BA` among the free pairs allows that, which is a proportion
at most `C (t - 200)^(-1/2)` of the words.

*The common strings are short.* For two distinct cuts and a given
direction, the probability that they share a string of `J` letters is
at most `C 2^(-J/50)`, for `J` of the order of `log m`. If their
circular distance `r_1` is below `J/10`, the string has period `r_1`,
so there are at most `2^(r_1)` such strings, and a given string of `J`
letters fixes at least `J/5 - C` whole free blocks, each with
probability at most `1/2`. Otherwise two corresponding pieces of
`floor(J/10) - 5` letters involve disjoint blocks. Summing over the
pairs, with probability `1 - o(1)` every common string is shorter than
`200 log2 m` letters, so `M_ij <= m^(C_1)` for all pairs. In the same
way, among the cuts within `D_1 log m` of the designated cut every
common string is shorter than `200 log2 log m` letters, so
`M_ij <= (log m)^(C_2)` there.

*The differences are large.* Fix `B_1 > C_1 + 16`, and take a pair.

- If the larger phase exceeds `m^(B_1)` and the two differ by a
  factor of at least 2, the difference exceeds `m^(B_1)/2`.
- If the larger phase exceeds `m^(B_1)` and they are within a factor
  of 2, join them by the arc inside the excursion. Every phase on it
  is at least a constant times the smaller one, so the corrections on
  the arc add at most `C m^(1 - B_1)` to the logarithm of the
  multiplier. By Rhin's inequality the homogeneous part of that
  logarithm is at least `c m^(-13.3)` in absolute value. So the
  phases differ by at least `c m^(B_1 - 13.3)`, and this exceeds
  the bound `m^(C_1)` for `M_ij`.
- If both phases are at most `m^(B_1)`, both cuts are within
  `D_1 log m` of the designated cut. Join them by the short arc
  there. Rhin's inequality at heights of the order of `log m` gives a
  homogeneous logarithm of at least `c (log m)^(-13.3)`, the
  corrections add at most `C (log m)/m` because every phase is at
  least `c m`, and so the phases differ by at least
  `c m/(log m)^(13.3)`, which exceeds `(log m)^(C_2)`.

**Standing.** *Report, not derived here.* No second reader has read
this argument. It uses Rhin's inequality, with explicit exponent and
constants that are not computed. The statement is for large records
only. The write-up reports two exact runs at smaller counts where the
test does find pairs: at `K = 306`, 2342 of the 15931 pairs of one
word have `|h_i - h_j| < M_ij`, and at `K = 15601`, 8411 of the
41637375 pairs of another; no rerun is on file.
[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 (tier 0) makes the same kind of point for the repeat bound of L13519, with rational cycles of small denominator]].

### Signed certificates need many shifts

At coprime counts, a **certificate** is a polynomial
`W(U, V) = sum of w_ij U^i V^j` with integer coefficients, signs
allowed, such that `Phi(X)` divides `W(X^K, X^n)` and

    0 < |W(2, 3)| <= sum of |w_ij| 2^i 3^j < Delta.    (17)

The middle sum is the **cost** of `W`. By (14) of the further statements, where `Phi`, `F` and `tau` are defined, with `tau^K = 2` and
`tau^n = 3`, the number `Delta/q` divides `W(2, 3)`, so a certificate
shows `q > 1`. A **lift** of a Laurent polynomial `Theta_0(X)` is a
`W` with nonnegative exponents and `W(X^K, X^n) = Theta_0(X)`. Every
certificate is a lift of a product `Theta Phi`.

**Statement.** Fix `C_0 > 0`. Along the strict records with
`eta <= 1/K`, a proportion `1 - o(1)` of the random record words have
this property: for no nonzero integer Laurent polynomial `Theta` with
at most `log2 m/(1000 log2 log2 m)` terms does `Theta F` have a lift
of cost at most `C_0 Delta`. The coefficients of `Theta` are
arbitrary. The same holds for `Theta Phi` with half as many terms. So
a certificate (17) for these words needs a multiplier with more than
`c log m/log log m` terms. The words can also be taken not integral,
with `Phi` dividing no `X^N - 1`, and passing the size test on every
pair, in a proportion at least `1/2 - o(1)`.

**Argument.** Here `Delta <= 2^n/K`. Mark the `n` step positions of
the circular word: `b(x) = 1` when a cut stands at position `x`, and
0 otherwise. A block has at most 14 steps, and its marks determine its
orientation.

*Shifted strings of marks are independent.* Take distinct starts
`x_1, ..., x_r` and a length `D_1` with `r D_1 < n`. The probability
that the columns `(b(x_i + y))` over `0 <= y < D_1` satisfy a
rational linear relation with all coefficients nonzero is at most
`2^(r - D_1/14 + C)`. To see it, cut the circle in a gap of at least
`D_1` between two starts, and fix the marks outside the interval of
the last start. In a relation, each mark of the last column is a fixed
linear function of the `r - 1` marks of the other columns at the same
`y`, which are known from what is fixed and what has been read. Once a
row of `r - 1` marks lies in the span of the earlier rows, the new
mark is forced; the rank can rise only `r - 1` times; so at most
`2^(r - 1)` strings are possible for the last column, and each has
probability at most `2^(-D_1/14 + C)`, since it fixes that many whole
free blocks.

Put `b_m = log2 m`, `J = floor(b_m/(1000 log2 b_m))`,
`D_g = ceil(40 (J + 1) log2 n)` and `D_v = floor(b_m/2)`. Summing over
the choices of starts, with probability `1 - o(1)`: every set of at
most `J` shifted columns is independent on every interval of `D_g`
positions; and every such set whose starts lie within `C b_m^3`
positions of the designated cut is independent on every interval of
`D_v` positions.

*A cheap lift is forced.* Let `Theta` have at most `J` terms. Write
each of its exponents, with the normalisation of the levels taken in,
as `K d + n j` with `0 <= d < n`. Let `k(x)` be the number of odd
steps before position `x`, continued by `k(x + n) = k(x) + K`. The
copy of `F` shifted by `K d + n j` has, for the cut at position `x`,
the exponent `K (d + x) + n (j - k(x))`. In a lift of cost at most
`C_0 Delta`, a term `U^I V^(J')` has `2^I < 2^n`, so `0 <= I < n`, and
then the exponent determines `(I, J')`, because `gcd(K, n) = 1`. So
the copy `(d, j)` puts its coefficient in column `I` at the height
`J' = j - k(I - d)` when `b(I - d) = 1`, and a term that is not
cancelled needs `J' >= 0` and `I + alpha J' <= log2(C_0 Delta)`.

*Every group of copies leaves a term on every interval.* On an
interval of `D_g` columns, group the copies whose ranges of heights
meet. A range has diameter at most `D_g + 2`, so a group has diameter
at most `C J D_g`. If every coefficient of a group were cancelled on
the interval, the columns `(b(I - d) Y^(-k(I - d)))`, one for each `d`
of the group, would satisfy a linear relation over the rational
functions of `Y`, with the coefficients `sum of theta_l Y^(j_l)` over
the copies with that `d`. These are not zero, since copies with one
`d` have different `j`. But a minor of these columns is not zero at
`Y = 1`, by the independence above, so it is not zero as a function
of `Y`.

*Every copy begins near the designated cut.* For one copy let
`(I_0, J_0)` be its first cut in the window, with `0 <= I_0 <= 2`,
and let `h'` be the phase there. In the last `D_g` columns its
heights are `J_0 - K + O(D_g)`, and its group leaves a term there, at
a nonnegative height, so `J_0 >= K - C J D_g`. On an interval around
the least phase of the copy, at `(I_1, J_1)`, its group leaves a term,
so `I_1 + alpha J_1 <= log2(C_0 Delta) + C J D_g`. By (1),
`I_1 + alpha J_1 >= I_0 + alpha J_0 + log2(h'/h_0)`. So
`h'/h_0 <= 2^(C J D_g)`, and by the growth of the phases on the two
flanks the first cut of every copy is within `C J D_g`, which is at
most `C b_m^3`, positions of the designated cut.

*The last columns.* In the last `D_v` columns every coefficient must
be cancelled, since `2^I >= 2^(n - b_m/2)` exceeds `C_0 Delta` there.
The copies that reach these columns begin near the designated cut, so
the second independence statement and the argument with `Y` give a
contradiction. This is the statement for `F`.

*From `F` to `Phi`.* Multiplying a lift by `U - V` multiplies its
cost by at most 5, and
`(X^K - X^n) Theta Phi = X^K (1 - X) Theta F`, because `n = K + m`.
So a cheap lift of `Theta Phi` gives one of a multiple of `F` with
twice as many terms.

**Reported computations.** At `(K, n) = (576, 913)`, which is
`(s, t) = (47, 51)`, the write-up reports certificates (17) for two
words, each of the form `X^y (1 - X^x) F(X)`. Both words have
`Delta/q = 56633`, and `Delta` has 909 binary digits. Both values
`W(2, 3)` are reported odd and divisible by 56633. No rerun is on
file.

| Climb orientations, block `i` from 0 | Degree of `Phi` | Lag `x` | Shift `y` | Terms | Binary digits of the cost |
| --- | ---: | ---: | ---: | ---: | ---: |
| `(i + 1)^2 mod 5` | 7039 | 765 | 173281 | 244 | 320 |
| `((i + 1)^13 mod 97) mod 5` | 7180 | 1128 | 486828 | 528 | 866 |

**Standing.** *Report, not derived here.* No second reader has read
this argument. It uses no outside statement. It is a statement about
a proportion of the random record words at large records. It bounds
the number of terms of the multiplier; it does not show that no
certificate exists.

### One candidate bracketed by closed rational words

For a single switched excursion padded by `e` letters A, put

    a_s = sum over i < s of c_i/(19683 u^i),    d_t = sum over j < t of d_j v^j/32,

with the climb digits `c_i` in time order from the designated cut and
the descent digits `d_j` in backward order from it. Climbing, padding
and equating with the backward end gives the exact formula

    (1 - lambda) h_* = lambda a_s + d_t + v^t ((9/8)^e - 1).    (18)

The infinite sums of this kind fill the intervals from `7395/3299` to
`9860/3299` and from `3/5` to `4/5`. A **head** of length `L` is a
choice of the first `L` climb orientations and of the first `L`
backward descent orientations. Put `M_L = (16384 * 27)^L`.

**Statement.**

- **(i)** Take any heads of length `L`, and count pairs with
  `1 - lambda` tending to 0, `L` tending to infinity, `s` and `t`
  large against `L`, and `(1 - lambda) 2^(19 L)` below a small
  absolute constant. There is a positive integer `h_c` from which
  both heads decode. For every continuation of the climb and every
  choice of every second remaining descent digit, the other descent
  digits can be completed in two ways, giving primitive words whose
  roots at the designated cut satisfy `h_- < h_c < h_+` and
  inequality (19) below.
- **(ii)** These roots are not integers for large counts, and their
  denominators are at least
  `c M_L (1 - lambda) v^(-t) (t - L)^(1/40)`. Every late strict
  record admits the construction, with the padded counts.
- **(iii)** Without padding: for any heads of large length `L`, let
  `h_c` be the integer of their class with `M_L <= h_c < 2 M_L`.
  There are guarded count pairs, with `s + t` between `c 2^(19 L)`
  and `C 2^(19 kappa' L)` for each `kappa' > kappa`, at which (19)
  holds with this `h_c`, and at which `h_c` is the only integer with
  those heads in the whole interval of roots that the heads allow.
- **(iv)** If the two formal paths are started at `h_c` along a
  completed word, their difference at the crest is
  `-(1/v)^t (1 - lambda)(h_c - h_±)`. The two completions give
  opposite signs, and both differences are at most the number
  `C (t - L)^(-1/40)` in absolute value.

The inequality is

    0 < h_c - h_-,    0 < h_+ - h_c,    both at most C (v^t/(1 - lambda)) (t - L)^(-1/40).    (19)

So an inequality that gave a uniform positive gap at the crest for
such formal paths would be false. Only the heads are required to be
integral here.

**Argument.** *The candidate.* Each head fixes one residue of the
start, the climb head modulo `16384^L` and the descent head modulo
`27^L`, so the heads fix `h_c` modulo `M_L`. Fix every climb digit
after the head and the descent digits at the positions `L + 1`,
`L + 3` and so on. Write the free digits, at the positions `L`,
`L + 2` and so on, as `3 + eps_i` with `eps_i` equal to 0 or 1. With
`N` the number of free digits, the part of (18) that varies is

    (v^L/32) sum over i < N of eps_i v^(2i).

In the unit `v^L/32` its range has length close to `1/(1 - v^2)`. The
fixed descent digits move the base through a range of length close to
`v/(1 - v^2)`, and the climb after its head moves the right side of
(18) by at most `lambda u^(-L) (9860 - 7395)/3299`, which is of
smaller order because `1/u < v`. As `v < 7/8`, the ranges for all the
fixed choices, each trimmed by a sixteenth at both ends, still have a
common interval of length `c_0 v^L`. As `M_L v^(-L) = 2^(19 L)`, the
condition on `(1 - lambda) 2^(19 L)` puts a member of the class of
`h_c`, times `1 - lambda`, in that interval. Choose it once. Then
`h_c` is of the order of `1/(1 - lambda)`, and for every fixed choice
the target for the free sum is at a fixed distance from both ends of
its range.

*A gap estimate.* Put `beta_1 = v^(-2) = 1024/729` and
`beta_2 = beta_1^2`, which is below 2. The claim is: the sums of
distinct powers `beta_1^j` with `0 <= j < N` come strictly below and
strictly above every target in a fixed inner part of their range,
within `C N^(-1/40)`. The steps, with `eps_0 = N^(-1/40)`:

- The `2^k` sums of distinct powers `beta_2^j` with `j < k` are
  distinct, since `beta_2` is a rational number that is not an
  integer. Two of them differ by a positive `D_2`, and it has
  `531441^(-(k - 1)) <= D_2 <= 4 (beta_2/2)^k`, by the common
  denominator and by sorting the sums.
- Suppose the exponents below `b_0` are used. For a wanted step `x`
  between `eps_0/beta_2` and 8, take `k` a large multiple of
  `b_0 + log(1/eps_0)`, so that `beta_2^(b_0) D_2 <= x/beta_2`. Then
  multiply the two sums by the first power `beta_2^y` with `y >= b_0`
  for which their difference is at least `x/beta_2`. The difference
  is then between `x/beta_2` and `x`, the exponents used are new, and
  the largest is at most `3000 (b_0 + log(1/eps_0) + 10)`.
- Take a first pair with step `eps_0`. Choosing the lower or upper
  member of each pair, and taking each new step equal to the span so
  far, gives a set of sums of even powers of `beta_1` with gaps at
  most `eps_0` and a span between 4 and 8, after at most
  `3 log(1/eps_0) + C` pairs. The largest exponent used is at most
  `C eps_0^(-27)`, which is of smaller order than `N`.
- The sums of odd powers of `beta_1` come within `beta_1` below any
  positive target, by subtracting powers of `beta_2` greedily. So an
  odd sum plus a point of the set comes strictly on either side of a
  target within `2 eps_0`.
- To use only the exponents below `N`, first subtract the highest
  powers from the target while its ratio to the next power is above
  `(1 + 1/beta_1)/2`; for a target in the inner part this takes a
  bounded number of steps.

Reversing the order of the free digits turns the sum of the
`eps_i v^(2i)` into `v^(2(N - 1))` times a sum of distinct powers of
`beta_1`. The factor in front is then of the order of `v^t`, and the
gap estimate gives (19).

*The denominators.* A completed word and the integer `h_c` share
both heads. So `q (h_c - h_±)` is a nonzero integer divisible by
`M_L`.

*The words.* The lap has height at least `s log2 u - eta` and
`N(D) <= C (1 + D)`. It is primitive without coprime counts: a period
would bring the phase of the designated cut back at a cut between
`m/3` and `2m/3`, where every phase is exponentially larger. The
heads can be chosen so that the designated cut is the least phase.

*Part (iii).* Centre the two infinite tails at the middles of their
intervals and solve (18) for a value `lambda_0`. For
`|lambda - lambda_0| < c_1 v^L/h_c` the target stays in the common
trimmed interval. The whole interval of roots that the heads allow has
length at most `C h_c v^L`, which is below `M_L`, so it holds one
member of the class. Count pairs with `lambda` that close to
`lambda_0` exist: with `rho = ln u/ln w` and `t = ceil(s rho)`, the fractional part of
`s rho` runs `lambda` over an interval, the wanted set has length of
the order of `2^(-19 L)` in that parameter, and the theorem of Wu and
Wang bounds the continued fraction denominators of `rho` so that some
`s` below `C 2^(19 kappa' L)` falls in it. The page compresses this
last step.

**Reported example.** At `(s, t) = (514, 555)`, with a first climb
digit 9860 and a first backward digit 3, the candidate is reported as
`h_c = 5460`, the only one in its interval. With the whole climb and
every second descent digit fixed, changing 28 other digits gave roots
on both sides. The binary logarithms of their distances from `h_c`
have the floors `-142` and `-143`, those of the crest differences
have the floors `-16` and `-18`, and the denominators have 9955 and
9961 binary digits. No rerun is on file.

**Standing.** *Report, not derived here.* No second reader has read
this argument. Parts (i), (ii) and (iv) use Rhin's inequality only to
say that the errors tend to 0; part (iii) uses the theorem of Wu and
Wang, so its constants are not explicit. The gap estimate is argued
directly for this base. The write-up cites two published results on
such sums for the fact that the gaps tend to 0, a
[[../library/feng_2016_topology_polynomials_bounded_integer_coefficients/theorem_1_4|theorem of Feng]]
and a
[[../library/erdos_1998_sequence_numbers_form_sums_powers_q/theorem_5|theorem of Erdős, Joó and Komornik]],
and does not rest on them.

### Full rank with a predictable modular future

This limit concerns the masks on one flank, in the notation of
"Filters on one flank" among the further statements.

**Statement.** Fix large guarded counts `(s, t)` without padding, and
put `L = floor(min(s, t)/4)`. There are tall primitive single switched
excursions at these counts that are not integral and have the
following three properties.

- **(i)** At the start of either flank, the first `L` digit rows of
  width `2L + 1` have rank `L`, and with the next row the rank
  is `L + 1`.
- **(ii)** There is an integer `l_0` of the order of `log n` such
  that, on every window of either flank with at least `sqrt(n)` rows,
  every integer mask that annihilates those rows annihilates every
  later row of the flank modulo `Q_F^(l_0)`. The width of the window
  is arbitrary. So the test by further digits fails for every
  `k <= l_0`, whatever the size of the entries of the mask.
- **(iii)** Within a flank, no two different starts agree on
  `C (log n)^2` consecutive digits.

So neither a full rational rank nor the absence of repeats makes a
mask whose state sum can be shown nonzero by the next digits.

**Argument.** *The digits.* Put
`deg = ceil(log2(2 max(s, t) + 2))`. For `p` equal to 2 and to 3, take
a generator `x` of the multiplicative group of the field with
`p^deg` elements, and the trace `Tr` from that field to the field
with `p` elements. On the climb use the digits
`7395 + 512 Tr(x^j)`, which are 7395 and 7907; their period is
`2^deg - 1`. On the descent, read backward, use the digit 3 when
`Tr(x^j) = 0` and 4 otherwise; their period is `(3^deg - 1)/2`.
Both periods exceed the lengths of the flanks.

*Part (ii).* Put `l_0 = floor(deg/200)`. Describe the state `x^j` by
its `deg` coordinates. In characteristic 2 a shifted trace is a sum
modulo 2 of a set of coordinates `y_i`, which as an integer is
`(1 - product of (1 - 2 y_i))/2`. After multiplication by 512, only
the monomials of degree at most `14 l_0` remain modulo
`2^(14 l_0)`. So every row, as a function of the state, lies in the
span of at most `1 + sum over i <= 14 l_0 of binomial(deg, i)` fixed
functions, modulo `2^(14 l_0)`. In characteristic 3 the write-up
reaches the same kind of bound modulo `3^(3 l_0)`, with at most
`1 + sum over i <= 6 l_0 of binomial(deg, i) 2^i` functions, from the
Newton series of the indicator of the integers not divisible by 3,
whose differences of order `2j + 1` are divisible by `3^j`; the page
does not restate that computation. A module over the integers modulo
`p^e` with `A` generators has at most `p^(e A)` elements. So the
successive rows enlarge their span at most `e A` times, and once a
row lies in the span of the rows before it, so does every later row,
by shifting the relation. Here `e A` is of smaller order than
`sqrt(n)`. Cutting the rows down to any set of columns keeps the
relations. So a mask that annihilates `sqrt(n)` consecutive rows
annihilates the later rows modulo `p^e`, which is `Q_F^(l_0)`.

*Part (i).* The square matrix of the shifts of either digit sequence
over a full period is nonsingular; the write-up shows this by the
Gram matrix of the signs or indicators, and the page does not restate
it. For a periodic rational sequence with a nonsingular matrix of
shifts of size `D_3`, some contiguous Hankel determinant of each size
up to `D_3` is not zero. If all those of size `k` vanished, take the
largest `k' < k` with a nonzero one, and write `H_k(j)` for the
determinant of size `k` that starts at `j`. The identity

    H_(k'+1)(j) H_(k'-1)(j+2) = H_(k')(j) H_(k')(j+2) - H_(k')(j+1)^2

then makes every determinant of size `k'` nonzero, and the sequence
obeys one linear recurrence of order `k'`, against nonsingularity.
Take the size `L + 1`, and start the flank at a phase that puts the
nonzero square inside the first `L + 1` rows and `2L + 1` columns;
there are at least `L + 1` such phases.

*Part (iii) and the choice of a word that is not integral.* The
write-up shows (iii) from the trace forms, with a repeat of length
`deg (deg + 1)/2` forcing equal states; the page does not restate it.
An integral root is below `4/(1 - lambda)` by (3). The first
`ceil(log_16384(4/(1 - lambda)))` climb digits leave at most 2 to that
power such integers, since only two digits are used, and by Rhin's
inequality this number is of smaller order than `L`. Each integer
follows one digit stream, which fixes at most one phase of the climb
sequence. So all but that many of the `L + 1` phases give a word that
is not integral, whatever the descent.

**Stated with it.** With longer look-ahead the obstruction goes away:
if the columns cover a full period, an explicit mask with entries 0,
1 and `-1` passes the test by further digits at the depth
`floor((deg + 7)/14) + 1` on the climb and `floor((deg - 2)/3) + 1` on
the descent. And the two last limits can hold together: there are
count pairs with one candidate `h_c`, two closed completions on both
sides of it as in (19), and trace digits on both flanks that have the
ranks of (i) and defeat the test of (ii), on a window that is long
against `log h_c`. The page does not restate these two arguments.

**Standing.** *Report, not derived here.* No second reader has read
this argument, and three of its steps are stated here without their
computations, as marked. It uses Rhin's inequality for the choice of
a word that is not integral. The write-up reports exact checks of the
construction on a sequence of period 127 and one of period 80, and a
run at `(s, t) = (94, 102)`; no rerun is on file.
