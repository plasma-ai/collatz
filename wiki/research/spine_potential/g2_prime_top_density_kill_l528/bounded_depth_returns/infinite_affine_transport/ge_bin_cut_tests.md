---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin_cut_tests
title: Three tests that a cut of the two block pairs passes when it is not disjoint
desc: |
  Reports on the block pairs of L9960 and GE_bin. If a cut j is not
  disjoint, a positive start below Q^j follows 2j blocks, and three
  computable counts are then large: residues whose continued
  fractions have a convergent from below before a large digit, a cube
  of sums in a set of integers, and periods at which a set has small
  gaps on a circle. A second reader judged that each implication
  stands. No upper bound for the counts is known.
tags: []
sources: []
created: 2026-12-04T06:29:39Z
updated: 2026-12-07T09:15:13Z
---

# Three tests that a cut of the two block pairs passes when it is not disjoint

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|..]]

***

**This page reports three conditions that hold at every large cut j
of the two block pairs that is not disjoint; each says that a
computable count is large. A second reader judged that the three
implications stand. No upper bound for any of the counts is known,
so no cut is shown disjoint here.**

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|The page on GE_bin defines a disjoint cut, poses the open statement that each pair has infinitely many, and reports a first count that a cut which is not disjoint forces]].
The two exclusions behind it are
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960 (open): no positive integer has its parity word in `{110, 101}^infinity`]]
and
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400 (open), the exclusion GE_bin: none in `{1101110, 1110110}^infinity`]].

**Standing of what is here.** Each of the three tests is a report: a
statement and its argument, taken from working notes and restated in
the notation of the page on GE_bin. A second reader, who did not
write the notes, judged that each implication stands; the last
section says what that reader checked. The arguments were derived
again for this page. That is one reading and not a review. Nothing
here has a tier, and no record is filed. The earlier programs of the
second reader are not in the repository; the extended C census programs
of the final section live in `evidence/util/`.

## Setting

| | Pair of L9960 | Pair of GE_bin |
|---|---|---|
| Blocks of the digits 0 and 1 | `110`, `101` | `1110110`, `1101110` |
| Map of the block of the digit e | `x -> (9x + 5 + 2e)/8` | `x -> (243x + 251 + 36e)/128` |
| Guard, x modulo Q, for the digits 0 and 1 | 3, 1 | 39, 91 |
| `p, Q, q, gamma` | 9, 8, 3, 1 | 243, 128, 7, 9 |
| `y(x)` | `(x + 5)/2` | `(115x + 251)/4` |
| `delta = gamma (p - Q)` | 1 | 1035 |
| `g = gcd(p, delta)` | 1 | 9 |

Here `Q = 2^q` and `r = p/Q`. For the second pair the digit 1 is the
block `M_0` of the page on GE_bin and the digit 0 is `M_1`. A block
applies at x only when x has its guard modulo Q, and a positive
integer **follows** k blocks when the guard holds at the start of
each. At a guarded start `y(x)` is an integer. If the end `x'` of a
block is again a guarded start then, by substituting the map of the
block,

    Q y(x') = p y(x) + delta e,
    r y(x) <= y(x'),        y(x') + gamma <= r (y(x) + gamma).

**A small start.** Let j be a cut that is not disjoint. By the page
on GE_bin a positive integer `x_0 < Q^j` follows 2j blocks. Write
`x_0, ..., x_(2j-1)` for the starts of these blocks, `e_i` for their
digits and `y_i = y(x_i)`. Then the `y_i`, `0 <= i <= 2j - 1`, are
integers, and

    gamma < y_0 <= U,        y_i < y_(i+1),        y_i + gamma <= r^i (U + gamma),

where `U = y(Q^j - 1)`, which is `(8^j + 4)/2` or
`(115 * 128^j + 136)/4`, and `U + gamma <= 32 Q^j`. The end of the
last block is not used, because y need not be an integer there: the
block `110` takes 3 to 4, and `y(4) = 9/2`.

**Residues of windows.** For `n >= 1` put `M = Q^n`, and let `w_i`,
`0 <= i < n`, be the least residue of `-delta Q^i p^(-i-1)` modulo
M, as in the count on the page on GE_bin. For a binary word E of
length n let `R(E)` be the least residue of `sum E_i w_i` modulo M.

- `w_i` is `Q^i` times an odd number. So two words that first differ
  at the place i have residues that differ modulo `Q^(i+1)`, and
  different words have different residues. A word whose first one is
  at the place l has `v_2(R(E)) = q l`, and the word of zeros has
  `R(E) = 0`.
- On the path of a small start, iterating the relation n times from
  `y_t` gives
  `Q^n y_(t+n) = p^n y_t + delta sum over i < n of e_(t+i) p^(n-1-i) Q^i`
  whenever `t + n <= 2j - 1`. So the window
  `E = (e_t, ..., e_(t+n-1))` has `R(E) = y_t` modulo M, and
  `R(E) = y_t` when `y_t < M`.

Each test uses only this: the windows of one small start have its
own values `y_t` as residues, and these are positive integers that
are small against M and grow at least by the ratio r. The letters
n, T, L, H, M and the sets are chosen again in each test.

## First test: convergents from below, before a large digit

For `j >= 16` put

    n = floor(15j/8),    T = floor(j/16),    L = floor(j/8),    M = Q^n,
    d_a = p^a Q^(L-a)/g,
    H = ceil(r^T (U + gamma)),    B_j = floor(M/(2 D_max^2 H)).

A **split** is an integer a with `j/32 <= a <= 3j/32` and
`1 <= a < L`. `N_a` is the number of splits, and `D_min` and `D_max`
are the least and the largest `d_a` over the splits. For a binary
word S of length n put `z_S = R(S)/M`, and write its continued
fraction with last digit at least 2. `F_j` is the number of words S
for which some convergent `A/d` of `z_S`, other than the last, has

    0 < A/d < z_S,    D_min <= d <= D_max,    and the next digit is at least B_j.

Every integer d of the interval is allowed.

**Statement.** Let `j >= 16`. If the cut j is not disjoint, then

    F_j >= W_j = (T + 1) N_a 2^(L-2).

`W_j` is `j^2 2^L/1024` to first order. So `F_j < W_j` makes j a
disjoint cut.

**Argument.** *Sizes.* `T + n <= 2j - 1` and `L <= n`. The `d_a`
grow by the factor r with a, so `D_max <= Q^(j/8) r^(3j/32)`, and
with `U + gamma <= 32 Q^j`

    4 D_max^2 H/M <= 2^(8+q) Q^(-5j/8) r^(j/4) < 1.

*The windows.* For `0 <= t <= T` let E be the window of length n at
t. Then `R(E) = y_t`, because `y_t + gamma <= H < M`.

*The words.* Fix t, a split a, and `b = L - a`. Change E at the
place `a - 1`, at the place `n - b`, and at any set of the other
`L - 2` places among the first a and the last b. Call the result S,
and put `eta_i = S_i - E_i`. There are `W_j` choices of t, a and the
set.

*A fraction below `z_S`.* A weight can be written in two ways. The
number `c_i = (p^(i+1) w_i + delta Q^i)/M` is an integer, with
`v_3(c_i) = v_3(delta) = v_3(g)`, which is less than `v_3(p)`, and

    w_i/M = c_i/p^(i+1) - delta Q^i/(M p^(i+1)).

And `w_i/M = o_i/Q^(n-i)` with `o_i` odd. Use the first for `i < a`
and the second for `i >= n - b`. Modulo 1,

    z_S = A/d_a + h/M,
    A/d_a = sum over i < a of eta_i c_i/p^(i+1) + sum over i >= n - b of eta_i o_i/Q^(n-i),
    h = y_t - delta sum over i < a of eta_i Q^i/p^(i+1).

Over the denominator `p^a` the first sum has a numerator whose term
`i = a - 1` has the 3-adic valuation `v_3(g)`, and whose other terms
have a larger one. So its denominator in lowest terms is `p^a/g`.
Over `Q^b` the second sum has an odd numerator, by its term
`i = n - b`. The two denominators are coprime, so the sum has the
denominator `d_a` in lowest terms; take `1 <= A < d_a`. The
correction in h is at most `gamma (1 - r^(-a))` in absolute value,
so `0 < y_t - gamma <= h <= y_t + gamma <= H`. Since
`A/d_a <= 1 - 1/d_a` and `H/M <= 1/(4 D_max^2)`, the equality
`z_S = A/d_a + h/M` holds between real numbers.

*The words are different.* Let S come from `(t, a, eta)` and from
`(t', a', eta')`. Both fractions lie below `z_S` at a distance less
than `1/D_max^2`, and two different fractions with denominators at
most `D_max` are at least that far apart. So they are one fraction,
and `v_3` of its denominator gives `a = a'`. The windows E and E'
agree with S, and so with each other, outside the first a and the
last b places. Put `zeta = E' - E`. The equality of the fractions
says that the two sums above, with zeta for eta, add to an integer.
One has a power of 3 as denominator and the other a power of 2, so
each is an integer. The last place `i < a` with `zeta_i` not 0
would leave a multiple of 3 in the denominator, and the first place
`i >= n - b` an even denominator. So `E = E'`. Then
`y_t = R(E) = y_t'`, so `t = t'` because the `y_i` increase, and
`eta = eta'`. The `W_j` words are different, and so are their
residues.

*The convergent.* `0 < z_S - A/d_a <= H/M < 1/(2 d_a^2)`.
[[../library/khinchin_continued_fractions/theorem_19|Legendre's criterion, Theorem 19 of Khinchin's book, makes a fraction in lowest terms that is this close to a number one of its convergents; the library has the statement, read on the page, and not a verified proof]].
It is not the last convergent, which is `z_S`. Let `d'` be the
denominator of the convergent before it and `alpha` the complete
quotient after it, so that the next digit is `floor(alpha)`. By the
determinant identity, Theorem 2 of the same book,
`1/(d_a^2 (z_S - A/d_a)) = alpha + d'/d_a < floor(alpha) + 2`. So
the next digit is more than `M/(D_max^2 H) - 2`, which is at least
`M/(2 D_max^2 H)` because `M >= 4 D_max^2 H`.

## Second test: a cube of sums in a set of integers

For the pair of L9960 put `k = 6` and `T = 6 floor(j/24)`; for the
pair of GE_bin put `k = 2` and `T = 2 floor(j/4)`. Then

    m = 1 + T/k,    n = 2j - T - 1,    M = Q^n,    rho = r^k,
    H = ceil((2 + 4 rho/(rho - 1)) r^T (U + gamma)).

`rho` is `531441/262144` or `59049/16384`, above 2 in both cases.

**The set.** Take every binary word of length `n + T`. Let `X_i`,
`0 <= i < m`, be the residue R of its window of length n at the
place `i k`. Skip the word if every `X_i` is 0. Otherwise let `X_*`
be the first `X_i` of least 2-adic valuation, and for every c in
`{0, 1}^m` take the least residue modulo M of

    2 X_* + 4 sum over i < m of c_i X_i.

`V_j` is the set of the integers so obtained that lie in `[1, H]`.
For a finite set V of integers let `b_V(u)` be the number of pairs
`(v, w)` of elements of V with `v - w = u`, and

    E(V) = sum over u != 0 of b_V(u) (b_V(u) - 1).

**Statement.** Let `m >= 2` and `2H < M`; both hold for `j >= 24`.
If the cut j is not disjoint, then `V_j` contains the `2^m`
different integers `2 y_* + 4 sum over i < m of c_i y_(ik)`, c in
`{0, 1}^m`, where `y_*` is the first of the `y_(ik)` of least 2-adic
valuation, and

    E(V_j) >= 6^m - 2 * 4^m + 2^m.

So `E(V_j) < 6^m - 2 * 4^m + 2^m` makes j a disjoint cut. Here m is
`1 + floor(j/24)` or `1 + floor(j/4)`. Whether or not the cut is
disjoint, every element of `V_j` has a 2-adic valuation that is 1
modulo q, so none is a residue `R(E)` or minus one modulo M.

**Argument.** *Valuations.* A nonzero `X_i` has the valuation `q l`
with `l <= n - 1`. So `2 X_*` has the valuation `q l + 1`, the other
terms have at least `q l + 2`, and `q l + 1 < q n`: the residue
modulo M keeps the valuation `q l + 1`.

*The windows of the small start.* The last window ends at
`T + n = 2j - 1`, so the word `(e_0, ..., e_(n+T-1))` has
`X_i = y_(ik)` modulo M. The samples grow: `y_((i+1)k) >= rho y_(ik)`.
So `sum over i < m of y_(ik) < y_T rho/(rho - 1)`, and every sum
`2 y_* + 4 sum c_i y_(ik)` is at most
`(2 + 4 rho/(rho - 1)) r^T (U + gamma) <= H < M`. Hence
`X_i = y_(ik)`, and the `2^m` sums are in `V_j` as they stand.

*They are different.* Since `rho > 2`, each sample exceeds the sum
of the earlier ones: `sum over h >= 1 of rho^(-h) = 1/(rho - 1) < 1`.
So the largest place at which two c differ decides which sum is
larger.

*The count.* For one coordinate there are six ordered quadruples of
bits with `c + c' = c'' + c'''`, by the numbers 1, 2, 1 of ways to
write 0, 1, 2 as a sum of two bits. So there are `6^m` quadruples of
vertices with `v + v' = v'' + v'''`, all different because the
vertices are. Written as `v - v''' = v'' - v'`, those with
difference 0 number `4^m`, those with the same pair on both sides
`4^m`, and those of both kinds `2^m`. The rest are counted by
`E(V_j)`, and further elements of `V_j` remove none.

**A Fourier form.** Since `2H < M`, sums of two elements of `V_j`
are equal modulo M only when they are equal. So with
`f(l) = sum over v in V_j of exp(2 pi i l v/M)`,

    E(V_j) = (1/M) sum over 0 <= l < M of |f(l)|^4 - 2 |V_j|^2 + |V_j|.

## Third test: small gaps on J + 1 circles

Put

    a_0 = floor(j/4),    J = floor(j/64),
    T = floor(j/128) for the pair of L9960,    T = floor(j/40) for the pair of GE_bin,
    n = 2j - 1 - a_0 - J - T,    M = Q^n,
    Y_max = ceil(r^(a_0+J+T) (U + gamma)),
    C = 2 + 4 (p - 1) r/(r - 1),    H = ceil(C Y_max).

C is 290 or `2047.42...`

**The set.** Take every binary word of length `n + T`. Let `X_t`,
`0 <= t <= T`, be the residue R of its window of length n at the
place t. Skip the word if every `X_t` is 0, let `X_*` be the first
`X_t` of least 2-adic valuation, and for every c in
`{0, ..., p - 1}^(T+1)` take the least residue modulo M of
`2 X_* + 4 sum over t <= T of c_t X_t`. V is the set of the
integers so obtained that lie in `[1, H]`.

**The test at an integer Y.** Put `P = 4 p Y` and `N_0 = p^(T+1)`.
Take the distinct residues of V modulo P in their order on the
circle of length P, and let `g_1, ..., g_K` be the K gaps between
neighbours, the gap from the last back to the first among them. Y
**passes** when V is not empty and

    K >= N_0,
    p^T max g_i <= 4Y + 4 p^T (p - 1) gamma T,
    p^(2T) sum g_i^3 <= 16 P (Y^2 + p^(2T) (p^2 - 1) gamma^2 T).

**Statement.** For every large j, and `j >= 384` is enough: if the
cut j is not disjoint, at least `J + 1` integers Y with
`r^(a_0+T) <= Y <= Y_max` pass, all on the one set V. They are the
`y_(a+T)` with `a_0 <= a <= a_0 + J`. So if at most J integers of
that range pass, j is a disjoint cut.

**Argument.** *One delay.* Fix a with `a_0 <= a <= a_0 + J`, and put
`v_t = y_(a+t)` for `0 <= t <= T` and `Y = v_T`. The last window
ends at `a + T + n <= 2j - 1`. The `J + 1` values of Y are
different and lie in the range. Since `sum over t <= T of v_t` is
at most `Y r/(r - 1)`, every `2 v_* + 4 sum c_t v_t` is at most
`C Y <= H`, and `H < M`: with `C < 2048`,
`H/M <= 2^(18+q) Q^(-j) p^(a_0+J+T) < 1`. So `X_t = v_t`, and V
contains the `p^(T+1)` integers `B + 4 sum c_t v_t` with
`B = 2 v_*`.

*A grid.* Going back from Y,

    v_t = b_t Y/p^T - eps_t,    b_t = p^t Q^(T-t),
    eps_t = (delta/p) sum over t <= i < T of e_(a+i) (Q/p)^(i-t),

and `0 <= eps_t <= gamma (1 - r^(t-T))`, with `eps_T = 0`. So the
point of c is `B + G u(c) - D(c)` with

    G = 4Y/p^T,    u(c) = sum over t <= T of c_t b_t,    D(c) = 4 sum over t < T of c_t eps_t,

and `0 <= D(c) <= 4 (p - 1) gamma T`. The integers `u(c)` take every
class modulo `N_0` once: if c and c' first differ at the place i,
then `u(c) - u(c')` is `p^i` times a number that is
`(c_i - c'_i) Q^(T-i)` modulo p, and that is not 0 modulo p because
`0 < |c_i - c'_i| < p` and Q is prime to p. Since `N_0 G = P`, the
points `B + G u(c)` are an evenly spaced grid on the circle, with
`N_0` points and the spacing G. Each point of V found above is a
grid point moved back by `D(c)`.

*The largest gap.* An open arc longer than `G + 4 (p - 1) gamma T`
holds a grid point after its first `4 (p - 1) gamma T`, and so holds
the point of V that belongs to it. So no gap is longer.

*The number of points.* When `G > 4 (p - 1) gamma T` the points of
different c lie in disjoint arcs, so they are different modulo P and
`K >= N_0`. This is where j must be large. `a_0 >= 32 T` and
`9^32 > 4 * 8^33` for the first pair, `a_0 >= 10 T` and
`243^10 > 4 * 128^11` for the second, so
`Y/p^T >= r^(a_0)/Q^T > 4^T`; and `4^T > (p - 1) gamma T` once
`T >= 3` for the first pair and `T >= 7` for the second, which
`j >= 384` gives.

*The cubes.* Let c be uniform, so that the `c_t` are independent and
uniform on `{0, ..., p - 1}`, and let `D_0` be the mean of `D(c)`.
The arcs of length G centred at the points `B + G u(c) - D_0` tile
the circle, and a point at the offset s in the arc of c is at
distance at most `|s + D(c) - D_0|` from V. So the mean over the
circle of the squared distance to V is at most `G^2/12 + Var D`,
with

    12 Var D = 16 (p^2 - 1) sum over t < T of eps_t^2 <= 16 (p^2 - 1) gamma^2 T.

A gap g contributes `g^3/12` to the integral of that squared
distance. So `sum g_i^3 <= P (G^2 + 12 Var D)`, which is the third
inequality. The two bounds on the gaps hold without `G` being
large, and more points in V only split gaps.

**A Fourier form.** Give each of the `N_0` points of one delay the
mass `1/N_0`. For every integer h that `N_0` does not divide, the
sum of `exp(2 pi i h x/P)` over this measure is at most
`(2 pi |h| gamma/(p Y)) sqrt((p^2 - 1) T/12)` in absolute value: the
sum over the grid moved by `D_0` is 0, the difference is at most
`(2 pi |h|/P)` times the mean of `|D(c) - D_0|`, and that mean is
at most the square root of `Var D`.

## What the tests give, and what they do not

- **A sufficient condition for each pair.** If one of `F_j < W_j`,
  `E(V_j) < 6^m - 2 * 4^m + 2^m`, or "at most J integers pass" holds
  at infinitely many j, the pair has infinitely many disjoint cuts.
  By the page on GE_bin that excludes its infinite positive paths.
  The sets of j may differ between the pairs and between the tests.
- **No upper bound.** Nothing is known on `F_j`, on `E(V_j)` or on
  the number of integers that pass, at any large j. The open
  statement on disjoint cuts, L9960 and L9400 stand as they were.
- **No converse.** A count above its threshold does not make a
  collision. For the pair of GE_bin at `j = 8` the second reader
  found `E(V_j) = 432`, above the threshold 96, at a cut that is
  disjoint. For the pair of L9960, with shortened parameters at
  `j = 8`, two integers pass the gap test although the start
  11090041 follows only 14 of the 16 blocks.
- **Positive integers below `Q^j` only.** The arguments use that the
  `y_t` are positive integers, small against M, that grow. The
  second reader followed this on controls. For `3x - 1` and
  `3x - 3` in place of `3x + 1`, the integers 5 and 7, and 15 and
  21, repeat the blocks `110` and `101` for ever, and the
  coordinate in the place of y is 0 or negative there. Without the
  bound `x_0 < Q^j` a positive integer follows any number of blocks:
  `2 * 8^N - 5` follows N blocks `110`, with `y_i = 9^i 8^(N-i)`,
  and a window of zeros has the residue 0. Nothing here is a
  statement on rational followers.

## What the second reader checked, and what was computed again

The second reader derived the block maps and the passage from a cut
that is not disjoint to a small start, followed each step of the
three arguments, and gave `j >= 384` as enough for all three. It
checked the parameters at every `j <= 513` and at four larger j,
and the step on convergents on 2,564 fractions below rationals of
denominator at most 96. With programs of its own it found:

- both pairs have disjoint cuts at every `j <= 19`, and
  `F_j = 0 < W_j = 2` at `j = 16, 20, 22`;
- for the pair of L9960 at `j = 24`, where `m = 2` and `n = 41`,
  `V_j` has one element, so `E(V_j) = 0 < 8`; for the pair of
  GE_bin, `V_j` has 4, 167, 5, 0 and 0 elements at
  `j = 6, 8, 9, 10, 11`;
- a start of 2,998 bits for the first pair and one of 7,093 bits for
  the second, each following exactly 1,024 blocks. They lie below
  `Q^j` for `j = 1000` and `j = 1014`, so neither follows 2j
  blocks. With `(n, T, L) = (1020, 3, 6)` and
  `(1022, 1, 3)` and every split `1 <= a < L`, the first argument
  gives 320 and 8 different residues, with least next digits
  35,692,489 and 113,789 against the bounds 3,628,583 and 935. Cubes
  on four samples have 16 vertices and `E = 800`, the threshold;
- on those two starts, four delays for the first pair and three for
  the second pass on one set of 26,195 and of 176,904 points. On two
  other starts, 15706889 with `T = 5` and 2098074715 with `T = 2`,
  all `9^6` and all `243^3` points are different modulo P, with
  largest gaps 968 and 14,728,044;
- a case where `G` is small: on the path 9, 11, 13 of the first
  pair, where y is 7, 8, 9, the 729 choices of c give 81 points, with
  every gap 4, and both bounds on the gaps hold.

It found no large cut that is not disjoint on which to run the
three tests together.

*Computed again for this page.* Every `j <= 20` is a disjoint cut
for the first pair and every `j <= 16` for the second. The sizes
that the three arguments need hold, in exact integers, at every j
from 384 to 1100. The start 536851814423326955, below `8^20`,
follows 29 blocks of the first pair. With `(n, T, L) = (27, 1, 3)`,
both splits, and H taken from its own `y_0`, the first argument
gives 8 different residues; each equality `z_S = A/d_a + h/M` holds
exactly, each fraction is a convergent that is not the last, and the
least next digit is 18, where the bound `M/(d_a^2 H) - 2` asks for
at least 18. With two samples at the
places 0 and 6 and `n = 22` the four sums are different, lie in
`[1, H]`, and have `E = 8`, the threshold. For 15706889 and `T = 5`
the 531,441 points are different, the largest gap is 968 and the sum
of the cubes of the gaps is 468,284,452,452,288, as the second
reader found; and the path 9, 11, 13 gives 81 points, every gap
being 4. For 2098074715 and `T = 1` the 59,049 points are
different. No large instance was built, and the counts `F_j` and
`E(V_j)` were not computed.

## First-moment scaling and extended C meet-in-the-middle census

Exact standalone C programs in
[`evidence/util/ge_bin_census.c`](evidence/util/ge_bin_census.c),
[`evidence/util/ge_bin_mitm.c`](evidence/util/ge_bin_mitm.c), and
[`evidence/util/ge_bin_fj_mitm.c`](evidence/util/ge_bin_fj_mitm.c)
extend the finite disjoint-cut, Test 2, and Test 1 censuses substantially
beyond the ranges above, matching all earlier counts bit-for-bit.

### First-moment pseudorandom scaling

Under the model where the residues `R(E) mod Q^n` of binary words are
equidistributed in `[0, M)`:

- **Test 1 (`F_j`).** There are `2^n` words with `n = floor(15 j / 8)`,
  and the target union over denominators `d in [D_min, D_max]` has total
  measure `Theta(j D_max^2 H / M) = Theta(j Q^(-7j/8) p^(j/4))`, giving
  `(1/j) log_2 E[F_j] -> 15/8 - (7/8) q + (1/4) log_2 p`:
  - For `L9960` (`q = 3`, `p = 9`): `+0.0424812503...`, leaving an
    exponential power saving of `2^(-0.0825187496... j)` below the
    threshold `W_j = Theta(j^2 2^(0.125 j))`.
  - For `GE_bin` (`q = 7`, `p = 243`): `-2.2687968740...`, so
    `E[F_j] -> 0` exponentially.
- **Test 2 (`|V_j|` and `E(V_j)`).** There are `2^(2j - 1) 2^m`
  word-cube pairs `(E, c)`, each landing in `[1, H]` with probability
  `H / M = Theta(p^T Q^(1 - j))`, giving
  `(1/j) log_2 E[|V_j|] -> (2 - q) + m/j + (T/j) log_2 p`:
  - For `L9960`: `-1 + 1/24 + (1/2) log_2 3 = -0.1658520829...`
    (`E[|V_j|] -> 0` exponentially).
  - For `GE_bin`: `-5 + 1/4 + (5/2) log_2 3 = -0.7875937481...`
    (`E[|V_j|] -> 0` exponentially, decaying by a factor
    `2^(3.1503...) = 8.878...` across each `+4` step between periodic
    `T`-jump peaks).

Both expectations predict `V_j` itself to be empty at large `j` (apart
from decaying transient spikes when `T` jumps at multiples of `4` for
`GE_bin` or `24` for `L9960`), matching the exact counts below. Proving
these upper bounds unconditionally remains open (it is equivalent to
bounding the intersection of the sparse 2-adic Cantor set
`{R(E) mod Q^n}` with short intervals `[1, H]`).

### Extended DFS disjoint-cut census (`ge_bin_census.c`)

Exhaustive zero-RAM DFS over all `2^j` guarded starts in `[1, Q^j)`
verifies zero collisions at every cut tested:

- **`L9960` (`{110, 101}`):** every cut `16 <= j <= 30` is disjoint
  (0 collisions; combined with `j <= 20` above, all `1 <= j <= 30` are
  disjoint; at `j = 30`, `2^30 = 1,073,741,824` leaves give maximum
  extra blocks `14` against the collision threshold `30`).
- **`GE_bin` / `L9400` (`{1110110, 1101110}`):** every cut
  `14 <= j <= 28` is disjoint in exact 256-bit arithmetic (0 collisions;
  combined with `j <= 16` above, all `1 <= j <= 28` are disjoint; at
  `j = 28`, `2^28 = 268,435,456` leaves give maximum extra blocks `4`
  against the collision threshold `28`).

### Extended Test 2 (`|V_j|` and `E(V_j)`) MITM census (`ge_bin_mitm.c`)

Exact 256-bit radix-bucketed meet-in-the-middle computation reproduces
all six earlier values and covers `GE_bin` through `j = 20` and `L9960`
through `j = 26` (up to `2^51` words):

| Pair | `j` | `m` | `T` | `n` | `N = n + T` | `|V_j|` | `E(V_j)` | Threshold `6^m - 2 * 4^m + 2^m` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `GE_bin` | 6 | 2 | 2 | 9 | 11 | 4 | 0 | 8 |
| `GE_bin` | 8 | 3 | 4 | 11 | 15 | 167 | 432 | 96 |
| `GE_bin` | 9 | 3 | 4 | 13 | 17 | 5 | 0 | 96 |
| `GE_bin` | 10 | 3 | 4 | 15 | 19 | 0 | 0 | 96 |
| `GE_bin` | 11 | 3 | 4 | 17 | 21 | 0 | 0 | 96 |
| `GE_bin` | 12 | 4 | 6 | 17 | 23 | 14 | 0 | 800 |
| `GE_bin` | 13 | 4 | 6 | 19 | 25 | 1 | 0 | 800 |
| `GE_bin` | 14 | 4 | 6 | 21 | 27 | 0 | 0 | 800 |
| `GE_bin` | 15 | 4 | 6 | 23 | 29 | 0 | 0 | 800 |
| `GE_bin` | 16 | 5 | 8 | 23 | 31 | 1 | 0 | 5,760 |
| `GE_bin` | 17 | 5 | 8 | 25 | 33 | 0 | 0 | 5,760 |
| `GE_bin` | 18 | 5 | 8 | 27 | 35 | 0 | 0 | 5,760 |
| `GE_bin` | 19 | 5 | 8 | 29 | 37 | 0 | 0 | 5,760 |
| `GE_bin` | 20 | 6 | 10 | 29 | 39 | 0 | 0 | 38,528 |
| `L9960` | 24 | 2 | 6 | 41 | 47 | 1 | 0 | 8 |
| `L9960` | 25 | 2 | 6 | 43 | 49 | 0 | 0 | 8 |
| `L9960` | 26 | 2 | 6 | 45 | 51 | 3 | 0 | 8 |

At the `GE_bin` `T`-jump peaks, `|V_8| = 167 -> |V_12| = 14 -> |V_16| = 1 -> |V_20| = 0`,
and `E(V_j) = 0` at every `9 <= j <= 20`.

### Extended Test 1 (`F_j`) MITM census (`ge_bin_fj_mitm.c`)

Exact 320-bit radix-bucketed meet-in-the-middle computation with exact
Euclidean continued-fraction verification gives `F_j = 0 < W_j` across:

- **`L9960` (`16 <= j <= 23`, `d = 72`, `W_j = 2`):** `F_j = 0` for all
  `j in {16, ..., 23}`.
- **`L9960` (`j = 24`, `n = 45`, `L = 3`, `d in [576, 648]`, `W_24 = 8`):**
  `F_24 = 0 < 8`.
- **`GE_bin` (`16 <= j <= 23`, `d = 3456`, `W_j = 2`):** `F_j = 0` for
  all `j in {16, ..., 23}`.

### Unconditional aperiodic exclusions bypassing finite cuts

For specific structured aperiodic families on `L9960` and `L9400`,
[[theory/g2_divergence/L13593_unified_quadratic_two_block_exclusions/_index|L13593 (tier 0)]]
and
[[theory/g2_divergence/L13594_two_block_single_run_and_double_run_exclusions/_index|L13594 (tier 0)]]
establish unconditional irrationality and explicit linear-in-precision
height floors (for quadratic progressions, positive-entropy single-run
families, and generalized double-run families) without requiring an
infinite sequence of disjoint cuts. The full open exclusions `L9960` and
`L9400` over arbitrary aperiodic codes remain open.
