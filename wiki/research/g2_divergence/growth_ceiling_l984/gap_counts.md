---
name: research/g2_divergence/growth_ceiling_l984/gap_counts
title: Lower bounds on the number of gaps of an orbit and of a cycle
desc: |
  Reports on lower bounds for the number of blocks of even terms of an
  orbit. A window with one marked gap in any position has more than
  L/(100 log2 L) gaps, L = log2(2N). Any r gaps left out of the
  squared-logarithm floor cost 2r octaves, which gives circuits to a
  cycle with few long gaps. An octave with few gaps holds a long gap.
  A junction lemma, three forms of a rejoining inequality, and four
  statements without proof. Nothing here is the linear floor.
tags: []
sources: []
created: 2026-12-04T02:04:02Z
updated: 2026-12-07T09:42:30Z
---

# Lower bounds on the number of gaps of an orbit and of a cycle

[[research/g2_divergence/growth_ceiling_l984/_index|..]]

***

**This page reports lower bounds on the number of gaps of an orbit,
which are its blocks of consecutive even terms, and on the number of
circuits of a cycle. None of them is the linear floor.** It has eight
sections of reports:

- one marked gap in any position of a window;
- any r gaps left out of the count of the even terms;
- an octave with few gaps holds a long gap;
- from a floor for the gaps of a window to a squared logarithm, which
  is unchecked;
- the junction lemma;
- three forms of a rejoining inequality;
- two reports beside L13567, on the start of a least violation and
  on the starts 1 and 2;
- four statements without a proof file.

**Setting.** `T` is the shortcut map on the positive integers, `b(n)`
the bit length of n, and `E_t(n)` the number of even terms among the
first t terms `n, T(n), ..., T^(t-1)(n)`. Write `x_t = T^t(n)` and
`y_t = x_t + 1`: an odd step is `y -> 3y/2` and an even step is
`y -> (y + 1)/2`. Put `alpha = log2 3`, `delta = alpha - 1` and
`q = 2/3`. `Z_(2)` is the ring of the rational numbers with odd
denominator. As on the card of
[[theory/g2_divergence/L13564_terminal_gap_even_step_floor/_index|L13564 (tier 0), which has the floor for a window with one long gap that ends late]],
a **gap** of the first N terms is a maximal block of consecutive even
terms among them, and `rho` is the number of gaps. A **run** is a
maximal block of consecutive odd terms, and a **circuit** is a run
with the gap after it. A positive cycle has n elements, K of them
odd, m circuits and least element `x_min`; in the paragraphs on
cycles the orbit is that of `x_min`, and n is the number of elements.

**The gap floor.** The gap floor at the entrance C says: there are
`c > 0` and `N_0` such that for every `n >= 1` and every integer
`N >= max(N_0, C (1 + b(n)))` the first N terms of the orbit of n
have more than `c log2 N` gaps. The corpus has no proof of it at any
entrance. The nearest claims are clause (b) of L13564, for one long
gap that ends at least a quarter of the way into the window,
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|clause (a) of L13557 (tier 0), for a window with at most `N^(4/5)/10^7` even terms]],
[[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599 (tier 0), giving an elementary multi-gap (`MG_k`) even-step floor for arbitrary `k >= 1` marked gaps]],
[[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600 (tier 0), proving the bivariate one-marked-gap (`MG_1`) floor in any position at `N >= 2^2000` (with both a `L591` route and a `L328`-only hybrid bisection route)]],
and
[[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601 (tier 0), proving the multi-gap octave cascade from `MG_k` and three trivariate obstructions blocking naive `MG_2`]].
[[research/g2_divergence/growth_ceiling_l984/cone_clause|The page on the cone clause states a clause about lattice points that would give the gap floor]].
The linear floor (LF) is another statement: there are `c > 0` and B
with `E_t(n) >= c t - B (1 + b(n))` for every `n >= 1` and `t >= 0`.
It counts even terms, and the gap floor counts blocks of them.

**Standing of what is here.** Each report says what stands behind it:
a second reader of the write-up, a second reader's own proof or
program, or nobody. Where a report says that the argument was
checked line by line, the author of this page followed every step as
it stands on the page; that is one reading and not a review. Nothing
on this page has a tier, and no record of a reading is filed. The
programs that the reports name are not in the repository and were
not rerun.

## One marked gap in any position

*Report, not derived here.* Let `n >= 1` and let
`N >= max(2^(2^200), 10 (1 + b(n)))` be an integer. Mark one gap of
the first N terms, of any length and in any position. If at most
`N^(4/5)/10^7` of the first N terms are even and outside the marked
gap, then

    rho > L / (100 log2 L),     L = log2(2N).

The card of L13564 records this statement as read. A second reader
of the write-up found that it stands, with one repair: in step 1
below, d and G are integers. No step was derived for this page, and
the theorem in print behind step 1 was not read here.

**The argument.** Suppose that `rho <= L/(100 log2 L)`.

*Step 1: a polynomial in two variables at the point.* Let `d >= 1`
and `1 <= G <= N` be integers, `1 <= J <= 4`, `d D <= N`,
`x = q^d` and `y = 2^G`. Let `A = sum a_(ij) X^i Y^j` be a nonzero
polynomial with integer coefficients of absolute value at most
`H >= 1`, `0 <= i <= D` and `0 <= j <= J`, and let W be the largest
`x^i y^j` over the `(i, j)` with `a_(ij) != 0`. If `2^G > 2H + 1`
and `3^d > H`, then

    |A(x, y)| >= W ( 2^(-2^100 (1 + log2 H) L) - (D + 1)(J + 1) H 2^(-d/100) ).

Give `(i, j)` the score `j G - delta d i`, the logarithm of
`x^i y^j`, and keep the points of the support whose score is within
`d/100` of the largest. Two points with one j differ in score by at
least `delta d > d/100`, so each j has at most one kept point. Any
three kept points lie on one line: for two differences `(Di, Dj)`
from one kept point, `|delta Di - (G/d) Dj| <= 1/100`, so the
determinant of the two differences, an integer, is at most
`2J/(100 delta) < 1` in absolute value. Let `(k, t)`, with `t > 0`,
be the primitive direction of the line. Then `k >= 0`, because a
step with `k < 0` changes the score by more than `d/100`. The kept
terms add up to `x^(i_0) y^(j_0) p(theta)`, where
`theta = 2^(t G + d k) / 3^(d k)` and p is a polynomial with integer
coefficients of absolute value at most H, of degree `v <= J`, with
nonzero constant and leading coefficients; and
`x^(i_0) y^(j_0) max(1, theta^v) = W`. The number `p(theta)` is not
zero, by the test for rational roots: if `k > 0` the denominator of
`theta` in lowest terms is `3^(d k) > H`, and if `k = 0` its
numerator `2^(t G)` is above H. The bound
`|p(theta)| / max(1, theta^v) >= 2^(-2^100 (1 + log2 H) L)` is where
a theorem in print enters: Matveev's lower bound for linear forms in
logarithms,
[[theory/g1_tower/L591_linear_forms_import_row/_index|in the form that L591 (tier 0) quotes from Ddamulira, Luca and Rakotomalala]].
It is applied, for each positive real root `beta` of p, to
`theta/beta - 1` with the three numbers 2, 3 and `beta`. A negative
or a nonreal root is at a distance from `theta` that the size of the
coefficients bounds from below. The terms that are not kept add up
to at most `(D + 1)(J + 1) H W 2^(-d/100)`. That d and G are
integers is needed: with the real number `G = d log2(3/2)` and
`A = 1 - XY` the value is zero.

*Step 2: the grid.* Put `m_0 = 10^7` and `Q = ceil(L^2)`. For the
gap i let `o_i` be the number of odd terms before it.
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_proof|The pigeonhole argument of section 3 of the proof of L13534]],
with boxes of side `1/Q` for the fractional parts of
`k m_0 o_i / N`, gives an integer `m = m_0 k` with
`1 <= k <= Q^rho`, the stride `d = floor(N/m)`, and nondecreasing
integers `0 <= l_i <= m` with
`|o_i - d l_i| <= R <= (d + 1)/Q + m`. For `L >= 2^200` the source
computes `log2 m <= 24 + (2 log2 L + 1) L / (100 log2 L) <= L/40`.
So `m <= N^(1/30)` and `d >= N^(29/30)/2`; and `M = d m` has
`N - m < M <= N`. With `E'` the number of even terms outside the
marked gap, `E' + m + L + 10 <= d/L^2` and `R <= 3d/L^2`.

*Step 3: two polynomials.* For the gap i let `e_i` be the number of
even terms before it and `g_i` its length. Identity (1.1) of the
proof of L13564, for the N terms, is

    n + 1 + sum_i 2^(e_i) (2^(g_i) - 1) q^(o_i) = 2^N 3^(-(N - E_N(n))) (T^N(n) + 1),

since a gap that starts at the position `o_i + e_i` has the
coefficient `3^(e_i) q^(o_i + e_i) = 2^(e_i) q^(o_i)`. Let the
marked gap have length G and start at the position p, with `e_*`
even and `o_*` odd terms before it, and the label `l_*`. Put
`B = 6^R`, `Z = B (n + 1)` and `a_i = B q^(o_i - d l_i)`, an integer
between 1 and `9^R`. Let `S_0` be the sum of the terms
`2^(e_i) (2^(g_i) - 1) a_i X^(l_i)` of the gaps before the marked
one, less the term `2^(e_*) a_* X^(l_*)`. Let `S_1` be the term
`2^(e_*) a_* X^(l_*)` plus the terms
`2^(e_i - G) (2^(g_i) - 1) a_i X^(l_i)` of the gaps after the marked
one. Then, with `x = q^d` and `y = 2^G`:

- `Z + S_0(x) + y S_1(x)` is B times the right side of the identity,
  and so lies in `2^M Z_(2)`;
- `S_0` has degree at most `l_*`, and `S_1` is divisible by
  `X^(l_*)` and has nonnegative coefficients;
- the coefficients of `S_0` and `S_1` are integers of absolute value
  at most `C = (rho + 1) 9^R 2^(E')`;
- `Z + S_0(x) = B 2^(e_*) q^(o_*) T^p(n) >= 2Z/3`, by the identity
  for the first p terms and because `T^p(n)` is a positive even
  integer;
- `y x^(l_*) <= Z`, because
  `2^G <= T^p(n) < (3/2)^(o_*) (n + 1)`.

So `log2 Z <= N/10 + R log2 6`.

*Step 4: the marked gap ends before the middle.* If `p + G >= N/2`,
clause (b) of L13564 applies to the marked gap and gives
`rho > (log2 N)/101`, which is more than `L/(100 log2 L)`. If
`G >= N/4`, the same clause gives `p + G > N/2`. The source uses a
form of that clause with `(log2 N)/400`; the clause on file is
enough. So `p + G < N/2` and `G < N/4`. Put `s = l_*/m`, `g = G/M`
and `D_* = 283/500`. Then
`s + g <= (N/2 + R)/(N - m) < 0.50005` and `g < 0.251`.

*Step 5: the case `s <= 2 D_* - 1 + g`.* Put
`m_1 = m - floor(G/d)`, `b = m_1 - l_*`, `F = S_1 / X^(l_*)` and
`k = ceil(b/2 + m/10000)`. Then `b > 0.49 m` and `k < b`. A pair of
polynomials of degree at most k has `2 (k + 1)` coefficients, which
is more than b by `m/5000`. So the pigeonhole principle gives a
nonzero pair `(Q_1, A_1)` of degree at most k, with integer
coefficients of absolute value at most
`H_1 = 2^(ceil(100000 (5 + log2(C + 1) + log2(m + 2))))`, such that
`X^b` divides `Q_1 - F A_1`. Put

    Phi = (Z + S_0(x)) A_1(x) + y x^(l_*) Q_1(x).

- `Phi` lies in `2^M Z_(2)`. It is
  `(Z + S_0(x) + y S_1(x)) A_1(x)` plus
  `y x^(l_*) (Q_1 - F A_1)(x)`, and each term of the second part
  has 2-adic order at least `G + d m_1 >= d m`.
- `Phi` is not zero. The first nonzero coefficients of `A_1` and
  `Q_1` are at one index and have one sign, because `F(0) > 0` and
  `k < b`. The later terms do not change the signs of `A_1(x)` and
  `Q_1(x)`, because `H_1 x/(1 - x)` is small. And `Z + S_0(x)` and
  `y x^(l_*)` are positive.
- The polynomials `S_0 A_1`, `X^(l_*) Q_1` and `A_1` have degree at
  most `l_* + k <= 0.5665 m`. So `3^(d (l_* + k)) Phi` is an
  integer and a multiple of `2^M`. By `y x^(l_*) <= Z` and
  `x < 1/2` it is at most `6 * 3^(d (l_* + k)) 2^K Z` in absolute
  value, with `2^K` a bound for the coefficients of the three
  polynomials. That is below `2^M`, because
  `0.5665 (317/200) + 0.10002 < 1` and `3^200 < 2^317`.

This is a contradiction.

*Step 6: the case `s > 2 D_* - 1 + g`.* Then `g < 0.1841` and
`y x^(l_*) <= 2^(-M/5000)`. Take `J = 4, 3, 2, 1` as g lies in
`(0, 3/40]`, `(3/40, 1/10]`, `(1/10, 41/250]` and
`(41/250, 1841/10000)`. Put `a = 12 g/7` and `D = floor(D_* m)`.
Look for polynomials P and A in X and Y with terms `X^i Y^j`,
`0 <= j <= J` and `ceil(j a m) <= i <= D`, such that every
coefficient of `P - (S_0 + Y S_1) A` at an `X^i Y^j` with
`d i + j G < M` is zero. Each term allowed has absolute value at
most 1 at the point, because `12 delta/7 > 1`. The source counts the
coefficients against the equations: there are at most `6m`
equations, and the coefficients are more by `m/30`. The least values
of that surplus divided by m, on the four intervals, are `209/2625`,
`139/1400`, `39/875` and `13/250`, before a loss of fewer than 100
to integer parts. So there is a nonzero solution with integer
coefficients of absolute value at most
`H = 2^(ceil(1000 (6 + log2(C + 1) + log2(m + 2))))`, and it has
`A != 0`.

- If `y <= 2H + 1`, the polynomial `S_0 + y S_1` has nonnegative
  integer coefficients of few bits, and
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|clause (a) of L13534 (tier 0) excludes the data]].
- If `y > 2H + 1`, step 1 applies to A. At the threshold the source
  gets `|A(x, y)| >= W (2^(-d/10000) - 2^(-d/110))`. The terms of
  `P - S_0 A` at the point add up to at most
  `2 (J + 1)(m + 2) C H W (x^(0.09 m) + 2^(-M/5000))`, which the
  source bounds by `W 2^(-M/10000)`. So
  `P(x, y) + Z A(x, y) = (Z + S_0(x)) A(x, y) + (P - S_0 A)(x, y)`
  is not zero: its first part is at least `(2Z/3) |A(x, y)|` in
  absolute value, which is more than the second part. The number
  `I = 3^(d D) (P(x, y) + Z A(x, y))` is an integer. It is a
  multiple of `2^M`, because `P + Z A` is the sum of
  `P - (S_0 + Y S_1) A` and `(Z + S_0 + Y S_1) A`, and both have
  2-adic order at least M at the point. And
  `log2 |I| <= d D log2 3 + log2 Z + log2(2 (J + 1)(m + 1) H) < M`,
  because `D_* (317/200) + 1/10 < 1`.

This is a contradiction, and the statement follows.

**What is shortened.** Three parts of the source are not restated:
the count of coefficients and equations in step 6, the constants at
the threshold `2^(2^200)`, and the proof of the bound for
`p(theta)` root by root.

**What the second reader did.** It read every step, made the
constants of step 1 explicit, recomputed the four least values of
step 6, and tested the identities of steps 3 to 6 with exact
integers on windows of 50,000 steps of six positive integers. Its
repair is the one named above.

**What it does not give.** Not the gap floor: the bound is
`L/(100 log2 L)` and not `c log2 N`. The loss comes from step 1,
whose bound has the factor L, and the grid of step 2 pays for it
with boxes of side `1/L^2`; with `rho = c log2 N` gaps that grid has
no stride left. Nothing for two marked gaps. Against clause (b) of
L13564, this covers the long gaps that end early, with a weaker
bound and a far larger threshold.

## Any r gaps left out

*Report.* A second reader confirmed this by a proof and a program of
its own. The argument on this page was checked line by line when it
was written, with clause (a) of L13557 and two lemmas of its proof
page taken as they stand.

**A block of even terms is short for its position.** Let the terms
at the positions `[p, p + G)`, `G >= 1`, of the orbit of n be even.

- (a) `2^(G + p) < 3^p (n + 1)`, so
  `G < delta p + log2(n + 1)`.
- (b) Let `U >= b(n)/9` be real and `W_j = [4^j U, 4^(j+1) U)` for
  `j >= 0`. The block meets at most two of the `W_j`.

*Proof.* (a) Every step multiplies y by at most `3/2`, so
`x_p < (3/2)^p (n + 1)`; and `x_(p+G) = x_p / 2^G >= 1`. (b) The
block meets `W_j` only if `4^j U < p + G` and `p < 4^(j+1) U`. If it
met `W_j`, `W_(j')` and `W_(j'')` with `j < j' < j''`, then
`4^(j'') U >= 16 * 4^j U > 4p`, and
`4^(j'') U < p + G < alpha p + b(n)` by (a). So
`p < b(n)/(4 - alpha)` and
`4^(j'') U < (4/(4 - alpha)) b(n) < 1.66 b(n)`. But
`4^(j'') U >= 16 U >= (16/9) b(n)`, which is more.

**The octaves.** Let `n >= 1`, let U be an integer with
`U >= max(2^1000, 100 (2 + b(n)))`, and put `s_j = 4^j U` and
`W_j = [s_j, 4 s_j)` for `j >= 0`. This page calls the `W_j`
octaves: the position grows by the factor 4 in each. Let `t >= 4U`,
and let `J = floor(log_4 (t/U))` be the number of octaves that end
at or before t. For `j < J` let `e_j` and `rho_j` be the numbers of
even terms and of maximal blocks of even terms at the positions of
`W_j`. The gaps are those of the first t terms, and `rho` is their
number.

**Input.** For each `j < J`,

    rho_j > (log2(3 s_j))/100     or     e_j > 2.25 * 10^(-7) * 3 s_j * 2^(-20 rho_j).

This is clause (a) of L13557 for the start `T^(s_j)(n)` and
`N = 3 s_j`. Its conditions hold: `3 s_j >= 2^1000`, and
`3 s_j > 5 (1 + b(T^(s_j)(n)))` by Lemma 2.2 of
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_proof|the proof page of L13557]],
because `s_j >= 100 (2 + b(n))`. It is the proof of clause (b) of
L13557 with n in the place of the least element of a cycle. As
there, the blocks of the octaves, without the first block of each
octave, lie in distinct gaps.

**Statement.** Take any r gaps of the first t terms, and let `E_out`
be the number of even terms among the first t that lie outside them.

- (i) If `2r < J`, then
  `E_out > (J - 2r)(log2(3U) + J - 2r - 1)/100 > (J - 2r)^2/100`.
- (ii) Let `j_0` be the least integer `j >= 0` with
  `(3 s_j)^(4/5) >= 10^7 E_out`. If `J - 2r > j_0`, then
  `rho > (J - 2r - j_0) ((log2(3U) + j_0 + J - 2r - 1)/100 - 1)`.

*Proof.* By (b) above the r gaps meet at most `2r` octaves. Call the
other octaves clean. Every even term of a clean octave is outside
the r gaps.

(i) In a clean octave, if `rho_j > (log2(3 s_j))/100` then
`e_j >= rho_j > (log2(3 s_j))/100`. Otherwise
`2^(-20 rho_j) >= (3 s_j)^(-1/5)`, so
`e_j > 2.25 * 10^(-7) (3 s_j)^(4/5)`, which is more than
`(log2(3 s_j))/100` because `3 s_j >= 2^1000`. The octaves are
disjoint, at least `J - 2r` are clean, and `log2(3 s_j)` increases
with j. So `E_out` is more than the sum of
`(log2(3U) + 2i)/100` over `0 <= i < J - 2r`, which is the first
bound. The second holds because `log2(3U) > 1`.

(ii) For a clean `j >= j_0`,
`e_j <= E_out <= (3 s_j)^(4/5)/10^7`. The second alternative of the
input would give `2^(-20 rho_j) < (3 s_j)^(-1/5)`. So
`rho_j > (log2(3 s_j))/100` in either case. At least `J - 2r - j_0`
octaves with `j >= j_0` are clean. Their blocks, without the first
of each, lie in distinct gaps, so `rho` is at least the sum of
`rho_j - 1` over them. That sum is more than the sum of
`(log2(3U) + 2j)/100 - 1` over `j_0 <= j < J - 2r`, which is the
bound.

**For every orbit.** Take `U = max(2^1000, 100 (2 + b(n)))`. For
every `n >= 1`, `r >= 0` and `t >= 4U` with
`floor(log_4 (t/U)) > 2r`, the even terms among the first t that lie
outside any r gaps number more than

    (floor(log_4 (t/U)) - 2r)^2 / 100.

So a gap costs two octaves. With `r = 0` this is a floor of the
kind of clause (c) of L13534. With all the gaps left out, `E_out`
is 0, and (i) gives `rho >= J/2` and no more.

**For cycles.** Let a positive cycle have `K >= 2` odd elements.
Take the start `x_min`, `t = n` and
`U = max(2^1000, ceil(100 (11 + (143/10) log2 K)))`. By Lemma 2.1 of
the proof page of L13557, `U >= 100 (2 + b(x_min))`; and the gaps of
the first n terms are the m gaps of the cycle. So (i) and (ii) hold
with `rho = m`. Write `Lam = log2 K` and let `Lam <= 2^980`. Then
`U = 2^1000`, and `J >= floor((Lam - 1000)/2)` because `n > K`.
Suppose that all but `K^kappa` of the even elements lie in r gaps,
with `kappa < 4/5`. Then `j_0 <= max(0, ceil(5 kappa Lam/8 - 485))`,
and (ii) gives

    m > ((1/2 - 2r/Lam)^2 - (5 kappa/8)^2) Lam^2/100 - O(Lam).

At `kappa = 2/5`, `r <= Lam/10` and `Lam >= 10^5` the right side of
(ii) is at least `(0.05 Lam - 17)(0.55 Lam - 84.5)/100`, which is
more than `Lam^2/3700`. For it increases with `J - 2r`, which is at
least `0.3 Lam - 501`, and decreases with `j_0`, which is at most
`Lam/4 - 484`.

**Cycles with few circuits.** Let `10^5 <= log2 K <= 2^980`. A cycle
with fewer than `(log2 K)^2/3700` circuits has more than
`(log2 K)/10` gaps of length at least `K^(2/5)/(log2 K)^2`. For
otherwise leave out the gaps of that length: they are at most
`Lam/10`, and the even elements outside them number less than
`m K^(2/5)/Lam^2 < K^(2/5)`, so `m > Lam^2/3700` by the last
paragraph.

**What the second reader did.** It read clause (a) of L13557 and
Lemma 2.2 of its proof page, derived (b) again, and found no gap
that meets three of the `W_j` among 12,170,058 gaps of the starts
below `2^13`, with `U = ceil(b(n)/9)`. With exact integers it found
the bound of (ii) above `Lam^2/3700` at five values of `Lam` from
`10^5` to `10^12`.

**What was on file, and the search.** The search was run with
`grep -rn` on `wiki/`, for fixed strings: the constant `3700`; the
phrases `two octaves`, `octaves`, `meets at most two`,
`gaps left out`, `any r gaps`, `left out`, `few circuits` and
`longest gap`; and the formulas `K^(2/5)`, `(log2 K)/10`, `J - 2r`
and `2r octaves`. The counts leave out this page and the text that
points to it: its row in the folder's index, and the links to it on
the card of L13564 and on the page on the cone clause.

- `3700` is on 22 pages, inside other numbers and as a parameter
  of another family of maps; none is about gaps or circuits.
- `two octaves` is on five pages, all of L13503, where a band
  `[L, 4L)` of endpoints is said to have two octaves: an octave
  there is a doubling. `octaves` is on five more pages, none about
  gaps. `meets at most two` is on 12 pages, about cells, bins and
  segments of other objects.
- `gaps left out`, `any r gaps`, `K^(2/5)`, `(log2 K)/10`, `J - 2r`
  and `2r octaves` are on no page.
- `longest gap`, on 8 pages, and `left out`, on 27, lead to the two
  nearest claims. Clauses (c) and (d) of L13557 leave out the
  longest gap of a cycle: the case `r = 1` there. Clause (a) of
  L13564 leaves out the gap in which one window ends.
- `few circuits`, on 6 pages, leads to
  [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499 (tier 1), whose clause (ii) says that only finitely many cycles have `m < c ln K`, with no bound that can be computed]].

No page found has a count with r gaps left out, or the statement on
cycles with few circuits. The library was not searched, and no
search of the literature was run.

**What it does not give.** No floor for one window with two long
gaps. No bound for m beyond the order `log K` without a condition on
the gaps. Nothing below `2^1000` steps. The source names what fails
on a positive rational cycle with one gap: its height has about as
many bits as its period has terms, so no window of it meets the
condition `N >= 5 (1 + b)` of L13557 (a), read with the height in
the place of the bit length.

## An octave with few gaps holds a long gap

*Report.* A second reader confirmed this by a proof and a program of
its own, and corrected one constant, which is corrected here. The
argument on this page was checked line by line when it was written.

Keep the setting of the last section. Call the octave `W_j`, `j < J`,
**good** if `rho_j > (log2(3 s_j))/100` and **bad** otherwise, and
put

    ell_j = 2.25 * 10^(-5) (3 s_j)^(4/5) / log2(3 s_j).

- (i) A bad octave has a block of more than
  `2.25 * 10^(-7) * 3 s_j * 2^(-20 rho_j) / rho_j >= ell_j` even
  terms. It lies in a gap of at least that length that meets `W_j`.
- (ii) Let `LL` be the set of the gaps that hold such a block for
  some bad j. The number of bad octaves is at most `2 |LL|`.
- (iii) `rho` is at least the sum of `rho_j - 1` over the good j,
  and at least `|LL|`.
- (iv) If at most half of the J octaves are bad, then with
  `k = ceil(J/2)`, `rho > k ((log2(3U) + k - 1)/100 - 1)`. With
  `U = 2^1000` this is `(log2 t)^2/1600 - O(log t)`.
- (v) If more than half are bad, more than `J/4` gaps are in `LL`.

*Proof.* (i) By the input a bad octave has
`e_j > 2.25 * 10^(-7) * 3 s_j * 2^(-20 rho_j)` even terms in
`rho_j <= (log2(3 s_j))/100` blocks, and then
`2^(-20 rho_j) >= (3 s_j)^(-1/5)`. (ii) A gap meets at most two
octaves. (iii) The blocks of the good octaves, without the first of
each, lie in distinct gaps; and the gaps of `LL` are distinct. (iv)
At least k octaves are good, and the sum of
`(log2(3U) + 2i)/100 - 1` over `0 <= i < k` is the bound. (v) is
(ii).

**With r blocks.** A bad octave with `rho_j = r` blocks has a block
of more than `2^(-20r - 23) * 3 s_j / r` even terms. The exponent is
23 and not 22: the constant `2.25 * 10^(-7)` of the input is above
`2^(-23)` and below `2^(-22)`.

**What is left.** By (iv), with `U = 2^1000`, an orbit with fewer
than `(log2 t)^2/1600 - O(log t)` gaps among its first t terms, and
a cycle with so few circuits, has more than half of its octaves bad:
each of those holds at most `(log2(3 s_j))/100` blocks, one of them
longer than `ell_j`, and more than `J/4` gaps of the orbit are that
long. With the last section: on a cycle up to `(log2 K)/10` long
gaps cost two octaves each, and what the two sections leave is long
gaps in more than half of the octaves.

## From a floor for the gaps of a window to a squared logarithm

*Report, not derived here. It is unchecked:* no second reader has
read this argument, and the source's own note marks it unchecked.

**Statement.** Suppose that the gap floor holds at some entrance
`C >= 10`, with constants c and `N_0`. Then every orbit has at least
`c' (log2 t)^2` gaps among its first t terms, for a `c' > 0` and for
large t; and a cycle with K odd elements has
`m >= c' (log2 K)^2 - C'` circuits. The source does not give `c'`,
`C'` or the range of t.

**The argument, as the source has it.** Put `lam = 2 + C delta`. For
`s >= 2C (2 + b(n))`, `b(T^s(n)) <= b(n) + delta s + 1`, and so
`(lam - 1) s = (1 + C delta) s >= C (1 + b(T^s(n)))`. So the gap
floor applies to the `(lam - 1) s` terms from `T^s(n)`, once that
length is at least `N_0`. The windows `[s, lam s)` on the scales
`s, lam s, lam^2 s, ...` each hold more than
`c log2((lam - 1) s) - 1` gaps that no earlier window holds, and the
sum over the scales up to t is of the order of `(log2 t)^2`. The
source states the bound for cycles in one line.

**What it would use.** By (iv) of the last section the gap floor is
needed only on more than half of the octaves of each orbit; that
part is checked there. The statement of this section is not.

## The junction lemma

*Report.* A second reader confirmed the lemma by a proof of its own
and the figures by a program of its own. The lemma and its use on a
cycle were checked line by line when this page was written; the
figures were not rerun.

**Setting.** Number the circuits of an orbit. The circuit i starts
at `Y_i = 2^(a_i) u_i` in the coordinate y, with `u_i` odd, so that
its run has `a_i` odd terms. Put `beta_i = log2 Y_i` and
`h_i = log2 u_i = beta_i - a_i`. After the run, y is the odd number
`3^(a_i) u_i`; the gap has `G_i = v_2(3^(a_i) u_i - 1)` even terms;
and `Y_(i+1) = (3^(a_i) u_i - 1)/2^(G_i) + 1`. Since `2^(G_i)`
divides `3^(a_i) u_i - 1`,
`Y_(i+1) <= 2 * 3^(a_i) u_i / 2^(G_i)`, and so

    beta_(i+1) <= beta_i + delta a_i - G_i + 1.

**The law.** For integers `k >= 0` and a real `s >= 0`, the law
`(J_k, s)` says that at every circuit start

    a_(i+1) + ... + a_(i+k) <= h_i + s:

the next k runs fit in the bits of the cofactor `u_i`, up to s.

**Lemma.** Under `(J_k, s)`,
`beta_(i+k+1) <= alpha beta_i + delta s + k + 1`.

*Proof.* The inequality above, used `k + 1` times, gives
`beta_(i+k+1) <= beta_i + delta (a_i + ... + a_(i+k)) + k + 1`; and
`a_i + (a_(i+1) + ... + a_(i+k)) <= a_i + h_i + s = beta_i + s`.

**On a cycle.** So the height grows by at most the factor `alpha` in
`k + 1` circuits. Let a positive cycle with K odd elements and m
circuits obey `(J_k, s)` at every circuit start, and number its
circuits from the one that starts at `x_min`. Put
`c = (delta s + k + 1)/delta`. By the lemma
`beta_(j(k+1)) + c <= alpha^j (beta_0 + c)`, and without the law
`beta_(i+1) <= alpha beta_i`, because `a_i <= beta_i` and
`G_i >= 1`. So `beta_i <= alpha^(j + k) (beta_0 + c)` for
`i = j (k + 1) + r'` with `0 <= r' <= k`. The longest run has at
least `K/m` terms, and a run of a terms starts at a multiple of
`2^a`; so some `i < m` has `beta_i >= K/m`. Hence

    m - 1 >= (k + 1) ( log_alpha ( K / (m (beta_0 + c)) ) - k ).

By Lemma 2.1 of the proof page of L13557,
`beta_0 <= (143/10) log2 K + 9`. So for fixed k and s, along cycles
with K tending to infinity,

    m >= (k + 1) (log2 K) (1/log2(alpha)) (1 - o(1)),     1/log2(alpha) = 1.5050...

With `k = 0` there is no law, and this is the elementary bound. The
source states the last display in one line; the steps before it are
filled in here.

**Figures, as reported.** For an odd start z let a be the length of
its run, G the length of the gap after it, `a'` the length of the
next run, and h the bit length of the cofactor of `z + 1`. A second
reader's program, like the source's, finds over the 2,097,151 odd
`z < 2^22` that `G + a' - h <= 9`, with equality at `z = 4095`,
where `3^12 + 15 = 2^10 * 519`, and that `G + a' - h >= 0` for 938
starts. The figures come from computations that were not rerun here.

**What it does not give.** No law `(J_k, s)` is proved here for any
`k >= 1`. The source says that the law with a loss
`s = (lambda - 1) beta_i + C(k, lambda)` is clause (i) of L13499.
The source does not derive that relation, and it is not derived
here. The lemma shows what a law for `k + 1` runs is worth on a
cycle; it gives no bound for m by itself.

## Rejoining, in three forms

*Report.* A second reader confirmed this by a proof of its own, and
the four examples by a program of its own. The argument on this page
and the four examples were checked line by line when it was written.

Let n reach v in t steps, with O odd steps and E even steps, and let
m reach v with O odd steps and `E - D` even steps, `D >= 1`. By
identity (3.1) of
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_proof|the proof of L13555]],
`v + 1 = 3^O 2^(-t) (n + 1 + S_n)`, where `S_n >= 0` is the sum of
`3^j q^(p_j)` over the positions `p_0 < p_1 < ...` of the even steps
of n. The same holds for m with `t - D` steps. So

    2^D (m + 1) = n + 1 + S_n - 2^D S_m <= n + 1 + S_n.

- If `S_n < 1`, then `2^D (m + 1) <= n + 1`: both sides are
  integers.
- If n is odd and `S_n < 2`, then `2^D (m + 1) <= n + 1`: the left
  side is even and at most `n + 2`, which is odd.
- Always `2^D (m + 1) <= 2^r (n + 1)`, where r is the number of gaps
  among the first t terms of n. A gap of g terms takes y from Y to
  `(Y + 2^g - 1)/2^g <= 2Y/2^g`, because `2^g` divides `Y - 1` and
  `Y - 1 >= 2^g`. An odd step multiplies y by `3/2`. So
  `v + 1 <= 3^O 2^(-t) 2^r (n + 1)`, that is
  `n + 1 + S_n <= 2^r (n + 1)`.

So a start whose history to v has D even steps fewer rejoins only
if `r >= D + log2((m + 1)/(n + 1))`.

**Without a condition it is false.** `2^D (m + 1) <= n + 1` fails at
`(n, m, v) = (5, 1, 2)`, `(6, 3, 5)`, `(61, 15, 80)` and
`(37, 19, 11)`. At the first, 5 reaches 2 by one odd and two even
steps, 1 reaches 2 by one odd step, and `4 * 2 > 6`.

[[research/g2_divergence/growth_ceiling_l984/junction_tests_and_meeting_histories|Another page reports examples of both signs of `n - 2^D m`, and what a history that saves two terms or more loses in height]].
[[research/g2_divergence/growth_ceiling_l984/sparse_tilt_cut_forms_and_smaller_starts|Another page reports starts `2^r - 1` that no smaller start rejoins with a bounded number of even steps, whatever its number of odd steps]].

## Two reports beside L13567

[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567 (tier 0) describes a least violation of the bound `t <= K (1 + b(n) + E_t(n))`, if there is one, and bounds from below a weighted difference of two orbits that do not meet and whose even counts stay within one]].
The two statements here are not clauses of it. As on its card,
`C(u, t) = 1 + b(u) + E_t(u)` is the **charge**. For an integer
`K >= 1` a **K-violation** is a pair `u >= 1`, `t >= 0` with
`t > K C(u, t)`, and the **least** K-violation is the one whose
triple `(C(u, t), t, u)` is least in lexicographic order, written
`(Q, t, n)`. There is a least one whenever there is one, because the
order on triples of nonnegative integers is a well-order.

### The start of a least violation is 1 or 3 modulo 6

**Statement.** Let `K >= 1` be an integer for which a K-violation
exists, and let `(Q, t, n)` be the least. Then n is odd and 3 does
not divide `n + 1`.

**Argument.** *n is odd.* `Q >= 2`, so `t > K Q` gives `t >= 3`. If n
were even, put `u = n/2 >= 1`. Then `T^i(u) = T^(i+1)(n)` for every
i, so `E_(t-1)(u) = E_t(n) - 1`, and `b(u) = b(n) - 1`. So
`C(u, t - 1) = Q - 2`, and `t - 1 >= K Q > K (Q - 2)`. So
`(u, t - 1)` is a K-violation of smaller charge.

*3 does not divide `n + 1`.* Otherwise, n being odd,
`n + 1 = 6k` with `k >= 1`. Put `m = 4k - 1`. It is odd,
`3 <= m < n`, and `T(m) = 6k - 1 = n`. The orbit of m is m and then
the orbit of n, so `E_t(m) = E_(t-1)(n) <= E_t(n)`, and
`b(m) <= b(n)`. So `C(m, t) <= Q` and `t > K C(m, t)`: the pair
`(m, t)` is a K-violation, and its triple is smaller than
`(Q, t, n)`, by the charge, or by `m < n` when the charges are
equal.

**What it says.** A least violation starts at an odd integer that
has no odd predecessor. The two descents use the definition only,
and no clause of L13567. A K-violation exists exactly when the
linear floor fails in the form `E_t(n) >= t/K - (1 + b(n))`, and one
is known only for `K = 1` and `K = 2`, where the least violations
are `(4, 5, 1)` and `(14, 29, 27)`, with n equal to 1 and to 3
modulo 6.

**Standing.** *Report.* From a working text, where it is the last
clause of a longer sentence. A second reader judged that it stands,
for every `K >= 1` and not only from 1024 on as the sentence had it,
and derived both descents. The first half of that sentence, a bound
for the start as a floor of its end value, is the first item of the
next section; that reader did not check it, and it is not filed
here. The argument was derived again for this page, and the two
least violations and the identities of the two descents, on the
starts below 3000, were computed again.

### The starts 1 and 2, and the hypothesis of clause (d)

With the letters of the card, for starts n and m put
`Y_i = T^i(n) + 1`, `Z_i = T^i(m) + 1`, `d_i = E_i(m) - E_i(n)`,
`a_i = min(E_i(n), E_i(m))` and
`L_i = 3^(E_i(n) - a_i) Y_i - 3^(E_i(m) - a_i) Z_i`. Clause (d) has
two parts. If `|d_i| <= 1` and `T^i(n) != T^i(m)` for
`0 <= i <= N`, then
`log2 max(1, |L_N|) >= 5 (N - b(n))/16 - 3 (2 E_N(n) + 1)`; and if
moreover `N >= 1024 C(n, N)`, then `|L_N| > 2^(N/4)`.

**Statement.** Take `n = 1` and `m = 2`. For every `k >= 0`, at
`i = 2k` the two terms are 1 and 2, `d_i = 0` and `L_i = -1`; at
`i = 2k + 1` they are 2 and 1, `d_i = 1` and `L_i = -3`. So the two
orbits meet the hypotheses of the first part of (d) at every N, and
`|L_N| <= 3 < 2^(N/4)` for every `N >= 7`. Hence:

1. the second part of (d) does not hold without its added
   hypothesis `N >= 1024 C(n, N)`;
2. the second part is false with any constant `c < 2` in the place
   of 1024.

Nothing is shown for the constants between 2 and 1024.

**Argument.** The orbit of 1 is 1, 2, 1, 2, and so on, and that of 2
is the same from its second term. Among the first `2k` terms each
has k even ones, and among the
first `2k + 1` the orbit of 1 has k and that of 2 has `k + 1`. So at
`i = 2k`, `L_i = 2 - 3`, and at `i = 2k + 1`, `a_i = k` and
`L_i = 3 - 3 * 2`. For 1, `C(1, N) = 2 + floor(N/2)`, so
`2 C(1, N) - N` is 3 or 4 and `N < 1024 C(1, N)`: the added
hypothesis fails at every N, and (d) says nothing false here. Its
first part holds, with a right side of `(-86k - 53)/16` at `N = 2k`
and `(-86k - 48)/16` at `N = 2k + 1`. For a constant `c < 2`,
`N >= c C(1, N)` holds as soon as `N >= 4c/(2 - c)`, while
`|L_N| > 2^(N/4)` fails from `N = 7` on; for `c = 3/2` both happen
already at `N = 9`, where `C(1, 9) = 6`. With the two starts
exchanged, L and d change sign and `2 C(2, N) > N`.

**What it says.** Two orbits that never meet at equal times and
whose even counts stay within one need not be far apart: the
distance of clause (d) comes from the sparsity of the first orbit,
not from the matched counts alone.

**Standing.** *Report.* From a working text, which lists the facts
on the two orbits and does not compute `L_N` or name the
hypothesis. A second reader judged that it stands, supplied the
table and the two consequences, and checked them to `N = 300` in
both orders. The argument was derived again for this page and the
table was computed again to `N = 400`.

## Four statements without a proof file

Each of these four is stated without a proof file, and none was
derived or recomputed for this page. Each line says what stands
behind it.

- *The start of a least violation.* For an integer `K >= 1024` let
  `(n, t)` be the least pair with `t > K (1 + b(n) + E_t(n))`, in
  the order of
  [[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567 (tier 0), which describes such a pair]],
  and put `f = t - E_t(n)` and `z = T^t(n) + 1`. Then
  `n + 1 = floor(2^t z/3^f)` and
  `0 < 2^t z/3^f - (n + 1) <= 42756/50857`. Such a pair is not known
  to exist: there is one exactly when the linear floor fails in the
  form `E_t(n) >= t/K - (1 + b(n))`. The working text has an
  argument, and a reader's summary says that it followed it. The
  section above reports, with its argument, that such an n is 1 or
  3 modulo 6, for every `K >= 1`.

- *A linear recurrence forces a periodic orbit.* Put
  `G(z) = (3z + 2^(v_2(z)))/2` on the positive integers; the odd
  part of `G(z)` is the next odd term of the orbit after the odd
  part of z. If the sequence `G^i(n)` satisfies, from some index on,
  one homogeneous linear recurrence with rational coefficients, then
  the orbit of n is periodic from some term on. The source is one
  paragraph of working notes, with no second reader.

- *A statement on blocks of `5 (1 + b(n))` steps.* Let (Block) say
  that every `n >= 1` has at least `K = 1 + b(n)` even terms among
  its first `5K`. The linear floor with `c = 2/5` and `B = 1` gives
  (Block), and (Block) gives the linear floor with `c = 1/30` and
  `B = 1/6`. So (Block) lies between two forms of the linear floor,
  and the source does not get it from the linear floor with a small
  c. The source is working notes and a reader's summary. A second
  reader of a later text found both implications correct: the first
  is the floor at `t = 5K`, and for the second a window of N terms
  is cut into blocks of `5 (1 + b)` terms from their own first
  terms, of total length s, so that `N < 6s + 5 (1 + b(n))` and
  `s <= 5 E_N(n)`.
  [[research/g2_divergence/growth_ceiling_l984/floor_by_constant|Another page reports that the linear floor with `c = 2/5` gives the whole conjecture, so the upper of the two forms contains it]].

- *Least starts of three sparse words.* As reported, and not
  recomputed: a start of 53 bits has exactly five even terms among
  its first 80; the least start over the words of 96 letters with
  exactly five even letters has 72 bits; and the least start over
  the words of 120 letters with four even letters in each half has
  84 bits. The reader of the summary checked the three orbits and
  not that the starts are least.
  [[research/g2_divergence/growth_ceiling_l984/_index|The folder's main page has a table of least starts at other lengths, computed there]].

## What these reports do not give

- **Not the linear floor, and no bound on any orbit below `2^1000`
  steps.** The bounds of the first three sections count gaps, by a
  logarithm or its square.
- **Not the gap floor.** One marked gap gives `L/(100 log2 L)` in the
  unfiled report above and `0.002917 L / log2 L` at `N >= 2^2000` on
  [[theory/g2_divergence/L13600_complete_bivariate_mg1_and_hybrid_bisection/_index|L13600 (tier 0)]].
  An elementary multi-gap floor for `k >= 1` marked gaps appears on
  [[theory/g2_divergence/L13599_elementary_multi_gap_even_step_floor/_index|L13599 (tier 0)]],
  while
  [[theory/g2_divergence/L13601_multi_gap_octave_cascade_and_trivariate_obstructions/_index|L13601 (tier 0)]]
  records both the multi-gap octave cascade and the trivariate
  obstructions to naive two-marked-gap (`MG_2`) extensions.
  [[research/g2_divergence/growth_ceiling_l984/two_long_gaps|Another page reports what a floor asked only of the windows with two long gaps would give]].
- **No bound for the circuits of every cycle beyond the order
  `log K`.** The bound `(log2 K)^2/3700` asks that at most
  `(log2 K)/10` gaps hold almost all the even elements.
- **No derivation of the first and the fourth section.** They are
  reports as read. The fourth is unchecked.
