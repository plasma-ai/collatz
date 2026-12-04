---
name: research/g2_divergence/growth_ceiling_l984/one_ratio_numerals
title: Numerals in base -3/2 for the one ratio, with a cut, a lift and two scales
desc: |
  Three reports on the numerals of L13545. The least multiple of 6^R
  whose numeral cuts into two nonzero integers has a cofactor of
  about 2^(A R), A = log 3/log(3/2); the lower bound rests on the
  Subspace Theorem. A residue of a root modulo 3^j has at most one
  lift whose consecutive squares share an empty interval, for two
  or more squares and not for one. Two joint empty intervals can lie
  O(log b) occupied columns apart. A second reader judged each.
  None gives (T).
tags: []
sources: []
created: 2026-12-04T06:14:55Z
updated: 2026-12-04T06:14:55Z
---

# Numerals in base -3/2 for the one ratio, with a cut, a lift and two scales

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page has three reports on the numerals in base `-3/2` that
L13545 attaches to the one-ratio hypothesis (T): where a numeral can
be cut into two integers, how many roots have squares with a common
empty interval, and how little two such intervals cost each other.
None proves (T) or any floor.**

[[theory/g2_divergence/L13545_path_cost_negative_base_weight/_index|L13545 (tier 0) turns (T) into a statement on the digits of an integer in base `-3/2`, and reduces a polynomial floor for the cost of a path to a count of the columns that the squares of consecutive integers occupy]].
[[research/g2_divergence/growth_ceiling_l984/finite_game_and_transform|The page on the finite game has (T) and data on its paths]],
and
[[research/g2_divergence/growth_ceiling_l984/orbit_rank_readers_and_path_costs|another page reports that the least cost of a path to a multiple of `6^r` is not superadditive]].

**Standing of what is here.** Each section is a report: a statement
and its argument, taken from working notes and restated here. A
second reader, who did not write the notes, judged each statement,
and each section says what that reader found and repaired. The
arguments of the first two sections, and the identity of the third,
were derived again for this page; the construction of the third was
followed in outline and rebuilt at one size. That is one reading and
not a review. Nothing here has a tier, and no record is filed. The
programs named are not in the repository.

## Notation

As on the card of L13545, `G(n) = -floor(2n/3)` on the integers, and
the digit of n is `e(n) = 2n - 3 floor(2n/3)`, in `{0, 1, 2}`. So
`n = e(n)/2 - (3/2) G(n)`, and with `l(n)` the first i at which
`G^i(n) = 0`,

    n = (1/2) sum over i < l(n) of e(G^i(n)) (-3/2)^i.

The digits `e(G^i(n))`, `i < l(n)`, are the **numeral** of n, the
index i is a **column**, and a column is **empty** for n when its
digit is 0. Two rules are used throughout. For integers x and z and
`i >= 0`,

    G^i(x + 3^i z) = G^i(x) + (-2)^i z,

so the first i digits of x depend on x modulo `3^i`. And the columns
`i, ..., i + L - 1` of n are empty exactly when `3^L` divides
`G^i(n)`, and then `G^(i+L)(n) = (-2/3)^L G^i(n)`. Put
`A = log 3/log(3/2) = 2.7095...`

## The least multiple of 6^R whose numeral can be cut

For `m >= 1` and `1 <= j < l(m)`, the **cut** of m at j has the upper
part `H = G^j(m)`, the integer whose numeral is the digits of m from
the column j on, and the lower part `m - (-3/2)^j H`, the value of
the digits below j. The lower part is an integer exactly when `2^j`
divides H.

**Statement.** For every integer `R >= 1` let `U_R` be the least
integer `u >= 1` such that `6^R u` has a cut with both parts nonzero
integers. Then `U_R` exists, and `(log2 U_R)/R` tends to A. More
precisely `U_R <= 244 * 2^(A R)`, and for every `eps > 0` there is C
with `log2 u >= ((A - eps) R - C)/(1 + eps)` for every `u >= 1` such
that `6^R u` has such a cut. The lower bound assumes the classical
Subspace Theorem over the rationals.

**Argument.** *A cut.* The first R digits of `m = 6^R u` are 0, so a
cut with a nonzero lower part has `j > R`. Write `H = (-2)^j t`. The
lower part is `m - 3^j t = 3^R c` with an integer c that is not 0,
so

    2^R u = c + 3^(j-R) t.

A value with j digits is at most `2 ((3/2)^j - 1)` in absolute
value. So `3^R <= 3^R |c| < 2 (3/2)^j`, which gives
`j > A R - log 2/log(3/2)` and `|c| < 3^(j-R) 2^(1-j)`. Hence
`t >= 1`, and `Y = 3^(j-R) t` has `Y/2 <= 2^R u <= 3Y/2`.

*From above.* Take `j = l(3^R)`. Since
`G(n) = -(2/3) n + e(n)/3`, the state after s steps differs from
`(-2/3)^s n` by less than 2; after `ceil(A R)` steps from `3^R` it is
at most 2 in absolute value, and from there the numeral ends within
four steps, as on `-2, 2, -1, 1, 0`. So `j <= ceil(A R) + 4`. Take
`1 <= t <= 2^R` with `3^(j-R) t = -1` modulo `2^R`, and
`m = 3^R + 3^j t`. It is a positive multiple of `6^R`. By the first
rule its first j digits are those of `3^R` and
`G^j(m) = (-2)^j t`. So the cut at j has the parts `3^R` and
`(-2)^j t`, and `u = m/6^R <= 3^(j-R) + 2^(-R) <= 244 * 2^(A R)`,
because `3^((A-1) R) = 2^(A R)`.

*From below.*
[[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770 (tier 0) derives from the classical Subspace Theorem, for the places infinity, 2 and 3, a bound for `v_2(X + Y) - v_2(X)` by the parts of X and Y prime to 6 and a small power of their size]]:
for nonzero integers X, Y with `X + Y` not 0,
`v_2(X + Y) - v_2(X) <= log2 k(X) + log2 k(Y) + eps log2 max(|X|, |Y|) + C_eps`,
where `k(h)` is `|h|` without its powers of 2 and 3.
Take `X = c` and `Y = 3^(j-R) t`. Then `v_2(X + Y) >= R`,
`v_2(c) + log2 k(c) <= log2 |c|`, `k(Y) <= t` and
`Y <= 2^(R+1) u`. So
`R <= log2(|c| t) + eps (R + 1 + log2 u) + C_eps`. The bounds of the
first step give `|c| t <= 4 * 2^(R-j) u`. So
`j <= (1 + eps) log2 u + eps R + C_eps + 3`, and
`j > A R - 2`.
[[../library/corvaja_zannier_2005_height_sunit_points/subspace_theorem|The library has the statement of the Subspace Theorem as a paper quotes it, checked against that paper, and not its proof]].

**What it says.** A multiple `6^R u` with a cofactor below about
`2^(A R)` has no cut into two integer numerals, at any column. So a
splitting of the cost or of the weight of a multiple of `6^R` along
a cut of its numeral is not available for the multiples of least
weight, whose cofactors are small: at `R = 12` the least weight of a
multiple of `6^12` is 27, at the cofactor 239 only, and
`U_12 = 8159381954`, with the weight 74. The bound charges sizes. It
says nothing of the cost of a path to such an integer.

**Values.** `U_1, ..., U_7 = 13, 61, 820, 410, 12917, 141164,
672605`. The first is `78 = 6 * 13`, cut at `j = 4` into `-3` and
16. The first five were computed again for this page by trying
every cofactor and every column.

**Standing.** *Report.* From working notes. A second reader judged
that the statement stands, with the Subspace Theorem as its one
outside premise. It made the definition exact: u is a positive
integer, the upper part is read from its own units column, and both
parts must be nonzero. It computed the seven values in two ways,
and the least cofactors up to `R = 2049`, where `U_R` has 5552 bits;
and it listed every numeral of weight at most 27 for the weights at
`R = 12`. It judged that the same limit holds for the base `3/2`
with both parts positive, and with `(log a)(log d)/log(a/d)` for a
base `a/d` or `-a/d` and the targets `(a d)^R`; those are not
derived here. The argument above was derived for this page; its
lower bound goes through L4770, where the notes apply the theorem
directly.

## One lift through an empty interval of consecutive squares

For integers `m, H >= 1`, `j >= 0` and `L >= 1`, say that the
squares of `m, ..., m + H - 1` have the **gap** `[j, j + L)` when the
columns `j, ..., j + L - 1` are empty for each of them. Put
`P = 3^j` and `Q = (-2)^j`, and write `m = u + P t` with
`0 <= u < P`. For the residue u put `B_h = G^j((u + h)^2)`,
`A = B_0` and `V = B_1 - B_0`.

**Statement.** Let `H >= 2`. The roots m of the class of u modulo
`3^j` whose H squares have the gap `[j, j + L)` are one class modulo
`3^(j+L)`, that of `u + P t` with `2 Q t = -V` modulo `3^L`, if

    B_h = A + V h for 0 <= h < H        and        P V^2 + 4 Q (A - u V) = 0 modulo 3^L,

and there is none otherwise. For `H = 2` the first condition always
holds. For `H = 1` the roots are those with
`A + Q t (2u + P t) = 0` modulo `3^L`, and a residue u can have
several lifts.

**Argument.** By the first rule
`G^j((m + h)^2) = B_h + Q t (2u + 2h + P t)`, and by the second the
gap says that `3^L` divides this for every h. *The row is affine.*
Let `E_i(h)` be the second difference in h of `G^i((m + h)^2)`.
Then `E_0 = 2` and `3 E_(i+1) = -2 E_i + D`, with D the second
difference of the digits, at most 4 in absolute value. So
`|E_i| <= 2` for every i. At an empty column `3` divides `E_i`, so
`E_i = 0`. So on a gap the row `G^j((m + h)^2)` is `a + b h`
exactly, and so is `B_h`. *The lift.* The row is then
`A + Q t (2u + P t) + (V + 2 Q t) h`. It is divisible by `3^L` for
`h = 0` and `h = 1` exactly when `3^L` divides `V + 2 Q t` and
`A + Q t (2u + P t)`. The first fixes t modulo `3^L`, since `2 Q` is
prime to 3. Multiplying the second by `4 Q` and putting
`2 Q t = -V` gives the second condition of the statement.

**The case of one square.** For `H = j = L = 1` and `u = 0` the
condition is `3 | -6 t^2`, which always holds: the roots 3, 6 and 9
are three lifts modulo 9, and each square has an empty column 1.

**What it says.** For two or more consecutive squares, a common
empty interval of L columns from j on fixes the next L ternary
digits of the root. It does not force them to be other than 0: a
root `m < 3^j` has the lift `t = 0`. So a count of the free columns
by new ternary digits of the root, one for each gap, is not
available.

**Standing.** *Report.* From working notes, which stated that every
residue has at most one lift, without a condition on H. A second
reader judged the statement and repaired it: it holds for
`H >= 2`, and for `H = 1` it is false, by the example above. It
compared the conditions with the digits on 655,800 cases and on
every root modulo `3^14` at `j = 8`, `L = 6`. The argument was
derived for this page, and the conditions were compared with the
digits again for `H = 1, 2, 3, 5` at four small pairs `(j, L)`.

## Two joint empty intervals across a short bridge

For `H >= 3` write `Y_i(h) = G^i((m + h)^2)` and

    Z_i = -3 Y_i(0) + 4 Y_i(1) - Y_i(2),        D_i = 16 Y_(2i)(0) - Z_i^2.

`Z_0 = 4m` and `D_0 = 0`, and on an affine row `Z_i` is twice the
slope. So `D_i` compares the square `m^2` at the column `2i` with
the square of the slope of the rows at the column i. With
`g = 3 Z_(i+1) + 2 Z_i` and `r = 9 Y_(2i+2)(0) - 4 Y_(2i)(0)`,

    9 D_(i+1) = 4 D_i + 16 r + 4 Z_i g - g^2,

by expanding. If the column i is empty for the three squares and
the columns `2i` and `2i + 1` are empty for `m^2`, then `g = r = 0`.
So on a **joint gap**, where `[i, i + L)` is a gap of the squares
and `[2i, 2i + 2L)` is empty for `m^2`,

    9^L D_(i+L) = 4^L D_i,        and 9^L divides D_i.

A proposed way to (T) charged this divisor `9^L` to the occupied
columns between one joint gap and the next.

**Statement.** For every even j that is large enough put
`L = floor(j/80)`, `d = ceil(log(2j + 1)/log(3/2)) + 6`,
`K = 2 (d + L)`, `s = max(K, ceil(sqrt(j)))` and `j' = j + L + d`.
There is an integer `m >= 1`, of b bits, with these properties.

1. `v_2(m) = v_3(m) = s`, so `6^(ceil(sqrt(b)))` divides m, which
   is the condition on the roots in the statement S of L13545.
2. For `i = j` and for `i = j'`, the squares of
   `m, ..., m + b - 1` have the gap `[i, i + L)` and the gap
   `[2i, 2i + 2L)`. Both intervals `[i, i + L)` lie in
   `[b, 3b/2]`.
3. `D_(j+r) = 0` for `0 <= r <= L`. And `D_(j')` is not 0, `9^L`
   divides it, and `9^r D_(j'+r) = 4^r D_(j')` for `0 <= r <= L`.
4. Between the two joint gaps, the columns `[j + L, j')` hold at
   most d columns that are occupied by some square, and the
   columns `[2j + 2L, 2j')` hold two.

Along this family `b/j` tends to `log2(3/2) + 1/5`. So L is of the
order of b, and the two bridges have `O(log b)` occupied columns.

**What it says.** The divisor `9^L` of the second joint gap is not
paid by the occupied columns that separate it from the first: L
exceeds every power of their number. So a charge of that kind
fails, on a positive root with the divisibility by a power of 6
that the statement S asks. A charge that also uses columns outside
the two bridges is not excluded. In the three sizes that were
counted in full the squares occupy more than `2.6 b` columns in
all.

**The construction, as reported.** Choose an integer V near
`2^(j/5)`, divisible by `64 * 3^L`, with
`v = (-2)^L V/3^L` equal to 1 modulo `3^K`. Choose m, with
`v_2(m) = v_3(m) = s`, just above `(3/2)^j V/2 + sqrt(C (3/2)^j)`
for a suitable C of the size of `64 * 3^(L+K)`. Then the real
numbers `(2/3)^j (m + h)^2` are within `2/15` of the integers
`a + V h`, with a a multiple of `64 * 3^(L+K)`, and
`(2/3)^(2j) (m + h)^2` is within `2/15` of `V^2/4`. A real phase
that is this near an even integer is the true state. So the rows at
j are `a + V h` and the rows at `2j` are the constant `V^2/4`, which
gives the first joint gap, with `D = 0`. After it the low rows are
`h` modulo `3^K`, so their next d digits are those of h, and the
high state is `1/4` modulo `3^K`, whose digits are 2, 1 and then
zeros. That gives the bridges, and after them the second joint gap,
with `D_(j') = 8 (2/3)^(2d) (v - 1)`. The estimates behind "within
`2/15`" were not derived for this page.

**One size, rebuilt.** At `j = 3200` the construction gives
`L = 40`, `d = 28`, `s = 136`, `j' = 3268` and a root of 2511 bits.
For this page the root was built from the recipe and the digits of
all 2511 squares were read through the four gaps: every digit there
is 0, the two bridges hold 21 and 2 occupied columns, statement 3
holds at every r, and `D_(j')` is positive, of 587 bits, with
`v_3 = 80`.

**Standing.** *Report.* From working notes. A second reader judged
that the statement stands, and supplied a threshold, `j >= 65536`,
under which the estimates hold; the notes had "large". It read
every digit of every square at `j = 3200, 3280, 4000`, where the
squares occupy 6776, 6894 and 8449 columns, and checked six squares
through the four gaps at `j = 25600, 51280, 65536`. The identity for
`D_i` was derived for this page; the construction was followed as
above and rebuilt at `j = 3200`.

## What this page does not give

- **Not (T), and no floor.** The first report closes a way of
  splitting a numeral. The second and the third close two ways of
  charging empty columns of squares. The count of occupied columns
  that the statement S of L13545 asks is open.
- **No effective bound in the first report.** Its lower bound has a
  constant from the Subspace Theorem that is not computed.
- **No review.** The statements were judged by a second reader and
  worked out again, in part, by the author of this page.
