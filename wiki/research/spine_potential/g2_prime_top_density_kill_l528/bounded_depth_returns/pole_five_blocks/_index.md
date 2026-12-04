---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pole_five_blocks
title: Blocks at the pole -5 and rational followers of block classes
desc: |
  Reports on positive integers that follow the blocks (110)^r 10 at
  depth at most 2. The proved bound on their length grows exponentially
  with the number of blocks. The page gives two conditional routes to
  polynomial growth, the uniform forms that the reports refute, three
  closed sub-routes, and the rational followers that a floor for
  rationals must allow, here and on the two-block classes. No orbit is
  excluded.
tags: []
sources: []
created: 2026-12-04T02:03:47Z
updated: 2026-12-04T03:19:38Z
---

# Blocks at the pole -5 and rational followers of block classes

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/_index|..]]

***

**This page collects reports on one question: how the length of a
stretch of blocks `(110)^r 10` can grow with the number of blocks, when
one positive integer follows it. It also records rational followers
that any floor for rationals must allow. It excludes no orbit.**

**Standing of what is here.** Each paragraph that opens with "Report"
states a result of a working text that is not in the repository. The
corpus has not derived these results, none has a tier, and each report
says who read it. Short arguments are given in full. Long ones are
given by the steps that carry weight, and the steps left out are named.
The few lines marked "derived here" are short enough to check on the
page.

## The blocks and the question

`T` is the shortcut map: `T(x) = x/2` for even x and `(3x + 1)/2` for
odd x. Put `u = x + 5`.
[[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521's card has the table of the three blocks of an orbit with `v_2(x + 1) <= 2`]]:
the block `110` starts at `u = 0 mod 8` and sends u to `9u/8`; the
block `10` starts at `u = 2 mod 4` and sends u to `(3u + 6)/4`; the
block `0` starts at odd u and sends u to `(u + 5)/2`. The first is the
**free** block and the other two are the **defects**. The cycle
`-5, -7, -10` of T is the point `u = 0`, which repeats the free block
for ever. That is the pole of the title.

Put `W_r = (110)^r 10`. A rational u with odd denominator starts `W_r`
exactly when `v_2(u) = 3r + 1`: the r free blocks need `8^r | u`, and
the defect needs the value after them to be `2 mod 4`. So
`u = 2 * 8^r b` with b odd, the block ends at `3 (9^r b + 1)/2`, and
its map is

    u  ->  (3/4) (9/8)^r u + 3/2.

A positive integer x **follows** `W_(r_1) ... W_(r_m)` when its parity
word begins with these m blocks. Write `u_0 = x + 5`,
`f = r_1 + ... + r_m` and `V = 3f + 2m`, the number of steps.
Consecutive starts `2 * 8^r b` and `2 * 8^(r') b'` satisfy
`4 * 8^(r') b' = 3 (9^r b + 1)`.
[[research/models_computation/guarded_mod8_termination/integer_subcase|The page on the integer subcase has this recurrence for runs of length 5 and 6]].

Every run on this page has `r_i >= 3`, unless a sentence says
otherwise. Each such block multiplies a positive u by more than
`2187/2048`. So a positive integer that followed infinitely many of
them would diverge with `v_2(T^t(x) + 1) <= 2` at every time, and
[[theory/g2_divergence/L873_bounded_depth_sat_face_identification/_index|by L873 (a) an orbit of bounded depth has present-dominated times of bounded depth beyond every time]].
It would be one of the orbits that
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]]
excludes. The classes `{W_k, W_(k+1)}` are part of this, and
[[theory/models_computation/guarded_mod8/L1206_two_block_positive_integrality/_index|the case `k = 5` is L1206, which is open]].

**The question.** Are there constants `C`, `C'` and `D` with

    V <= C m^D log2(u_0) + C'                                   (P)

for every positive integer that follows m blocks with all `r_i >= 3`?
With `D < 1` no positive integer follows infinitely many such blocks,
because `V >= 11 m`. The corpus has no proof of (P) for any D.

**What is proved.**

- *A fixed number of defects.*
  [[theory/models_computation/tao_power_rate/L13521_low_depth_stretch_defect_bound/_index|L13521 (tier 0) gives `V <= (1 + eta) log2(u_0) + C(k, eta)` for a stretch with at most k defects]].
  Its constant is not effective and its card gives no bound for its
  growth with k.

- *One run at a time, derived here.* A run of r free blocks from u
  needs `8^r | u`, so `3r + 1 <= log2(u)`. A defect does not raise a
  value `u >= 6`. So across one block `W_r` the logarithm `L = log2(u)`
  grows to at most `L + r log2(9/8) <= lambda L` with
  `lambda = log_8 9 = 1.05664...`, and the block has `3r + 2 <= 2L`
  steps. Summing over m blocks,
  `V <= (2/(lambda - 1)) lambda^m log2(u_0)`. The base must be the
  exact `log_8 9`: the ratio `log2(u')/log2(u)` across one block from
  `u = 2 * 8^r` tends to it, so a rounded base such as 1.0566 is not
  a valid base for this argument.

So the proved bounds are exponential in m. The reports below are about
moving from an exponential to a power of m.

## The bound for a fixed number of defects, cut into pieces

*Report, not derived here; the argument is short and is given in
full.* For every `theta > 1` there is `C_theta` such that every stretch
of blocks `110`, `10`, `0` from a positive integer, with k defects and
V steps, has

    V <= C_theta theta^k (1 + log2(u_0)).

The constant is not effective. A first sketch stated this; the
argument below is a second reader's repair of it, which adds the shift
H that the sketch left out. Nobody has read the repair.

*Argument.* Put `alpha = log2(9/8)/3`. Take `eta = 1/20` and
`lambda = 1.06 > 1 + alpha (1 + eta)`, and an integer `q >= 1` with
`lambda^(1/q) <= theta`. Cut the stretch after every q-th defect. Each
piece has at most q defects, so by L13521 a piece that starts at
`L = log2(u)` has at most `(1 + eta) L + D` steps, with D the largest
of `C(0, eta), ..., C(q, eta)` and 0. A defect does not raise
`u >= 6` and a free block adds `3 alpha` to `log2(u)`, so the piece
ends at `L' <= L + alpha ((1 + eta) L + D) <= lambda L + alpha D`.
With `H >= max(1, alpha D/(lambda - 1))` this is
`L' + H <= lambda (L + H)`. There are at most `k/q + 1` pieces, so the
lengths sum to at most a constant times
`lambda^(k/q) (log2(u_0) + H)`, which is the claim. One or two steps
after the last block add at most 2.

So for the blocks `W_r`, where `k = m`, the base `log_8 9` of the last
section can be replaced by any `theta > 1`, at the cost of an
ineffective constant. It is still exponential in m.

**Two corrections to a sketch of a direct proof.** L13521's card
mentions a proof of its bound taken directly from the finiteness
theorem for sums of S-units, which is not filed. That proof writes a
stretch with k defects as

    2^V u_end = 3^B u_0 + sum over the defects of d_i 2^(a_i) 3^(b_i),

with `d_i = 6` for a block `10` and 5 for a block `0`, `a_i` the number
of steps before defect i, `b_i` the number of odd steps after it and B
the number of odd steps. A second reader corrected two lines of an
earlier sketch of it.

- The sketch said that the common factor of the `k + 2` terms divides
  `30 * 8^(f_0) 9^(f_last)`, with `f_0` and `f_last` the first and
  last runs of free blocks. That is false for `k = 0`: from `u_0 = 56`
  one free block ends at 63, the two terms are both 504, and 7 divides
  504. For `k = 0` no common factor is needed, since `8^f | u_0` gives
  `V = 3f <= log2(u_0)`. For `k >= 1` the reader's text has the common
  factor equal to `8^(f_0) 9^(f_last)` times a divisor of 30.
- The sketch said that the value two steps into a free block is twice
  the value at its end. That holds for x. For u the value before the
  even step of a block `110` is `2 u_end - 5`.

Neither line is used by a filed proof. The proof on L13521's card goes
through a change of variable to a chain of L13511 and uses no common
factor; its table gives `(9u - 20)/4` for the value before the even
step, which is `2 (9u/8) - 5`.
[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_proof|The proof of L4864]]
uses linear forms at the places infinity, 2 and 3 and the divisibility
of `K (x_(j-1) + c_j)` and of its partial sums by powers of 2. It has
no step on a common factor and none on a value inside a block.

## Two conditional routes to polynomial growth

Each route proves (P) from an estimate that is not proved. Both were
judged by a second reader, a second session of the same model family
as their writer, to be correct as written. Neither changes what is proved about
followers.

### A count of integers with small fractional parts

`{y}` is the fractional part of y, in `[0, 1)`. Put `l = log2(9/8)`.
For an integer `B >= 1` put `a_B = ceil(3B/(4l))`,
`z_B = floor(99B/(100l))` and

    F_B(y) = sum over a_B <= j <= z_B of { y (8/9)^j }.

`M_B` is `2^(-B)` times the measure of the real y in
`[2^B, 2^(B+1))` with `F_B(y) <= sqrt(B)`. `N_B` is the number of
integers n in `[2^B, 2^(B+1))` with `F_B(n) <= sqrt(B)` and
`F_B(n^2) <= sqrt(B)`; both sums use the range of j of the level B
of n.

*Report, not derived here.*

- (M) If `M_B <= 2^(-B/4 + B^(1/4)/2)` for all large B, then every
  follower has `V <= C (1 + log2(u_0) + m^4)`.
- (N) If `N_B <= 2^(B^(1/4)/2)` for all large B, then every follower
  has `V <= C (1 + log2(u_0) + m^8)`.

Each conclusion is (P), with `D = 4` or 8. A second reader judged both
implications correct as written and checked each identity below on
orbits with programs of its own. Neither estimate is proved.

*The scaled coordinate.* After i defects multiply u by
`3^(m-i) 4^i`. This is the change of variable of L13521's proof. In
it a free block multiplies by `9/8`, and defect i adds the positive
integer `d_i = 6 * 3^(m-i) 4^(i-1)`, at most `2 * 4^m`. Put
`K = 4^m u_end`, the scaled value at the end, and
`s_i = r_1 + ... + r_i`. For `0 <= n <= f` let `Y_n` be the scaled
integer after the first n free blocks and after every defect with
`s_i <= n`. Carrying `Y_n` to the end gives

    K (8/9)^(f-n) = Y_n + sum over i with s_i > n of d_i (8/9)^(s_i - n).     (1)

*The cost of a multiple.* Let `h >= 1` be an integer. Then `h Y_n` is
an integer and the other terms of (1) are not negative. Since
`{a + b} <= {a} + {b}` and `{t} <= min(1, t)` for `t >= 0`, summing
(1) over n gives

    sum over 1 <= j <= f of { h K (8/9)^j }
        <= sum over i of sum over 1 <= j <= s_i of min(1, h d_i (8/9)^j)
        <= m ((log2(h) + 2m + 1)/l + 9).                                   (2)

The last step bounds the first `log_(9/8)(h d_i)` terms by 1 and the
rest by a geometric series of sum 9. Replacing `h K` by `h K + e`
with `e >= 0` adds at most `9 e (8/9)^a` to the part of the sum with
`j >= a`.

*The size of the end.* At `n = 0`, (1) reads

    K (8/9)^f = 3^m (u_0 + delta),   delta = (3/2) sum over i of (4/3)^i (8/9)^(s_i),     (3)

and `0 < delta < 3072/139`: the terms of delta fall by the factor
`(4/3)(8/9)^(r_i) <= 2048/2187`, and `2187 - 2048 = 139`. This is
where `r_i >= 3` is used.

*Many real numbers from one follower.* Put `b = floor(log2(K))` and
`t = b^(1/4)`. By (3), `l f <= b + 1` and
`b <= l f + m log2(3) + log2(u_0 + 3072/139)`. Three cases give the
bound at once: `m > t/100`, where `b < (100 m)^4`;
`l f <= 200 (m log2(3) + log2(u_0 + 3072/139) + 1)`; and b below a
fixed bound. In the case that is left, `m <= t/100` and
`b <= (201/200) l f`. Take `H = ceil(2^t)` and, for `H <= h < 2H`,
the interval from `h K` to `h K + (h K)^(3/4)`. For large b these H
intervals are disjoint and lie in at most three of the ranges
`[2^B, 2^(B+1))`, and every point y of them has `B = b + t + O(1)`
and `z_B <= f`, because `0.99 * 201/200 < 1`. Write `y = h K + e`.
By (2) and the remark on shifts,

    F_B(y) <= m ((t + 2m + 3)/l + 9) + 9 * 2^(3/4) < sqrt(B),

since the coefficient of `sqrt(b)` in this bound is at most
`1.02/(100 l) < 1`. The intervals have total length at least
`H (H K)^(3/4)` and a third of it lies in one range, so
`M_B >= 2^(-B/4 + B^(1/4) - O(1))` for that B. Under (M) this is
impossible for large b. So one of the three cases holds, and
`V = 3f + 2m` gives the bound with `m^4`.

*The same integers and their squares.* Write `P_L(v)` for the sum of
`{v (8/9)^j}` over `1 <= j <= L`. Taking fractional parts in (1)
before bounding its terms gives, for every integer `h >= 1`,

    P_f(h K) <= sum over i of P_(s_i)(h d_i).                              (4)

Apply (4) with the integer `h^2 K` in place of h, lengthen each sum on
the right to f, and apply (4) again:

    P_f((h K)^2) <= sum over i of P_f(h^2 d_i K)
                 <= sum over i, i' of P_(s_i')(h^2 d_i d_i')
                 <= m^2 ((2 log2(h) + 4m + 2)/l + 9).                      (5)

The bound (5) does not contain `log2(K)`. Now repeat the last
paragraph with the integers `n = h K`, `H <= h < 2H`, and with the
case `m > b^(1/8)/100` in place of `m > t/100`. By (2),
`F_B(n) = O(b^(3/8))`, and by (5),
`F_B(n^2) <= (2/(10^4 l)) sqrt(b) + o(sqrt(b))`. These H integers lie
in at most two ranges, so `N_B >= H/2 >= 2^(B^(1/4) - O(1))` for one
B, which (N) forbids for large b.

*Where the sign enters.* (2) uses that every `d_i` is positive and
(3) that `u_0` is positive. For the map that sends an odd x to
`(3x - 139)/2` the same blocks have `u = x - 695` and the deposits
`-139 d_i`. Its cycle through 3767 follows `W_3` for ever with
`u = 3072`
([[research/models_computation/guarded_mod8_termination/controls|the controls page lists this cycle and its siblings]]).
There (3) is reversed, and (2) fails on one block: from
`u = 2 * 8^r` the left side of (2) at `h = 1` is `r - O(1)`, where
the true map gives at most 48. The bound (5) survives a common change
of sign of the deposits; (2) does not.

*What is known of the two counts.* Unconditionally,

    M_B <= 2^(-B/4 + O(sqrt(B) log(2 + B))),      N_B <= 2^(O(sqrt(B) log(2 + B))).

For the first, put `n_j = floor(y (8/9)^j)` and `e_j = {y (8/9)^j}`.
If `F_B(y) <= sqrt(B)`, at most `20 sqrt(B)` of the `e_j` exceed
`1/20`, and where `e_j` and `e_(j+1)` are both at most `1/20` the
integer `8 n_j - 9 n_(j+1) = 9 e_(j+1) - 8 e_j` is 0. So at most
`40 sqrt(B)` of these integers are not 0, each between -7 and 8,
which leaves `2^(O(sqrt(B) log(2 + B)))` patterns. Two y with one
pattern have `8^(z-a) | n_z - n'_z`, and `n_z < 8^(z-a)` for large
B, so a pattern fixes `n_z` and then `n_a`, which confines y to an
interval of length `(9/8)^a = O(2^(3B/4))`. For the second the same
argument is applied to `y = n^2`; the interval for `n^2` is shorter
than the gap between consecutive squares, so each pattern admits one
n. So each route asks only for a smaller correction: a bound
`M_B <= 2^(-B/4 + O(B^(1/2 - eps)))` gives
`V = O(1 + log2(u_0) + m^(2/eps))`, and
`log2(1 + N_B) = O(B^(1/2 - eps))` gives the exponent `4/eps`.

*Computed by the second reader; the programs are not in the repository
and the figures were not rerun.* `N_1 = 2`, and `N_B = 0` for
`2 <= B <= 1024`. `M_B = 0` for `4 <= B <= 1024`. So the two
estimates hold at every level computed, and the routes need them for
all large B.

### Two limits on estimates of the count

*Report, not derived here. No second reader has read these two
arguments.* Both concern the route (N). Write `X = 2^B` and
`U = (9/8)^(a_B)`, which is about `X^(3/4)`.

**Moduli of stationary integrals lose a power of X.** Cut the range of
j into consecutive pieces of `s = floor(B^(1/3))` values and let T be
the number of pieces. Put `p = 8^s`, `q = 9^s` and
`lambda_i = (p/q)^i/(U q)`. For a set G of pieces that omits h of
them, `h <= C sqrt(B)`, let alpha and gamma be independent copies of
the sum of `(c_i - c'_i) lambda_i` over i in G, with all digits
`c_i`, `c'_i` independent and uniform on `0, ..., q - 1`. Fix a smooth
`chi >= 0` with support in `[1/2, 3]` and `chi >= 1` on `[1, 2.1]`,
and put

    I(A, D) = integral of chi(t) exp(2 pi i (A t^2 + D t)) dt,    A = X^2 alpha,  D = X gamma.

The text states three things. First,
`N_B <= 100 (X^2/U) exp(C sqrt(B))` times the sum of `E I(A, D)` over
the sets G, of which there are `exp(O(sqrt(B) log B))`; the factor
`X^2/U` is about `X^(5/4)`. Second, `E |I(A, D)| = X^(-9/8 + o(1))`
uniformly in G, and the same on the part `A D < 0`,
`|A|/2 <= |D| <= 12 |A|`, where the phase has a stationary point; the
rest contributes `X^(-3/2 + o(1))`. Third, as a consequence, a bound
of each stationary integral by its modulus gives at best
`N_B <= X^(1/8 + o(1))`, and cannot give `2^(B^(1/4)/2)`.

The steps. If n passes both tests, every real x in
`[n, n + U/(100 X)]` has `F_B(x) + F_B(x^2) <= 2 sqrt(B) + O(1)`. Call
a piece good for x when `{x (8/9)^j}` and `{x^2 (8/9)^j}` are at most
`1/20` for all its j; all but `C sqrt(B)` pieces are good. On a good
piece `8 n_j = 9 n_(j+1)`, so q divides the integer part at the start
of the piece and `{lambda_i y} = e_i/q` there. So the characteristic
function `K_G` of alpha, a product over G of squared moduli of digit
averages, has `K_G(x) K_G(x^2) >= exp(-C sqrt(B))`, and integrating
over the disjoint intervals gives the first statement. For the upper
bound, the digit sums take `q^(T-h)` distinct, equally likely values
on a grid, so alpha lies in an interval of length w with probability
at most `q^h (U w + 2 q^(-T))`. Off the stationary part, integration
by parts gives `|I| <= C_N (1 + |A| + |D|)^(-N)`. On it,
`|I| <= C (1 + |A|)^(-1/2)`, `|A| = O(X^(1/4))`, and the range
`y <= |A| < 2y` has probability at most `X^(-3/2 + o(1)) y^2`; the
sum over y is `X^(-3/2 + o(1)) X^(3/8)`. For the lower bound,
`E |I|^2 >= c U/X^2`, from the pairs `(t, t')` with
`|t - t'| <= U/(1000 X^2)`, where both characteristic functions are
at least `1/2`. At least half of this second moment lies in the
stationary part with `|A| > X^(1/4 - eta)`, where
`|I| <= C X^(-1/8 + eta/2)`, so `E |I| >= c X^(-9/8 - eta/2)` for
every `eta > 0`.

The text adds two things that do not change the conclusion. The
signed expectation is small, `0 <= E I(A, D) <= C q^h U/X^2`, but the
factor `q^h` for the omitted pieces leaves this above the
unconditional bound for `N_B`. And averaging the last digits before
taking moduli brings the mean modulus down to `X^(-5/4 + o(1))` for
each G, which bounds `N_B` by `X^(o(1))`, no better than the
unconditional bound.

**Classes of j joined by Hölder's inequality.** Cut the range of j
into consecutive pieces of `ceil(sqrt(B))` values and give piece
number i the class `i mod 32`. `J_c` is the set of j of class c and
`F_c(y)` is the sum of `{y (8/9)^j}` over `J_c`. For every large B
and each of the 32 classes,

    #{ X <= n < 2X :  F_c(n) <= B^(-2)  and  F_c(n^2) <= B^(-2) }  >=  X^(7/10).     (6)

So each class alone is passed by many integers, although it tests a
fixed proportion of the j, spread over the whole range. With
`g(t) = (2 + cos(2 pi t))/3` and `W_c(n)` the product of
`g(n (8/9)^j) g(n^2 (8/9)^j)` over `J_c`, every choice of exponents
`1 <= p_c <= infinity` with `sum 1/p_c = 1` has

    product over c of ||W_c||_(p_c)  >=  X^(7/10) exp(-128 pi/B^2),

the norms taken over the integers of `[X, 2X)`. So an upper bound for
`N_B` that bounds the product of the `W_c` class by class cannot be
below `X^(7/10)`. The integers in (6) may depend on the class. The
count for all classes together is (N), and (6) says nothing on it.

The steps. Fix a class, with pieces starting at `b_1 < ... < b_k`,
`32 ceil(sqrt(B))` apart. Put `Q = 9^s` for `s = ceil(sqrt(B))`,
`lambda_i = (8/9)^(b_i)/Q` and `v = B^(-4)/Q`. If `{y lambda_i}` is
in `[0, v]`, then `{y (8/9)^(b_i + e)} <= B^(-4) (8/9)^e` for
`0 <= e < s`, because `Q (8/9)^e` is an integer; so integers n with
`{n lambda_i}` and `{n^2 lambda_i}` in `[0, v]` for every i pass (6).
Take the trigonometric polynomial
`D(t) = |M^(-1) sum over 0 <= e < M of exp(2 pi i e (t - v/2))|^(2B)`
with `M = ceil(4/v)`. It is at most 1, exceeds `1/2` within
`w = 1/(100 M B)` of `v/2`, is at most `16^(-B)` when `{t}` is
outside `[0, v]`, has frequencies of absolute value at most `B M`, and
its coefficients have absolute sum at most 1. A combination
`alpha = sum h_i lambda_i` of these frequencies, not all 0, has
`X^(-1) <= |alpha| <= X^(-0.74)`, since the first non-zero term
dominates. For such alpha and every real gamma, differencing gives

    | sum over X <= n < 2X of exp(2 pi i (alpha n^2 + gamma n)) |  <=  X^(1 - 0.35).

Expand the product of `D(lambda_i n) D(lambda_i n^2)` over i. The
terms with a non-zero quadratic frequency sum to at most
`X^(-0.35)` in the mean, and the others give the mean of the product
of the `D(lambda_i n)` times `mu^k`, with `mu >= w` the mean of D. A
count of nested intervals gives at least `X w^k/2` integers where
every `D(lambda_i n) > 1/2`. So the mean of the full product is at
least `(w^2/4)^k - X^(-0.35) >= X^(-0.29) - X^(-0.35)`, using
`k s < 1.42 B/32 + s`. Integers that miss one interval contribute at
most `16^(-B)` each, which gives (6). On the integers of (6),
`-log g(t) <= 2 pi {t}` gives `W_c(n) >= exp(-4 pi/B^2)`, and the
bound on the norms follows.

### A box of Fourier coefficients

Put `q = 8/9`, `d = 3 ln(9/8)`, `v_s = (2 + 3s, -1 - 2s)` for
`s = 0, 1, 2`, and `E = {0, v_0, -v_0, v_1, -v_1, v_2, -v_2}`. For
`v = (i, j)` put `l(v) = q^3 2^i 3^j`, so that
`l(v_s) = (4/3) q^(3+s)`. Let `w_1, w_2, ...` be independent and
uniform on E, `g(y) = (3 + cos(2 pi y))/4`, and

    P_N(y) = E product over 0 <= j < N of g( y l(w_1) ... l(w_j) ).

Fix `0 < gamma < 1/4`. A **pinned centre** at N is a positive integer
X with `d N/2 <= ln(X) <= 2 d N`, divisible by
`6^ceil(N^(1 - gamma))`, of the form
`X = 2^(9T + 3c + 1) 3^(6T + 1) k` with `T >= 0`, `0 <= c <= 5` and k
prime to 6, such that, for `r = 6T + c`,

    2^(3r + 2) k = 1 mod 3^6      and      3^(2r + 1) k = -1 mod 2^11.

*Report, not derived here.* Suppose that for some `0 < gamma < 1/4`
and `eta > 0`, with `H = floor(exp(eta N^(2 gamma)))`, every large N
and every pinned centre X at N have integers `|a|, |b| <= sqrt(N)`
and `0 <= h < H` with

    P_N(2^a 3^b X + h) <= H^(-2).                                           (F)

Then every follower has `V <= C (m log2(u_0) + m^(1 + 1/gamma))`,
which is (P) with `D = 1 + 1/gamma > 5`. Unconditionally, for every
integer M, the mean of `P_N(n)` over `M <= n < M + H` is at most
`C H^(-1/250)`. So the minimum over each such interval is at most
`C H^(-1/250)`, and (F) asks for the exponent 2 in place of `1/250`
on one of the intervals attached to each centre.

A second reader judged the implication correct as written. The same
reader showed that the box does not weaken what is asked: with the
constants free, (F) is equivalent, for the same gamma, to
`P_N(X) <= C exp(-c N^(2 gamma))` at every pinned centre.

*The cut.* The last block has at most `1 + log2(u_0) + alpha V_-`
steps, with `V_-` the length of the first `m - 1` blocks and
`alpha = log2(9/8)/3`. So it is enough to bound `V_-`. Let r be the
largest of `r_1, ..., r_(m-1)`, at block number p. If `p = 1`, then
`3r + 1 <= log2(u_0)` gives `V_- <= m (1 + log2(u_0))`. Otherwise
block p has a block before it and a block after it. Write its start
as `2 * 8^r b_p`. The equations with its two neighbours,
`2^(3r' + 2) b' = 3^(2r + 1) b + 3` for consecutive blocks, give
`b_p = 3k` with 3 not dividing k and the two congruences above; the
moduli `3^6` and `2^11` come from the neighbours having runs of
length at least 3. Stop inside block p after `j = 3 floor(r/6)` free
blocks. The value of u there is `X = 2 * 8^(r-j) 9^j b_p`, which has
the displayed form with `T = floor(r/6)`.

*The scale.* Group the free blocks before the cut in threes. A run
`r_i = 3 + 3 n_i + s_i`, `0 <= s_i <= 2`, gives one packet that holds
its defect and its last `3 + s_i` free blocks, and `n_i` packets of
three free blocks. Let N be the number of packets before the cut.
Then `N <= m r/3`, `r <= 6 (N + 1)`, `V_- <= 18 m (N + 1) + 2m`, and
by the sum that gave (3), `|ln(X) - d N| <= ln(u_0 + 23) + m`. If
`N <= 2 (ln(u_0 + 23) + m)/d`, or if `m >= N^gamma`, the bound on V
follows. Otherwise X lies in the range of a pinned centre, and
`r >= 3N/m > 3 N^(1 - gamma)` gives its divisibility by the power of
6. So X is a pinned centre.

*The orbit bounds the product from below.* Fix a and b. Restrict the
expectation to these events. The first T increments sum to
`-(a, b)`, which is `(-3a - 5b) v_0 + (a + 2b) v_1`; the event has
probability at least `exp(-C (m + ln(N + 2)))`. At each packet that
holds a defect the increment is the `v_s` of its run. And in each
string of G packets of three free blocks between two defects, the
partial sums `(A, B)` of the increments return to `(0, 0)` at the end
and keep `A ln(2) + B ln(3) <= 0`; this has probability at least
`c (G + 1)^(-3)`. Read backwards from the cut, the arguments of g
then follow the orbit. Along the first T packets they are integers,
because the powers of 2 and 3 in X pay for the exponents, so those
factors of g are 1. After that an argument is `2^A 3^B (u + R)`,
where u is the value of the orbit at that packet, `2^A 3^B u` is an
integer, `2^A 3^B <= 1`, and `R >= 0` is what the omitted
translations of the defects have added; the sum of the R is at most
`2m/(1 - 2048/2187)`. Since `-ln g(y) <= pi^2 ||y||`, with `||y||`
the distance from y to the nearest integer,

    -ln P_N(2^a 3^b X) <= C (m + 1) ln(N + 2)      for all |a|, |b| <= sqrt(N).

With a shift h, the same events, with the first T partial sums kept
below their chord, give
`-ln P_N(2^a 3^b X + h) <= (ln(2)/d_0) ln(H) + C (m + 1) ln(N + 2)`
for a fixed `d_0` between `ln(2)/2` and d. The second reader takes
`d_0 = 7/20`, where `ln(2)/d_0 = 1.9804... < 2`.

*The end.* Under (F), in the case `m < N^gamma`, the last bound is
below `2 ln(H)` for large N. So N is bounded, and the cases already
treated give the bound on V.

*The unconditional mean.* Given the multipliers, `P_N` is the
characteristic function of the sum Y of `D_j l(w_1) ... l(w_j)` over
`j < N`, with independent digits `D_j` equal to -1, 0, 1 with
probabilities `1/8`, `3/4`, `1/8`; and `|Y| <= 2187/139`. Leave free
the digits at the indices `0, 25, 50, ...` up to
`ln(H)/(4 ln(2))` and fix the others. Two choices that first differ
at one of these indices give values of Y at least `H^(-1/4)/2` apart,
because `(2048/2187)^25 < 1/5` and every multiplier exceeds `1/2`. So
an interval of length `2 H^(-1/2)` receives at most one choice, of
probability at most `C H^(-e)` with
`e = ln(4/3)/(100 ln(2)) = 0.00415... > 1/250`. The mean of
`exp(2 pi i n Y)` over H consecutive n is at most
`min(1, 1/(2 H ||Y||))`. Splitting at `||Y|| = H^(-1/2)` gives the
bound.

The steps left out are the estimate of the probability of the first
event, by counting multinomial coefficients; the bound for the
probability of a return, by symmetry and a cyclic rotation; and the
count of the powers of 2 and 3 that X holds along the first T
packets.

*Computed by the second reader; not rerun.* With `gamma = 6/25` and
`eta = 1/8`, (F) held at every centre examined: all the pinned
centres at `N = 186` and 224, samples up to `N = 768`, and one centre
each at `N = 32768` and 65536. At the last two the quotient
`-ln(minimum)/N` is below 0.2378 and 0.2134, against more than 0.2791
at `N = 768`: the decay per step falls along that sequence.

## Uniform forms that the reports refute

*Report, not derived here; the argument is short and is given in
full. No second reader has read it.* For every `s >= 1` there is a
run `r >= 3` such that `u_0 = 14 * 8^r` follows `W_r W_s`, and the
value `u_2` after these two blocks has

    u_2 / u_0^(log_8 9)  >  (9/16) 14^(1 - log_8 9) (9/8)^s.

So `u_2/u_0^(log_8 9)` is unbounded over the positive integers that
follow two blocks, and the excess `V - log2(u_0) = 3s + 4 - log2(14)`
is unbounded at `m = 2`.

*Argument.* `u_0 = 2 * 8^r * 7` starts `W_r`, which ends at
`u_1 = 3 (7 * 9^r + 1)/2`. This starts `W_s` exactly when
`v_2(7 * 9^r + 1) = 3s + 2`. Since `v_2(9^(2^j) - 1) = j + 3`, the
powers of 9 run over every residue that is `1 mod 8` modulo each
power of 2, and `(2^(3s+2) - 1)/7` is `1 mod 8`. So there are
`r >= 3` with `7 * 9^r = 2^(3s+2) - 1` modulo `2^(3s+3)`. Each block
map is larger than its linear part, so
`u_2 > (9/16) (9/8)^(r+s) u_0 = (9/16) (9/8)^s * 14 * 9^r`, and
`u_0^(log_8 9) = 14^(log_8 9) 9^r`.

The same construction works in front of any word. If U is the least
value of u that follows a word of t steps in the blocks `W_r`, a run
r with `9^r = (2U - 3)/21` modulo `2^(t+1)` puts `u_0 = 14 * 8^r` in
front of it, with excess `t + 1 - log2(7)`. So at each fixed
`m >= 2` the excess `V - log2(u_0)` is unbounded, and no bound
`V <= log2(u_0) + C(m)` holds. This agrees with L13521, whose
coefficient is `1 + eta`.

The examples have r far larger than s: the least runs for
`s = 1, 2, 3, 4` are `r = 5, 9, 169, 1449`. They do not contradict
(P), which allows a constant times `log2(u_0)`.

*Report, computed; the programs are not in the repository and the
figures were not rerun.* The least positive integer that follows m
blocks with runs from 3 to 12, and the largest excess
`E = V - log2(u_0)` over those words:

| m | Least x | Its runs | Runs of the largest E | V | E |
|---|---|---|---|---|---|
| 1 | 1019 | 3 | every run | | 1.000 |
| 2 | 2776059 | 3, 3 | 11, 7 | 58 | 7.851 |
| 3 | 7971953659 | 3, 3, 3 | 4, 6, 4 | 48 | 10.860 |
| 4 | 12962807569403 | 3, 4, 3, 3 | 6, 5, 12, 10 | 107 | 16.273 |
| 5 | 29289597576567803 | 3, 3, 3, 3, 3 | 7, 10, 10, 6, 4 | 121 | 17.882 |
| 6 | 14332722014105263099 | 3, 3, 3, 3, 3, 3 | 12, 8, 3, 7, 9, 9 | 156 | 23.544 |
| 7 | 62511901643742066138107 | 3, 3, 3, 3, 3, 3, 4 | 3, 12, 7, 7, 11, 9, 11 | 194 | 24.936 |

The values of E are cut after three decimals. At `m = 8` the largest excess is 27.186, at the runs
`10, 3, 10, 4, 3, 7, 4, 7`. The inequality
`V <= 2 log2(u_0) + 4m + 4` holds on all 1,556,293 words of the
blocks `W_r`, `r >= 3`, of at most 132 steps. It is a fit to these
data and is not proved.

## Three closed sub-routes

*Report, not derived here. No second reader has read these.* Three
ways of getting (P) from the block equations were closed. The first
is given in full; the other two are given with their setting.

**An exact cancellation across a gap is expensive.** By (1), a
combination `sum c_j Y_(n+j)` of the scaled values with integer
`c_j` is free of the term that holds K exactly when `C(9/8) = 0`,
for `C(X) = sum c_j X^j`. Then
`C = (8X - 9) P` with P in `Z[X]`, and the coefficients satisfy
`9 p_j = 8 p_(j-1) - c_j`. So `max |p_j| <= max |c_j|`. If
`c_j = 0` for h consecutive j, each step there needs `9 | p_(j-1)`,
so a non-zero coefficient of P that enters the gap is divisible by
`9^h`. So an exact cancellation that joins the two sides of a gap of h
free blocks, with P not zero at the gap, has a coefficient of
absolute value at least `9^h`. The route asked for less. It is
closed for exact cancellations; combinations that do not vanish are
not limited by this.

**Odd multipliers chosen from the word alone.** Take a follower of
`l + 1` blocks with runs `r_0, r_1, ..., r_l` and put
`n_i = 9^(r_i) b_i`, `e_j = (3 r_1 + 2) + ... + (3 r_j + 2)`,
`f_j = (2 r_1 + 1) + ... + (2 r_j + 1)` and `P = e_l`. The block
equations give

    n_0 + sum over 0 <= j < l of 2^(e_j)/3^(f_j)  =  2^P n_l/3^(f_l).

For an integer q let `a_j(q)` be the integer of least absolute value
congruent to `q 3^(-f_j)` modulo `2^(P + 1 - e_j)`, and
`S(q) = q (n_0 + 1) + sum over 1 <= j < l of 2^(e_j) a_j(q)`. Then
`2^P` divides `S(q)` and `S(q)/2^P` is odd when q is odd. So an odd q
whose corrections have `sum 2^(e_j) |a_j(q)| <= 2^(P-1)` gives
`q (n_0 + 1) >= 2^(P-1)`, a lower bound for the start. The
`a_j(q)` depend only on the word, so the route was to find such an
odd q, of controlled size, for every word. That fails. The rational
fixed point `u = -3072/139` of `W_3` follows `W_3` for ever with
`n_0 = n_l = -2187/139` and `P = 11 l`, and `139 S(q)` is an integer
divisible by `2^P` with odd quotient for odd q, so it is at least
`2^P` in absolute value. But `139 S(q) = -2048 q + 139 sum(...)` is
below `2^P` when `sum 2^(e_j) |a_j(q)| < 2^(P-1)/139` and
`2048 q < 2^(P-1)`. So for the word `W_3^(l+1)`, for every l, no odd
`q < 2^(P-12)` has corrections that small; and the corrections are
the same for the positive integers that follow that word.

**The best coefficients at a fixed multiplier.** In the same setting
put `t_i = 2^(e_i)/3^(f_i)` and
`q_a = 2^(P + 1 - e_a) 3^(f_(a-1))` for `1 <= a <= l`. For integers
`d_a` put `q = sum d_a q_a` and
`B = sum over 1 <= i < l of t_i Y_(i+1)`, with the tail sums
`Y_(i+1) = sum over a > i of d_a q_a`. For an integer follower
`q (n_0 + 1) + B` is divisible by `2^(P+1)`, so `q > 0` and
`0 <= B <= 2^P` give `q (n_0 + 1) >= 2^P`. The route was to make B
small by a choice of the `d_a`. The text shows that this gains
nothing over least residues: at a fixed `q = 2Q`, among choices with
every tail sum non-negative, the least B is exactly

    2^(P+1) sum over 1 <= i < l of ( Q 3^(-f_i) mod M_i ) / M_i,      M_i = 2^(P - e_i),

with the residues taken in `[0, M_i)`. The reason: `Y_(i+1)` is
`2 * 3^(f_i) y_(i+1)` with `y_(i+1) = Q 3^(-f_i)` modulo `M_i`,
every such choice of the `y_(i+1)` comes from integers `d_a`, and
each `t_i` is positive. What is left of this route is the choice of
Q across the cuts together.

## Rational followers on these blocks

A rational with odd denominator has a parity, that of its numerator,
and so a parity word under T. For `u = U/D` in lowest terms with D
odd the **height** is `H(u) = max(|U|, D)`. A rational u follows
blocks `W_r` when `x = u - 5` does. A floor for rationals would be a
statement

    V <= c_1 log2(H(u)) + sigma m + C

for every rational `u > 0` with odd denominator that follows m
complete blocks with all `r_i >= 3`. At denominator 1 it is a linear
form of (P). The reports of this section are rationals that such a
statement must allow.
[[theory/g1_tower/L13560_word_follower_elementary_floors/_index|L13560 (tier 0) is the nearest filed statement: the followers of a word form one class modulo a power of 2, and clause (d) bounds an integer follower from below by the height of any other follower]].

*Report: a family with three phases.* For `r >= 3` put
`Q_r = 2^(3r + 11) - 139 * 9^r` and

    u_r = 139 * 2^(3r + 1) / Q_r,          139 = 3^7 - 2^11.

Then `u_r` follows exactly `W_r W_(r+3) W_3^t` with
`t = floor((3r + 10)/11)`, in `V = 6r + 13 + 11 t` steps, and no
further block with a run of length at least 3. The fraction is in
lowest terms, since `Q_r` is odd and prime to 139. And `u_r > 0`
exactly for `r <= 22`, where `0 < u_r < 5`; for `r >= 23` it lies
between the fixed point `-3072/139` of `W_3` and 0. A second reader
gave the argument below for every r and replayed the rows of the
table; the corpus has not rerun them.

*Argument.* `u_r = 2 * 8^r * (139/Q_r)`, so the first block is `W_r`
and it ends at `3 (139 * 9^r + Q_r)/(2 Q_r) = 3 * 2^(3r + 10)/Q_r`.
This has valuation `3 (r + 3) + 1`, so the second block is
`W_(r+3)`, and it ends at `3072 (9^r + 8^r)/Q_r`, because
`3 * 9^3 - 139 = 2048`. The map of `W_3` is
`v -> (2187/2048) v + 3/2`, with fixed point `xi = -3072/139` of
valuation 10. The end of the second block differs from xi by
`3072 * 2187 * 8^r/(139 Q_r)`, of valuation `3r + 10`. While the
difference from xi has valuation at least 11 the value has valuation
10, which is the condition for `W_3`, and each `W_3` lowers the
valuation of the difference by 11. That gives t copies. The reader's
text checks that the valuation after the last copy is not
`3s + 1` for any `s >= 3`. The sign: `Q_r/8^r = 2048 - 139 (9/8)^r`
decreases and changes sign between `r = 22` and 23.

| r | Sign of `u_r` | Blocks m | Steps V | `log2(H)` | `V/log2(H)` |
|---|---|---|---|---|---|
| 3 | + | 3 | 42 | 19.853 | 2.115 |
| 5 | + | 4 | 65 | 25.811 | 2.518 |
| 8 | + | 5 | 94 | 34.723 | 2.707 |
| 12 | + | 6 | 129 | 46.528 | 2.772 |
| 16 | + | 7 | 164 | 58.145 | 2.820 |
| 19 | + | 8 | 193 | 66.541 | 2.900 |
| 22 | + | 8 | 211 | 74.118 | 2.846 |
| 23 | - | 9 | 228 | 77.118 | 2.956 |
| 33 | - | 11 | 310 | 111.207 | 2.787 |
| 40 | - | 13 | 374 | 133.710 | 2.797 |
| 80 | - | 24 | 735 | 260.711 | 2.819 |

The figures are cut, not rounded. As r grows the ratio tends to
`9/log2(9) = 2.839...`. On the positive side its least and greatest
values are at `r = 3` and `r = 19`.

Two things follow for a floor. First, the members with `u_r > 0` have
`0 < u_r < 5`, so their `x = u_r - 5` is negative: they are positive
in the coordinate u only. A floor for all rational `u > 0` must
allow `r = 22`, which needs
`C + 8 sigma >= 211 - (67 + log2(139)) c_1`. A floor for rational
`x > 0` must allow the same orbit after its first block, where
`u = 3 * 2^76/14232572048306685467813 > 6` follows seven more blocks
in 143 steps: `C + 7 sigma >= 143 - (76 + log2(3)) c_1`. Second, the
members with `r >= 23` have negative u and unbounded height. So a
bound `V <= c_1 log2(H) + C` with `c_1 < 9/log2(9)` cannot come from
an argument that also applies to negative u.

*Report: one more follower, above height `2^80`.* The rational

    u = 139 * 2^73 / (81 (2^77 - 139 * 9^22))

follows `W_24 W_25 W_3^6`: eight blocks and 217 steps, at height
`139 * 2^73`, which is `2.708...` steps for each bit of height. It is
`(8/9)^2 u_22`, the member `r = 22` of the family with two free
blocks put in front, and the argument is the one above: the first block ends at `3 * 2^76/d` with
`d = 2^77 - 139 * 9^22`, the second at a value that differs from
`xi` by `3^8 * 2^76/(139 d)`, and the six copies of `W_3` use the
valuations 76, 65, 54, 43, 32, 21. Here `u = 1.138...`, so again
`0 < u < 5` and x is negative. Its steps were replayed once by a
second reader. The text adds that this pair is the least of its word:
another follower of height at most H would give a determinant
divisible by `2^217` and smaller than `2^163`.

*Report, computed; the programs are not in the repository and the
figures were not rerun.* Over all 1,556,293 words of the blocks
`W_r`, `r >= 3`, of at most 132 steps, the logarithm to base 2 of the
least height of a rational follower with `u > 0`, for lengths from 80
steps up, is 0.829 to 1.04 of the value
`(V - log2(number of words))/2` that a uniform model gives, mean
0.92. The least integer followers of the same words have
bit lengths at 0.90 to 1.03 of the model's value for integers, which
is `V - log2(number of words)`. The words below the model have two
long runs and then a periodic tail: tails `W_3`, `W_4`, `W_5`, and
one tail `W_3 W_4`. The positive members of the family have between
2.11 and 2.90 steps for each bit, the least at `r = 3` and the
greatest at `r = 19`, against 2.39 for the model.

A statement that was proposed with these data is not supported by
them: "a rational follower with `V > (2 + eps) log2(H)` has, up to
finitely many, a tail that follows a periodic orbit". The class has
entropy 0.1635 bit a step, so the model puts the least follower at
`2/(1 - 0.1635) = 2.39` steps a bit at every length, above
`2 + eps` for `eps < 0.39`; and three computed minima, at 96, 99 and
102 steps, have 2.24 to 2.26 steps a bit on words with no periodic
tail. This does not refute the statement, which allows finitely many
exceptions.

## Rational followers on the two-block classes

The classes are those of
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960, the blocks `110` and `101`]],
of
[[theory/g2_divergence/L9400_binary_macro_ordinary_exclusion/_index|L9400, the blocks `1101110` and `1110110`]],
and the pair of blocks `11110111000` and `11110110100`, with ratio
`2187/2048`. In each, the block starts satisfy, in a coordinate y,

    Q y' = p y + g gamma e,        g = p - Q,      e in {0, 1},

with gamma a fixed positive odd integer; a step exists when the right
side is divisible by Q. For L9960, `(p, Q, gamma) = (9, 8, 1)` and
`y = (x + 5)/2`: the digit is `e = 0` on the block `110`, where
`y = 0 mod 8`, and `e = 1` on `101`, where `y = 7 mod 8`. For L9400,
`(p, Q, gamma) = (243, 128, 9)` and `y = (115 z + 251)/4`, with z the
block start of
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ge_bin|the page on that pair]]
and `e = 1` on the block with the larger constant. For the third
pair, `(p, Q, gamma) = (2187, 2048, 1)` and `y = (139 x + 2363)/128`,
with `e = 0` on `11110111000`. Put `t = -y/gamma`. Then

    t' = (p t - g e)/Q,

and the fixed points are `t = 0` and `t = 1`. For a rational t with
odd denominator the digit is forced, because g is a unit modulo Q: it
is the residue of t modulo Q, and a step exists exactly when that
residue is 0 or 1. So a rational has at most one path forwards. It
can have two predecessors: `y = 0` and `y = -g gamma/p` both go to 0.
The interval `0 <= t <= 1`, which is `-gamma <= y <= 0`, holds every
eventually periodic follower. A step backwards through a digit 0 or 1
keeps a point in it, and a step forwards from `t > 1` increases t. A
positive integer y is a `t < 0`. The **height** `H(y)` of a rational
is the larger of the absolute values of its numerator and its
denominator in lowest terms.

**Standing of the three reports that follow.** They are not derived
here. A second reader judged them and repaired them, and the
statements below are the repaired ones. Two repairs matter most.

- *The scale.* The statements need gamma to be a fixed positive odd
  integer. With an even gamma, such as `gamma = Q`, the digit is not
  forced and the statements fail.
- *Uniqueness holds forwards only.* An earlier form argued that a
  value has at most one predecessor. For rationals with odd
  denominator that is false, as the two predecessors of 0 show. No
  statement below uses it.

The smaller repairs are named where they occur. The second reader
replayed the family by exact iteration for every `P <= 100` and for
`P = 127, 128, 129, 193, 257`, at the three pairs, and reproduced the
table below. It did not read the programs behind the source's own
census, did not search the corpus for earlier forms of the family,
and proved no bound at the scale `sqrt(n)` from above and nothing on
positive integers beyond what the last list of this section says.
The corpus has not rerun any of it.

*Report: the family.* For an integer `P >= 1` put
`s_i = floor(i/P) - floor(i/(P+1))`, `n = P (P + 2)`,
`D = (p^P - Q^P)(p^(P+1) - Q^(P+1))/g`, and

    y_P = -gamma (p Q)^P / D.

Then `y_P` follows exactly the n digits `s_0, ..., s_(n-1)`, and at
index n no step exists: the forced residue is 2. Its denominator in
lowest terms is `D/gcd(D, gamma)`, and its height is
`max(D, gamma (p Q)^P)/gcd(D, gamma)`, which is at most
`gamma p^(2P + 1)`. So `log2(H)/n` tends to 0, and `log2(H)/sqrt(n)`
tends to `2 log2(p)`. The word is `0^P`, then `1^k 0^(P-k)` for
`k = 1, ..., P`, then `1^P`; it has 2P runs and ends with 2P ones.
When `(1 + Q/p)(Q/p)^P <= 1`, exactly the first `P^2` states of the
path lie in `-gamma <= y <= 0`, and `P^2 - 1` of its steps have both
ends there. The inequality holds for `P >= 6` at `9/8`, for every P
at `243/128` and for `P >= 11` at `2187/2048`. For smaller P the path
leaves the interval earlier, and at `9/8` the point `y_1 = -72/17`
starts outside it. This condition is one of the repairs: an earlier
form said "about `P^2` steps" for every P.

*Argument.* Put `z = Q/p`. One step reads `t = (1 - z) e + z t'`.
Summing over the multiples of P,
`sum floor(i/P) X^i = X^P/((1 - X)(1 - X^P))`, so

    sum over i >= 0 of s_i X^i = X^P / ((1 - X^P)(1 - X^(P+1))).

The tails `t_m = (1 - z) sum over j >= 0 of s_(m+j) z^j` converge in
the real numbers and in the 2-adic numbers, they are rationals with
odd denominators, and they satisfy `Q t_(m+1) = p t_m - g s_m`. So
the forced digit of `t_m` is `s_m` modulo Q. At `m = 0` the tail is
`z^P/(1 - z^P) - z^(P+1)/(1 - z^(P+1)) = (p Q)^P/D`, which is
`-y_P/gamma`. A value `s_i >= 2` needs an integer k with
`(k + 2) P <= i < (k + 1)(P + 1)`, which forces `k >= P`; and at
`i = n = (P + 1)^2 - 1` the two floors are `P + 2` and P. So `s_i` is
0 or 1 for `i < n` and `s_n = 2`, which is not 0 or 1 modulo Q. The
states of the path are distinct, because the path is determined
forwards and it ends. For the interval, write `u = m mod P` and
`v = m mod (P + 1)`. Then

    t_m = s_m + z^(P-u)/(1 - z^P) - z^(P+1-v)/(1 - z^(P+1)).

This gives `t_(P^2) > 1` and `t_(P^2 - 1) = z t_(P^2)`, which is at
most 1 exactly under the stated inequality; the earlier states are
then in the interval and the later ones are not.

*Computed in the source for every `P <= 24` at the three pairs, by
exact iteration, and reproduced by the second reader; not rerun
here.*

| Pair | P | Letters n | States inside the interval | `log2(H)` | Bits a letter | Model |
|---|---|---|---|---|---|---|
| 9/8 | 5 | 35 | 20 | 32.7 | 0.935 | 1.0 |
| 9/8 | 10 | 120 | 100 | 65.6 | 0.546 | 1.0 |
| 9/8 | 24 | 624 | 576 | 155.2 | 0.249 | 1.0 |
| 243/128 | 5 | 35 | 25 | 80.2 | 2.292 | 3.0 |
| 243/128 | 10 | 120 | 100 | 159.6 | 1.330 | 3.0 |
| 243/128 | 24 | 624 | 576 | 381.5 | 0.611 | 3.0 |
| 2187/2048 | 10 | 120 | 90 | 223.9 | 1.865 | 5.0 |
| 2187/2048 | 24 | 624 | 576 | 535.9 | 0.859 | 5.0 |

At `P = 257` the second reader has 66,563 letters at 0.025, 0.061 and
0.086 bit a letter for the three pairs.

*Report: what the family gives, at each of the three pairs.* These
are statements on finite rational followers.

- For every `c > 0` there are arbitrarily large n and a rational of
  height below `2^(c n)` that follows exactly n letters and then
  stops. So "every rational of height below `2^(c n)` that follows n
  letters is eventually periodic" is false for every `c > 0`.
- For every C there are a denominator b and a path of distinct
  numerators at that denominator, all in `-gamma b <= a <= 0`, with
  more than `C log2(b + 1)` steps that have both ends in the
  interval. So a bound `C log2(b + 1)` for the length of a path
  inside the interval is false.
- For a finite binary word w let `K(w)` be the least `a + l` over the
  infinite binary words that begin with w and have period l from
  the index a on. The word of the family has `K = P^2 + 1`, with
  `a = P^2` and `l = 1`, because only its last run reaches 2P ones.
  So for every constant c there are rationals whose word has
  `K(w) > c log2(H + 1)`. A rigidity statement that was proposed for
  these classes, that the word of a rational of small height which
  follows a long word has `K(w)` at most `c log2(H)`, is false.
- The word has `2P - 1` changes of digit, and its first `k P`
  letters hold `k (k - 1)/2` ones. So bounds for the number of
  letters that are linear in `log2(H)` and in the number of changes
  of digit, or in `log2(H)` and in the number of ones, fail for
  rationals.

*Report: words with a short recurrence.* Let `beta` in `Z[X]` have
degree d, with `D_beta = Q^d beta(p/Q)` not 0, which holds when beta
is monic. Let `(X - 1) beta` annihilate an integer sequence
`s_0, s_1, ...` at every index, with `s_0, ..., s_d` equal to 0 or 1.
Put `G(X) = (1 - X) X^d beta(1/X) sum s_i X^i` and
`N = p^d G(Q/p)`. Then the rational `y_0 = -gamma N/D_beta` has
height at most `gamma (d + 1) ||beta||_1 p^d`, with `||beta||_1` the
sum of the absolute values of the coefficients. It follows
`s_0, s_1, ...` for as long as these are 0 or 1, and it stops exactly
at the end of that stretch if the next term is not 0 or 1 modulo Q.
It is an integer exactly when `D_beta` divides `gamma N`. The family
above is the case `(X - 1) beta = (X^P - 1)(X^(P+1) - 1)`.

*Argument.* The recurrence kills every coefficient of G above the
degree d, so G is a polynomial, and each of its coefficients is at
most `||beta||_1` in absolute value when the first `d + 1` terms are
0 or 1. The evaluation at `z = Q/p` is valid in the 2-adic numbers.
The shifted sequences give the later states, which satisfy the step
equation with the digits `s_m`, as in the last argument.

The repairs to this report. The bound on the height needs the first
`d + 1` terms to be 0 or 1. The states along the path have
denominators that divide `D_beta` and need not be equal: at `9/8` the
sequence `1, 0, 0, ...`, with `beta = X`, goes from `-1/9` to 0. If
the first term that is not 0 or 1 is still 0 or 1 modulo Q, the path
goes on and leaves the sequence. And the follower need not stop: the
word `0^n` is followed by the fixed point 0, and by no other rational
of bounded height.

*Report: sums of two periodic points.* Put `U_j = (p^j - Q^j)/g` and
`u_j = -gamma Q^(j-1)/U_j`, which is the periodic point of the word
`0^(j-1) 1`. For coprime `r, s >= 1` the sum `u_r + u_s` follows
`r s - 1` letters, whose digit at i is 1 when r or s divides
`i + 1`, and then stops at the residue 2. Its denominator in lowest
terms is `U_r U_s/gcd(U_r U_s, gamma)`, so its height is about
`p^(r+s)/g^2`. For `r, s >= 5` every state up to the index
`r s - 1` lies in `-gamma <= y <= 0`. The argument: the step
equations add when the digits are added, and the two digit sequences
are 1 at the indices `-1` modulo r and modulo s, which first meet at
`r s - 1`. A second writer found this family independently of the
first. As a recurrence it has order `r + s - 1`.

**What the reports do not reach.**

- *The integers.* Every finite binary word has positive integer
  followers: the followers of n letters form one class modulo
  `Q^n`. The values of the family itself are not integers, since
  `D > 1` in the three coordinates above. An earlier form said that
  an integer follower from a recurrence needs `D_beta = 1`. That is
  false: at `9/8` the polynomial `beta = X^3 - 6X^2 + 2X + 4` with
  the first terms `0, 1, 1, 0` has `D_beta = 41` and gives the
  integer `y_0 = 56`, with the path 56, 63, 71, 80, 90 and no step
  after it. For `beta = (X - 1)^d` at `9/8` the words are values of
  polynomials of degree d. Such a word has at most 2d places with
  values 0 or 1, with equality only for `d <= 2`, and for
  `d <= 17` the second reader found only the starts 7 and 56 below
  `8^(L/2)`, L being the number of those places.
- *The scale `sqrt(n)`.* "Every rational of height below
  `2^(c sqrt(n))` that follows n letters is eventually periodic" is
  false for `c >= 2 log2(p)`, by the family. For smaller c the
  corpus has neither a proof nor a counterexample.
- *Followers outside the interval.* "For some `c > 0`, every rational
  of height below `2^(c n)` that follows n letters lies in
  `-gamma <= y <= 0`" is not refuted. For large P the family starts
  inside the interval.
- *The filed claims.*
  [[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_index|L10899 proves that a binary prefix of length at least `h (h + 3)/2` with a recurrence of order h extends to an eventually periodic sequence]].
  The family has order `2P + 1` and length `P (P + 2)`, which is
  below that threshold by `(P + 1)(P + 2)`. L10899 bounds the order
  of a recurrence and gives no lower bound for the height of a
  follower. The word itself is on file:
  [[theory/models_computation/L10897_linear_squarefree_rigidity/_refutation|the refutation of L10897 uses the coefficients of `1/((1 - X^P)(1 - X^(P+1)))`, which are the digits of the family with a delay of P]].
  What the reports add is the rational follower and its height.

*Report: a family outside the interval, for L9960.* No second reader
has read it; the identity is short and is given in full. Use the
reflected coordinate
`Y = 1 - t = (x + 7)/2`, where `Y' = (9Y - a)/8` with `a = 1` on the
block `110` and `a = 0` on `101`, and a positive x is `Y >= 4`. Put
`D_r = 8^(r+2) - 9^(r+1)` and

    Y_r = -8^r / D_r.

Then `Y_r` follows the digits `0^r 1 0^(r+1) 1^(r+2)`, which is
`3r + 4` blocks. Indeed r digits 0 lead to `-9^r/D_r`, which is
`1 mod 8`; the digit 1 leads to `-(9^(r+1) + D_r)/(8 D_r)`, which is
`-8^(r+1)/D_r`; `r + 1` digits 0 lead to `-9^(r+1)/D_r`, which is 1
modulo `8^(r+2)` because `D_r = -9^(r+1)` modulo `8^(r+2)`; and a
value that is 1 modulo `8^(r+2)` follows `r + 2` digits 1. `Y_r` is
negative, so outside `[0, 1]`, exactly for `r <= 16`, where
`(9/8)^(r+1) < 8`; from `r = 17` it is inside. At `r = 16` it follows
52 blocks at height `2^50.24...`. A switch is a change of digit, and
this word has three.

*Computed in the same source; not rerun.* The least height H of a
rational outside `[0, 1]` with odd denominator, over all words of L
digits with k switches:

| Switches k | Digits L | Largest `L/log2(H)` | Largest `L - log2(H)` |
|---|---|---|---|
| 0 | 6 to 60 | 0.353 | -11.0 |
| 1 | 6 to 60 | 0.731 | -2.2 |
| 2 | 6 to 60 | 0.751 | -2.1 |
| 3 | 6 to 56 | 1.035 at L = 52 | 1.75 |
| 4 | 6 to 34 | 1.004 at L = 16 | 0.07 |
| 5 | 6 to 28 | 1.090 at L = 16 | 1.32 |

The value 1.75 at three switches is `Y_16`. So a floor for rationals
outside the interval, of the form
`L <= C k + C' log2(H) + C''`, must allow
`L = log2(H) + 1.75` at `k = 3`.

## A game with free defects, and the classes PD(d)

*Report, computed; a closed walk that can be checked by hand.* In the
coordinate u let a free move be `u -> 9u/8` when `8 | u`, and let a
paid move be `u -> (3u + c)/4` or `u -> (u + c)/2` for any integer
`0 < |c| <= D` that gives an integer. A floor for this game with at
most 2.4 free moves for each paid move of the first kind, on paths
that stay above their start, is false for every `D >= 35`:

    1024 -> 1152 -> 1296 -> 1458 -> 1088 -> 1224 -> 1377 -> 1024

is a closed walk with five free moves and the two paid moves
`(3 * 1458 - 22)/4` and `(3 * 1377 - 35)/4`, which is 2.5 free moves
for each paid move, for ever. The source's search found no closed
walk for `D <= 34` with least value between 1000 and `2^27`. The true
map has only `c = 6` and `c = 5`, and the walk says nothing about it:
it says that a proof of a slope below 2.5 cannot use the size of the
defects alone.

*Report, a consequence of a filed claim; derived here in two lines.*
`PD(d)` is the class of parity words made of the blocks `1^d 0` and
`1^(d+1) 0`. An orbit in it has at most one even step in `d + 1`.
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (c) turns a bound `M_k <= A^(k+1)` for its game into a floor for the even steps of slope `ln(3/2)/(ln(3) + ln(A))`]].
So that hypothesis with the constant A would leave no positive
integer in `PD(d)` for `d + 1 > (ln(3) + ln(A))/ln(3/2)`. For
`d = 14` this needs `A < 3^14/2^15 = 145.964...`. The hypothesis is not proved for any
A, and L13506 (e) shows that it fails for `A <= 70`.

## What is not proved

The corpus has no proof of (P) for any D, of (M), (N) or (F), or of a
floor for rationals of the kind stated above. It has no proof that
some class `{W_r : r >= R}` has no positive integer follower of
infinitely many blocks; L1206 and L528 are the nearest claims, and
both are open. What a proof of a slope statement at depth at most 2
must respect is on
[[research/models_computation/guarded_mod8_termination/controls|the controls page]],
and
[[research/models_computation/guarded_mod8_termination/integer_subcase|the page on the integer subcase reports a growth form of the same question for every stretch of depth at most 2]].
