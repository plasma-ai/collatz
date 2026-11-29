---
name: theory/g1_tower/L13502_depth_change_deviation_count/_proof
desc: |
  Proof of the count of depths with few deviations: hop arithmetic and
  fixed points, the truncation of a witness, the transfer identity, the
  grouping of the corrections, the vector with its product and height,
  bounded variation of the local exponents, a grid of fixed systems for
  Evertse and Ferretti's Theorem 3.1 with its hypotheses checked,
  independence across separated depths, the words of the family, the
  block form, the reach of the count, an example, and a fallback with the
  2002 count.
tags: []
sources: []
created: 2026-11-29T13:46:00Z
updated: 2026-11-29T13:46:00Z
---

# theory/g1_tower/L13502_depth_change_deviation_count/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim. It uses one published theorem, Theorem 3.1 of Evertse and
Ferretti (2013), as published; section 8 states it and checks each of its
hypotheses. Sections 1 to 7, 9 to 13 and 15 are elementary. Sections 14
and 16 are remarks outside the claim; section 16 uses an older published
theorem in place of Theorem 3.1.

## 1. Conventions and elementary facts

`log2` is the base-2 logarithm and `ln` the natural one; `exp(1)` is
Euler's number, since the letter e denotes `d + 1` below. Put
`alpha = log2 3`. Since `3^12 = 531441 > 524288 = 2^19` and
`3^5 = 243 < 256 = 2^8`,

    19/12 < alpha < 8/5.

For a prime p and a nonzero rational y, `v_p(y)` is the exponent of p in
y and `|y|_p = p^(-v_p(y))`; `|y|_inf = |y|`; and `v_p(0) = +infinity`.
For an integer `f >= 1` put

    D_f = 3^f,    C_f = 3^f - 2^f,    a_f = floor(alpha f) - 2.

**(E1) The multiplier window.** As `3^f` is odd and not a power of 2,
`2^(floor(alpha f)) < 3^f < 2^(floor(alpha f) + 1)`. So for b in
`{0, 1}`, `2^(a_f + b) >= 2^(floor(alpha f) + 1) / 8 > 3^f / 8` and
`2^(a_f + b) <= 2^(floor(alpha f) - 1) < 3^f / 2`:

    1/8 < 2^(a_f + b) / D_f < 1/2.

**(E2)** For `f >= 6`, `a_f > f` and `alpha f < 2 a_f`. Indeed
`a_f - f = floor((alpha - 1) f) - 2` and `(alpha - 1) f >= 6 (7/12) > 3`;
and `2 a_f > 2 alpha f - 6 >= alpha f` because `alpha f >= 6`.

**Words.** For a word `w = (w_0, ..., w_(n-1))` in `{0,1}^n`, `n >= 0`,
at a depth f, as in the claim,

    s_i(w) = i a_f + w_0 + ... + w_(i-1)  (0 <= i <= n),    s(w) = s_n(w),
    A_f(w) = C_f sum_(0<=i<n) D_f^(n-1-i) 2^(s_i(w)),

with `A_f` of the empty word 0. Write `|w| = n`.

**(E3) Hops.** The hop at depth f with choice b sends a rational y to
`y' = (D_f y + C_f) / 2^(a_f + b)`. Following the letters of w from
`y_0` gives `y_n` with

    2^(s(w)) y_n = D_f^n y_0 + A_f(w).

This is induction on i: `2^(s_(i+1)) y_(i+1) = 2^(s_i) (D_f y_i + C_f)`,
and `A_f` of the first `i + 1` letters is `D_f` times `A_f` of the first
i letters plus `C_f 2^(s_i)`.

**(E4) Concatenation.** For words p, q at one depth f,
`s(pq) = s(p) + s(q)` and

    A_f(pq) = D_f^|q| A_f(p) + 2^(s(p)) A_f(q),

because `s_i(pq) = s_i(p)` for `i <= |p|` and
`s_(|p|+i)(pq) = s(p) + s_i(q)`.

**(E5) Contraction.** For a word w of length n at depth f,
`8^(-n) <= 2^(s(w)) / D_f^n <= 2^(-n)`, with equality on either side
only for `n = 0`, and `0 <= A_f(w) / D_f^n < 2`. The first is (E1)
applied n times. For
the second, `A_f(w) / D_f^n = (C_f / D_f) sum_(i<n) 2^(s_i(w)) / D_f^i`,
with `0 < C_f / D_f < 1` and `2^(s_i(w)) / D_f^i <= 2^(-i)`.

**(E6) Fixed points.** For `f >= 2` and c in `{0, 1}` put

    rho_(f,c) = -C_f / (D_f - 2^(a_f + c)),

the fixed point of the hop with choice c:
`2^(a_f + c) rho_(f,c) = D_f rho_(f,c) + C_f`. Its numerator and
denominator are prime to 6: `3^f` is odd and `a_f >= 1` (as
`alpha f > 3` for `f >= 2`), and neither
`3^f - 2^f` nor `3^f - 2^(a_f + c)` is divisible by 3. The denominator
exceeds `D_f / 2` by (E1). So `-2 < rho_(f,c) < 0` and
`|rho_(f,c)|_2 = |rho_(f,c)|_3 = 1`. For `f >= 6`,

    rho_(f,c) + 1 = 2^f (1 - 2^(a_f + c - f)) / (D_f - 2^(a_f + c)),

and `a_f + c - f >= 1` by (E2), so `v_2(rho_(f,c) + 1) = f`.

**(E7) The join.** For `f >= 6` and c, c' in `{0, 1}`,
`v_2(rho_(f,c) - rho_(f+1,c')) = f`, since the difference is
`(rho_(f,c) + 1) - (rho_(f+1,c') + 1)`, of valuations f and `f + 1`.

**The depth.** For a depth `d >= 1024` put `e = d + 1`, `M = 2^(d-6)`
and `L = ceil(2M/d)`; `V_-`, `V_+`, h and "bad for k" are as in the
claim, and dist is the Hamming distance.

**(E8)** `2M/d <= L < 2M/d + 1`, so `3L < 6M/1024 + 3`. Also
`8 (d+2)^2 <= 2^(d-19) = M/8192`: at `d = 1024`,
`8 * 1026^2 < 2^24 < 2^1005`, and from one depth to the next the left
side grows by the factor `((d+3)/(d+2))^2 < 2` while the right side
doubles.

## 2. Truncating a witness

Fix an integer `k >= 0`, a depth `d >= max(1024, k)` and a **witness**:
windows u, v in `{0,1}^L` and an integer Z with
`2^(2M-1) <= Z <= M 2^(6M)`, `h(u, v) <= k` and

    (1)    V_- + V_+ > log2 Z + M/4.

Choose `c_-` and `c_+` in `{0, 1}` with
`dist(u, c_-^L) + dist(v, c_+^L) <= k`. Write `V_- = alpha n_3` with
`n_3 = min{dL, v_3(2^(s(u)) Z - A_d(u))}`, and put

    l = floor(n_3 / d),    r = max{ j <= L : s_j(v) <= V_+ },

with `s_j(v)` at depth e; r exists because `s_0(v) = 0 <= V_+`. So
`0 <= l, r <= L` and `l = floor(V_- / (alpha d))`. Let u' be the last l
letters of u and p the first `L - l`, so that `u = p u'`; let v' be the
first r letters of v and q the rest, so that `v = v' q`. Put

    s^- = s(u') at depth d,    s^+ = s(v') = s_r(v) at depth e,
    s = s^- + s^+,             G = 3^(dl + er).

**(T1) Two integers.** `Y = (2^(s^-) Z - A_d(u')) / 3^(dl)` and
`W = (3^(er) Z + A_e(v')) / 2^(s^+)` are integers.

*Proof.* By (E4),
`2^(s(u)) Z - A_d(u) = 2^(s(p)) (2^(s^-) Z - A_d(u')) - 3^(dl) A_d(p)`.
The left side is divisible by `3^(n_3)` and `dl <= n_3`, so `3^(dl)`
divides `2^(s(p)) (2^(s^-) Z - A_d(u'))`, hence `2^(s^-) Z - A_d(u')`.
By (E4) again,
`3^(eL) Z + A_e(v) = 3^(e|q|) (3^(er) Z + A_e(v')) + 2^(s^+) A_e(q)`.
The left side is 0 or has 2-adic valuation at least `V_+ >= s^+`, so
`2^(s^+)` divides `3^(e|q|) (3^(er) Z + A_e(v'))`, hence
`3^(er) Z + A_e(v')`. ∎

By (E3), the l hops of u' at depth d lead from Y to Z, and the r hops of
v' at depth e lead from Z to W.

**(T2) Precision.** `s > log2 Z + M/4 - 3L - 5e`.

*Proof.* As `l > n_3/d - 1`, `V_- < alpha d l + alpha d`. Since
`s^- >= l a_d > l (alpha d - 3)`, `alpha d l < s^- + 3L`. If `r < L`,
then `V_+ < s_(r+1)(v) = s^+ + a_e + v_r <= s^+ + a_e + 1` by the choice
of r; if `r = L`, then `V_+ <= s(v) = s^+`. So

    V_- + V_+ < s + 3L + alpha d + a_e + 1 <= s + 3L + alpha (2d + 1) - 1,

and `alpha (2d + 1) < (8/5)(2d + 1) < 5e`. Compare with (1). ∎

**(T3) The size of Y.** `8^(-L) Z - 2 < Y <= Z` and
`Y >= 2 (k+1) 2^M`.

*Proof.* `Y = (2^(s^-) / 3^(dl)) Z - A_d(u') / 3^(dl)`; by (E5) the
factor lies in `[8^(-l), 1]` and the subtracted term in `[0, 2)`. So
`Y > 2^(2M - 1 - 3L) - 2`. By (E8) and `k <= d`,
`3L + 3 + log2(k+1) < 6M/1024 + 6 + log2(d+1) < M`, so
`2M - 1 - 3L > M + 2 + log2(k+1)` and
`Y > 4 (k+1) 2^M - 2 >= 2 (k+1) 2^M`. ∎

## 3. The transfer identity and its terms

Put `rho_d = rho_(d,c_-)`, `rho_e = rho_(e,c_+)` and

    b_0 = (D_d - 2^(a_d + c_-)) (D_e - 2^(a_e + c_+)).

By (E6), `b_0` is a positive integer prime to 6, and
`b_0 rho_d = -C_d (D_e - 2^(a_e + c_+))` and
`b_0 rho_e = -C_e (D_d - 2^(a_d + c_-))` are integers prime to 6. Also
`log2 b_0 < log2(D_d D_e) = alpha (2d + 1) < 5e`.

**Events.** In time order: the l hops of u' at depth d, the **join**,
and the r hops of v' at depth e. The join has no hop; there the
reference point changes from `rho_d` to `rho_e`. For an event x let `t_x`
be the number of steps of the hops strictly before x, a hop of depth f
and choice b having `a_f + b` steps, and `pi_x` the sum of the depths of
the hops strictly after x. For the i-th hop of u' (`0 <= i < l`),
`t = s_i(u')` and `pi = d (l-1-i) + er`; for the join, `t = s^-` and
`pi = er`; for the i-th hop of v', `t = s^- + s_i(v')` and
`pi = e (r-1-i)`.

**Corrections.** For a hop of depth f with choice b, against the
reference `rho = rho_(f,c)` of its side (c is `c_-` on u' and `c_+` on
v'), put `E_x = (2^(a_f + c) - 2^(a_f + b)) b_0 rho`. It is zero when
`b = c` (a **match**) and `+-2^(a_f) b_0 rho` when `b != c` (a
**deviation**). At the join put `E_* = b_0 (rho_d - rho_e)`. Put

    T_x = 2^(t_x) 3^(pi_x) E_x,    U = G b_0 (Y - rho_d).

These are integers, and `U > 0` because `Y > 0 > rho_d`.

**(T4) The transfer identity.**

    U + sum_x T_x = 2^s b_0 (W - rho_e),

and the right side lies in `2^s Z`.

*Proof.* Subtracting `2^(a_f + c) rho = D_f rho + C_f` from a hop
`2^(a_f + b) y' = D_f y + C_f` and multiplying by `b_0`,

    2^(a_f + b) b_0 (y' - rho) = D_f b_0 (y - rho) + E_x.

Along the path of (T1) let `y(x)` be the value after event x and
`rho(x)` the reference after it, and put
`Phi_x = 2^(t_x + sigma_x) 3^(pi_x) b_0 (y(x) - rho(x))`, where
`sigma_x` is the number of steps of x itself. Before the first event put
`Phi = 3^(dl + er) b_0 (Y - rho_d) = U`. At a hop x of depth f, the
event before it has `pi` larger by f and `t + sigma` equal to `t_x`, so
multiplying the display by `2^(t_x) 3^(pi_x)` gives
`Phi_x = Phi_(before) + T_x`. At the join,
`b_0 (Z - rho_e) = b_0 (Z - rho_d) + E_*`, and multiplying by
`2^(s^-) 3^(er)` gives `Phi_join = Phi_(before) + T_*`. After the last
event, `Phi = 2^s b_0 (W - rho_e)`, and `b_0 (W - rho_e)` is an integer.
The same holds when l or r is 0. ∎

Drop the zero terms. **The remaining terms number at most `k + 1`**:
the deviations of u' from `c_-` and of v' from `c_+`, at most
`dist(u, c_-^L) + dist(v, c_+^L) <= k` of them, and the join.

**(T5) Valuations.** Each remaining term is

    T_x = 2^(kappa_x) 3^(pi_x) c_x,    c_x an odd integer,  |c_x| < 2 b_0,

with `kappa_x = s_i(u') + a_d` at the i-th hop of u',
`kappa_* = s^- + d` at the join and `kappa_x = s^- + s_i(v') + a_e` at
the i-th hop of v'. In time order the kappa increase strictly; every
kappa on u' is at most `s^-`, and every kappa on v' is at least
`s^- + a_e > s^- + d`.

*Proof.* At a deviation of u', `c_x = +-b_0 rho_d`, which is odd, and
`|c_x| = b_0 |rho_d| < 2 b_0`; likewise on v'. At the join,
`b_0 rho_d - b_0 rho_e` is an integer of 2-adic valuation d by (E7), so
`c_* = b_0 (rho_d - rho_e) / 2^d` is an odd integer and
`|c_*| < 2 b_0 / 2^d`. Consecutive hops raise `s_i` by at least `a_d` on
u' and `a_e` on v'. A deviation at the i-th hop of u' has
`kappa = s_i(u') + a_d <= s_(i+1)(u') <= s^-`, and `a_e > e > d` by
(E2). ∎

**(T6) Comparability.** For remaining terms x before y in time order,

    0 <= alpha (pi_x - pi_y) <= 2 (kappa_y - kappa_x) + 2e.

*Proof.* The end clock of an event is `t_x + sigma_x`. At a deviation of
choice b it is `kappa_x + b`, and at the join it is `s^- = kappa_* - d`;
so the end clock minus kappa lies in `{-d, 0, 1}`. The hops after x up to
and including y contribute their depths f to `pi_x - pi_y` and their
steps `a_f + b >= a_f` to the difference of the end clocks. By (E2),
`alpha f < 2 a_f`, so `alpha (pi_x - pi_y)` is at most twice the
difference of the end clocks, which is at most
`kappa_y - kappa_x + 1 + d`. ∎

**(T7) Sizes.** Every remaining term has `|T_x| < 2 b_0 G`, and
`sum_x |T_x| < 2^(-M) U`.

*Proof.* At a deviation of depth f,
`|E_x| = 2^(a_f) b_0 |rho| < 2^(a_f + 1) b_0 < D_f b_0 / 2` by (E1).
Let `G_x` be 3 raised to the sum
of the depths of the hops before x, so that `G = G_x D_f 3^(pi_x)`. Then
`|T_x| < (2^(t_x) / G_x) G b_0 / 2 <= G b_0 / 2`, as `2^(t_x) / G_x` is a
product of factors `2^(a_f + b) / D_f < 1`. At the join,
`|T_*| < 2^(s^-) 3^(er) 2 b_0 <= 2 b_0 G`, since `2^(s^-) <= 3^(dl)` by
(E5). With at most `k + 1` terms, `sum_x |T_x| < 2 (k+1) b_0 G`, while
`U > G b_0 Y >= G b_0 2 (k+1) 2^M` by (T3). ∎

## 4. Grouping the corrections

Put `lambda = M / (1024 (k+1))`. Discard the terms with `kappa_x >= s`.
The **marks** are the kappa of the remaining terms, in increasing order,
followed by s. Split the marks into **groups** of consecutive marks, two
consecutive marks lying in one group exactly when they differ by at most
lambda. The group that contains s is the **endpoint group**: discard its
terms, and let `s_0` be its least mark (`s_0 = s` when it holds s
alone). The other groups `C_1, ..., C_(m-1)`, in increasing order, are
**retained**, with `m >= 1`. For a retained group C put

    T_C = sum_(x in C) T_x,     mu_C = its least mark,   kbar_C = its greatest,
    w_C = kbar_C - mu_C,        pi_C = pi of its last term.

**(Q1)**

    U + sum_C T_C = 0 (mod 2^(s_0)),    (s - s_0) + sum_C w_C <= (k+1) lambda,

and the gap from each retained group to the next mark after it exceeds
lambda: `mu_(C_(j+1)) - kbar_(C_j) > lambda` for `1 <= j < m - 1`, and
`s_0 - kbar_(C_(m-1)) > lambda`.

*Proof.* By (T4), U plus all terms is 0 modulo `2^s`. The discarded
terms have `kappa >= s` or lie in the endpoint group, where
`kappa >= s_0`; as `s_0 <= s`, all are 0 modulo `2^(s_0)`. There are at
most `k + 2` marks, hence at most `k + 1` gaps between consecutive
marks, and `(s - s_0) + sum_C w_C` is a sum of gaps inside groups, each
at most lambda. Gaps between groups exceed lambda by construction. ∎

**(Q2) Group cofactors.** `T_C = 2^(mu_C) 3^(pi_C) c_C` with `c_C` an
odd integer and

    log2 |c_C| <= log2(2 b_0 |C|) + 3 w_C + 2e.

*Proof.* `c_C = sum_(x in C) 2^(kappa_x - mu_C) 3^(pi_x - pi_C) c_x` is
an integer because `pi_x >= pi_C`, and odd because the term of least
kappa is odd and the others are even (T5). Each summand is below
`2 b_0 2^(kappa_x - mu_C + alpha (pi_x - pi_C))`, and by (T6) for x and
the last term of C,
`kappa_x - mu_C + alpha (pi_x - pi_C) <= w_C + 2 w_C + 2e`. ∎

**(Q3)** `sum_C log2 |c_C| <= (7e + 2)(k + 1) + 3 sum_C w_C`.

*Proof.* There are at most `k + 1` retained groups, each holding a term,
and `sum_C |C| <= k + 1`. By (Q2) and `log2 b_0 < 5e`, each group
contributes at most `1 + 5e + log2 |C| + 2e + 3 w_C <= 7e + |C| + 3 w_C`,
since `log2 x <= x - 1` for integers `x >= 1`. ∎

## 5. The vector, its product and its height

The **vector** of the witness is `z = (U, T_(C_1), ..., T_(C_(m-1)))`
in `Z^m`. Let `S = {inf, 2, 3}` and take the linear forms in
`X_0, ..., X_(m-1)`:

    at inf and at 3:  L_(j,v) = X_j                     (0 <= j < m),
    at 2:             L_(0,2) = X_0 + X_1 + ... + X_(m-1),
                      L_(j,2) = X_j                     (1 <= j < m).

Let `P(z)` be the product of `|L_(j,v)(z)|_v` over the places v in S and
all j.

**(P1)** `P(z) <= b_0 (Z + 2) 2^(-s_0) prod_C |c_C|`.

*Proof.* `P(z)` is `|U| |U|_3` times `|U + sum_C T_C|_2` times the
product over C of `|T_C| |T_C|_2 |T_C|_3`. Now
`U = G (b_0 Y - b_0 rho_d)` with the bracket a positive integer, so
`|U| |U|_3 <= b_0 Y - b_0 rho_d < b_0 (Y + 2) <= b_0 (Z + 2)` by (T3);
`|U + sum_C T_C|_2 <= 2^(-s_0)` by (Q1); and
`|T_C| |T_C|_2 |T_C|_3 = |c_C| |c_C|_3 <= |c_C|` by (Q2). ∎

**(P2)** `log2 P(z) < -M/5`, and `2 <= m <= k + 2`.

*Proof.* By (P1), (Q3), then (Q1) and (T2),

    log2 P(z) <= log2 b_0 + log2(Z + 2) - s_0 + (7e + 2)(k + 1) + 3 sum_C w_C
              <= 5e + log2(Z + 2) - s + 3 (k+1) lambda + (7e + 2)(k + 1)
              <  -M/4 + 3L + 10e + 1 + (7e + 2)(k + 1) + 3M/1024,

using `-s_0 + 3 sum_C w_C <= -s + 3 ((s - s_0) + sum_C w_C)` and
`log2(Z + 2) - log2 Z <= 1`. With `k <= d` and (E8),
`3L + 10e + 1 + (7e + 2)(k + 1)` is below
`6M/1024 + 7d^2 + 26d + 23 <= 6M/1024 + 8 (d+2)^2 <= 6M/1024 + M/8192`.
So `log2 P(z) < -M/4 + 73M/8192`, below `-M/5` because
`73/8192 < 1/20`. If no group were retained, `2^(s_0)` would divide U
and `P(z) = |U| |U|_2 |U|_3`, the part of the nonzero integer U prime to
6, would be at least 1; so `m >= 2`. Each retained group holds a term,
so `m - 1 <= k + 1`. ∎

**(P3) Sizes.** `0 < U + sum_C T_C <= 2U`, `|T_C| < U`,
`s < log2 G < 10M` and `log2(2U) < 17M`.

*Proof.* `|T_C| <= sum_(x in C) |T_x| < 2^(-M) U` by (T7), which gives
the first two. `s^- <= l (a_d + 1) <= alpha d l` and
`s^+ <= r (a_e + 1) <= alpha e r`, each strict unless l, respectively
r, is 0; and l and r are not both 0, because `s > 0` by (T2). So
`s < log2 G = alpha (dl + er)`, and
`alpha (dl + er) <= alpha (2d + 1) L < (8/5)(2d + 1)(2M/d + 1) < 10M`.
As `Z + 2 <= 2M 2^(6M)`,
`log2(2U) <= 1 + log2 G + log2 b_0 + log2(Z + 2) < 10M + 5e + 6M + log2 M + 2`,
and `5e + log2 M + 2 < M`. ∎

**(P4) Height.** Let H be the absolute projective sup height of z
(section 8): `H = max_j |z_j| / g`, with g the greatest common divisor
of the coordinates. Then `M < log2 H < 17M`.

*Proof.* g divides `T_(C_1)`, which is not 0, so
`H >= U / g >= U / |T_(C_1)| > 2^M` by (P3); and `H <= U < 2^(17M)`. ∎

## 6. Local exponents

For v in S put `||z||_v = max_j |z_j|_v` and
`r_(j,v) = |L_(j,v)(z)|_v / ||z||_v`. As `H > 1`, define `u_(j,v)` by
`r_(j,v) = H^(-u_(j,v))`.

**(L1) Product.** The sum of the `u_(j,v)` over j and v exceeds
`m + 1/100`.

*Proof.* The denominators of the ratios multiply to
`(||z||_inf ||z||_2 ||z||_3)^m`. By definition H is the product of
`||z||_v` over all places of Q, and `||z||_p <= 1` at every prime p since
z is integral, so `||z||_inf ||z||_2 ||z||_3 >= H`. Hence the product of
the ratios is at most `P(z) H^(-m) < 2^(-M/5) H^(-m)`, and
`2^(-M/5) < H^(-1/100)` because `log2 H < 17M < 20M`. ∎

**(L2) Range.** `0 <= u_(j,v) < 20`.

*Proof.* `r_(j,v) <= 1`: at inf and 3 the forms are coordinates, and at
2 the sum form obeys the ultrametric inequality. Every form value is a
nonzero integer of absolute value at most 2U, by (P3). At inf,
`r >= 1/U`; at 2 and 3, `r >= |L(z)|_p >= 1/|L(z)| >= 1/(2U)`, as
`||z||_p <= 1`. So `u_(j,v) <= log2(2U) / log2 H < 17M/M`. ∎

**(L3) Variation.** At each place v,
`sum_(0<=j<m-1) |u_(j+1,v) - u_(j,v)| < 40`.

*Proof.* `||z||_v` does not depend on j, so
`u_(j+1,v) - u_(j,v)` is
`(log2 |L_(j,v)(z)|_v - log2 |L_(j+1,v)(z)|_v) / log2 H`; let `V_v` be
the sum of the absolute values of the numerators. Write
`z_0 = U = 2^0 3^(pi_0) c_0` with `pi_0 = dl + er` and
`c_0 = b_0 Y - b_0 rho_d`, a positive integer, and
`z_j = T_(C_j) = 2^(mu_j) 3^(pi_j) c_j` with `mu_j = mu_(C_j)`,
`pi_j = pi_(C_j)` and `c_j = c_(C_j)` for `1 <= j < m`. Then
`0 = mu_0 < mu_1 < ... < mu_(m-1) < s_0 <= s < 10M`, as every kappa is at
least d by (T5); and `pi_0 >= pi_1 >= ... >= pi_(m-1) >= 0` with
`alpha pi_0 = log2 G < 10M`, as pi does not increase in time and `pi_0`
is the total. By (Q3), (Q1), `k <= d` and (E8),
`sum_(j>=1) log2 |c_j| <= (7e + 2)(d + 1) + 3M/1024 < M`, and
`log2 c_0 < log2(b_0 (Z + 2)) < 5e + 6M + log2 M + 1 < 7M`; so
`sum_j log2 |c_j| < 8M`. The variation of a sum of sequences is at most
the sum of their variations, and a sequence of nonnegative terms `t_j`
has variation at most `2 sum_j t_j`.

- At inf, `log2 |z_j| = mu_j + alpha pi_j + log2 |c_j|`, so `V_inf` is
  below `10M + 10M + 16M`, that is `36M`.
- At 3, `-log2 |z_j|_3 = alpha (pi_j + v_3(c_j))` and
  `alpha v_3(c_j) <= log2 |c_j|`, so `V_3` is below `10M + 16M`.
- At 2, `-log2 |L_(0,2)(z)|_2 = v_2(U + sum_C T_C)`, which lies in
  `[s_0, log2(2U)]`, and `-log2 |z_j|_2 = mu_j` for `j >= 1`; so `V_2`
  is below `17M + 10M`.

Divide by `log2 H > M`. ∎

## 7. A grid of fixed systems

Put `p_(j,v) = floor(1200 m u_(j,v))`, an integer in
`{0, 1, ..., 24000 m}` by (L2). The **profile** of the witness is the
triple of integer sequences `tau = (p_(.,inf), p_(.,2), p_(.,3))`.

**(R1)** Each sequence `p_(.,v)` has
`sum_j |p_(j+1,v) - p_(j,v)| <= 48001 m - 1`. Indeed
`|floor a - floor b| < |a - b| + 1`, so by (L3) the sum is below
`1200 m * 40 + (m - 1)`.

**(R2) The number of profiles.** For every `m >= 2`, the integer
sequences `(p_0, ..., p_(m-1))` with `0 <= p_0 <= 24000 m` and
`sum_j |p_(j+1) - p_j| <= 48001 m` number fewer than `2^(30 m)`. So
fewer than `2^(90 m)` profiles occur in dimension m.

*Proof.* Choose `p_0`, in `24000 m + 1` ways, and the `m - 1`
differences. Each tuple of their absolute values comes from at most
`2^(m-1)` tuples of differences, and there are `C(V + m - 1, m - 1)`
tuples of `m - 1` nonnegative integers with sum at most V, where
`C(a, b)` is the binomial coefficient. With `V = 48001 m`,

    C(48002m - 1, m - 1) = C(48002m, m) / 48002 <= C(48003m, m),

so the count is at most `(24000 m + 1) 2^m C(48003 m, m)`. Next,
`C(48003 m, m) <= (48003 m)^m / m! <= (48003 exp(1))^m < 2^(17 m)`, by
`m! >= (m / exp(1))^m` and `48003 exp(1) < 130500 < 2^17`. Finally
`24000 m + 1 < 2^(9 m)` for `m >= 2`: `48001 < 2^18`, and the left side
grows by a factor below 2 from one m to the next. So the count is below
`2^(9m + m + 17m) = 2^(27 m)`. ∎

**(R3)** For every witness, the sum of the `p_(j,v) / (1200 m)` exceeds
`m + 1/400`: each of the 3m entries loses less than `1/(1200 m)` in the
floor, so by (L1) the sum exceeds `m + 1/100 - 3/1200`, which is
`m + 3/400`.

**(R4) The system of a profile.** For a profile tau whose sum
`s(tau) = sum_(j,v) p_(j,v) / (1200 m)` exceeds `m + 1/400`, put

    f_(j,v)(tau) = -(p_(j,v) / (1200 m)) (m + 1/400) / s(tau).

Then every `f_(j,v)(tau) <= 0`, their sum over j and v is
`-(m + 1/400)`, and every witness of dimension m with profile tau
satisfies

    r_(j,v)(z) <= H(z)^(f_(j,v)(tau))    for all j and v,

because `0 < (m + 1/400) / s(tau) < 1` gives
`0 <= -f_(j,v)(tau) <= p_(j,v) / (1200 m) <= u_(j,v)`, and `H > 1`. The
system depends only on m and tau. Counting profiles of bounded variation
by (R2), instead of all grid points, is what keeps the cost of the
dimension single-exponential.

## 8. The published theorem and its hypotheses

The input is
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1 of Evertse and Ferretti, *A further improvement of the Quantitative Subspace Theorem*, Annals of Mathematics 177 (2013)]],
journal pages 523–524, displays (3.1)–(3.10), with the height and the
absolute values of the library's
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|definitions page]].
In the corpus's words:

Let K be a number field, `n >= 2`, and S a finite set of places of K.
At each v in S fix an extension to the algebraic numbers of the
normalized absolute value `||.||_v` of K, and put
`||x||_v = max_i ||x_i||_v`. For each v in S let
`L_1^(v), ..., L_n^(v)` be linear forms with algebraic coefficients
such that

- (3.1) they are linearly independent, for each v in S;
- (3.2) `H*(L_i^(v)) <= H*` and `[K(L_i^(v)) : K] <= D`, where
  `H*(L) = H(1, a_1, ..., a_n)` for `L = a_1 X_1 + ... + a_n X_n` and
  `K(L)` is the field generated over K by its coefficients;
- (3.3) the union over v in S of the sets of forms has at most R
  elements;
- (3.4) reals `f_iv` satisfy `sum over v and i of f_iv = -n - eps` with
  `0 < eps <= 1` (the source calls these exponents `d_iv`);
- (3.5) `f_iv <= 0` for all v and i;
- (3.6) `A_v = ||det(L_1^(v), ..., L_n^(v))||_v^(1/n)`.

Then the solutions x in `Qbar^n`, with `Qbar` the field of algebraic
numbers, of the system (3.7),

    max over sigma in Gal(Qbar/K) of ||L_i^(v)(sigma x)||_v / ||sigma x||_v
        <= A_v H(x)^(f_iv)    (v in S, 1 <= i <= n),

with (3.9) `H(x) >= max((H*)^(1/(3RD)), n^(n/eps))`, lie in the union of
at most

    (3.10)  10^9 2^(2n) n^14 eps^(-3) ln(3 eps^(-1) R D) ln(eps^(-1) ln(3RD))

proper linear subspaces, all defined over K. Here `H(x)` is the
absolute projective height with the maximum norm at every place, which
for a primitive integer vector is `max_j |x_j|` and for any nonzero
integer vector is that maximum divided by the greatest common divisor
of the coordinates; the logarithms are natural. The source numbers the
variables `X_1, ..., X_n`; here they are `X_0, ..., X_(m-1)`.

**The check.** Each hypothesis above was compared with the library's
statement. With the forms of section 5 and the system of a profile from
(R4):

| Item | Value here | Where the proof meets it |
| --- | --- | --- |
| field K | `Q`; its normalized absolute values are the ordinary absolute value at inf and `p^(-v_p)` at a prime p | sections 5 and 6 use exactly these |
| Galois maximum | z is rational, so every sigma fixes z and the maximum is the single ratio `r_(j,v)(z)` | section 6 |
| n | `n = m`, with `2 <= m <= k + 2` | (P2) |
| places S | `{inf, 2, 3}` | section 5 |
| (3.1) | at inf and 3 the identity matrix; at 2 the identity with its first row replaced by ones, upper triangular with unit diagonal | all three determinants are 1 |
| (3.2) | `H*(X_j) = H(1, 0, ..., 1, ..., 0) = 1` and `H*(X_0 + ... + X_(m-1)) = H(1, ..., 1) = 1`; rational coefficients | `H* = 1`, `D = 1` |
| (3.3) | the distinct forms are `X_0, ..., X_(m-1)` and their sum | `R = m + 1` |
| (3.4), (3.5) | `f_(j,v)(tau)` of (R4), all `<= 0`, sum `-(m + 1/400)` | `eps = 1/400` |
| (3.6) | all determinants 1 | `A_v = 1` |
| (3.7) | `r_(j,v)(z) <= H(z)^(f_(j,v)(tau))`, with the sup norms | (R4) |
| (3.9) cutoff | `max(1^(1/(3(m+1))), m^(400 m)) = m^(400 m)` | below |
| (3.10) count | `N(m) = 10^9 2^(2m) m^14 400^3 ln(1200(m+1)) ln(400 ln(3(m+1)))` | below |

*The cutoff.* By (P4), `log2 H > M`. Since `m <= k + 2 <= d + 2`, it
suffices that `M >= 400 (d+2) log2(d+2)` for `d >= 1024`. At
`d = 1024`, `400 * 1026 * log2 1026 < 2^23 < 2^1018 = M`, and from one
depth to the next M doubles while `(d+2) log2(d+2)` grows by a smaller
factor. So `H > m^(400 m)`, and the cutoff is met where the proof needs
it, for every witness at every depth `d >= 1024`.

*The count.* `N(m) < 2^(50 m)` for every `m >= 2`. Indeed
`10^9 400^3 = 6.4 * 10^16 < 2^56`; `m^14 <= 2^(14 (m-1))` as
`log2 m <= m - 1`; `ln(1200 (m+1)) < 7.1 + m < 2^(3m)`; and
`ln(400 ln(3(m+1))) < ln(1200 (m+1)) < 2^(3m)`, as
`ln(3(m+1)) < 3(m+1)`. So
`log2 N(m) < 56 + 2m + 14 (m-1) + 6m = 42 + 22m < 50m`.

**(K) The covering.** For every `m >= 2` let `cal T_m` be the union,
over the profiles tau in dimension m with `s(tau) > m + 1/400`, of the
at most `N(m)` subspaces that Theorem 3.1 gives for the system of tau.
It is a family of fewer than `2^(90 m) 2^(50 m) = 2^(140 m)` proper
subspaces, each defined over `Q`, and it depends only on m: not on the
depth, the budget, the templates, the truncation or the witness. By
(R3), (R4) and the cutoff, the vector z of every witness of dimension m
solves the system of its own profile with `H(z) >= m^(400 m)`, so z lies
in a member of `cal T_m`. A proper subspace defined over `Q` contains at
most `m - 1` linearly independent vectors of `Q^m`. Theorem 3.1 is used
for this number of subspaces and for nothing else; it gives no bound for
the heights of the points in them, and none is used.

**Standing of the input.** The library records the statement at read
status *claims checked*: hypotheses, count and cutoff compared clause by
clause with the journal's page images. Of its proof, the library records
that the displayed threshold and the final count comparison on journal
page 533 were checked, and that the full conversion estimates and the
long proof of the source theorem were not verified. The library's card
records qualifications on Theorem 2.2 and Proposition 4.4 of the same
paper, none on Theorem 3.1. The proof of Theorem 3.1 is not verified
here.

## 9. Independence across levels

Fix k and put `g_k = 15 + ceil(log2(k+1))`, so that
`2^(g_k) >= 32768 (k+1)`. For a witness of dimension m with vector z,
put

    z' = (T_(C_1), ..., T_(C_(m-1)), U + sum_C T_C).

The map from z to z' is linear, given by an integer matrix of
determinant `+-1` that depends only on m. Let `nu_j` be the 2-adic
valuation of the j-th coordinate of z'.

**(I1)** `nu_1 < nu_2 < ... < nu_m`, every difference `nu_(j+1) - nu_j`
exceeds `lambda = M / (1024 (k+1))`, and `0 <= nu_j < 17M`.

*Proof.* `nu_j = mu_(C_j)` for `j < m` by (Q2), and `nu_m >= s_0` by
(Q1). The gaps exceed lambda by (Q1), since
`mu_(C_(j+1)) - mu_(C_j) >= mu_(C_(j+1)) - kbar_(C_j)` and
`nu_m - mu_(C_(m-1)) >= s_0 - kbar_(C_(m-1))`. Finally
`nu_m <= log2(2U) < 17M` by (P3), and `mu >= 0`. ∎

**(I2)** Let `d^(1) < d^(2) < ... < d^(m)` be depths at least
`max(1024, k)`, all congruent modulo `g_k`, each with a witness for the
budget k of the same dimension m. Then their vectors are linearly
independent over `Q`.

*Proof.* For rows `a < b`, `d^(b) >= d^(a) + g_k`, so
`M_b >= 2^(g_k) M_a >= 32768 (k+1) M_a` and
`lambda_b >= 32 M_a`. For columns `i < j`, by (I1),

    nu_j^(b) - nu_i^(b) >= (j - i) lambda_b > 20 M_a > nu_j^(a) - nu_i^(a).

In the expansion of the determinant of the matrix with rows `z'^(a)`
over the bijections pi from rows to columns, the term of pi has 2-adic
valuation `V(pi) = sum_a nu_(pi(a))^(a)`, every entry being nonzero with
exact valuation `nu`. If `a < b` and `pi(a) < pi(b)`, exchanging the
two values lowers V by
`(nu_(pi(b))^(b) - nu_(pi(a))^(b)) - (nu_(pi(b))^(a) - nu_(pi(a))^(a)) > 0`.
So a bijection of least V has no such pair; the only one is the
reversal `pi(a) = m + 1 - a`, which is therefore the unique minimizer.
Every other term has a strictly larger, integer valuation, so the
determinant has the finite valuation of the reversal and is not 0. The
vectors z are the `z'` times a fixed invertible matrix, so they are
independent too. ∎

The separation is needed by this argument: two depths closer than
`g_k` can have later gaps smaller than earlier differences, and then
the reversal need not be the least term. The evidence shows both at
the true scale of the exponents and on chains of scaled-down levels.

## 10. Proof of part (i)

Fix `k >= 0`. For each depth `d >= max(1024, k)` that is bad for k,
choose one witness, and let `m_d` be the dimension of its vector, with
`2 <= m_d <= k + 2` by (P2). Split these depths into classes by the
residue of d modulo `g_k` and by `m_d`: at most `g_k (k + 1)` classes.
In a class of dimension m, assign to each depth a member of `cal T_m`
that contains its vector (K). If one member were assigned m depths of
the class, their m vectors would lie in a proper subspace, against
(I2). So the class has at most `(m - 1) #cal T_m < (m - 1) 2^(140 m)`
depths, and the bad depths number fewer than

    g_k sum_(m=2)^(k+2) (m - 1) 2^(140 m)
        <= g_k (k+1)^2 2^(140 (k+2)) <= 2^(160 (k+2)).

The last step is `g_k (k+2)^2 <= 2^(20 (k+2))`: with `x = k + 2 >= 2`,
`g_k <= 16 + log2(k+1) < 16 + x <= 9x`, so
`log2(g_k (k+2)^2) < log2 9 + 3 log2 x < 3.2 + 3x <= 20x`. ∎

## 11. Proof of part (ii)

**The family.** A choice word is a sequence `(epsilon_j)_(j>=0)` in
`{1, 2}`; with `d_j = floor(log2(j+1)) + 6` and
`g_j = floor((alpha - 1) d_j) - epsilon_j` it defines the parity word
`w = 1^(d_0) 0^(g_0) 1^(d_1) 0^(g_1) ...`, the notation of the claim.
Since `d_j >= 6`, `g_j >= floor(6 (7/12)) - 2 = 1`. Put
`b_j = 2 - epsilon_j`, `r_0 = 0` and `r_(j+1) = r_j + d_j + g_j`; run j
occupies the positions `r_j, ..., r_(j+1) - 1` of w. Since
`floor(alpha f) - f = floor((alpha - 1) f)` for an integer f,

    d_j + g_j = floor(alpha d_j) - epsilon_j = a_(d_j) + b_j.

**(W1) Hops of a followed word.** Let N follow the word, and put
`y_j = T^(r_j)(N)`. Then `y_j` is an odd positive integer and

    2^(a_(d_j) + b_j) y_(j+1) = D_(d_j) y_j + C_(d_j).

*Proof.* T maps positive integers to positive integers, and
`T(x) + 1 = (3/2)(x + 1)` for odd x. The parities `w_t = 1` for
`r_j <= t < r_j + d_j` give `T^(r_j + i)(N) + 1 = (3/2)^i (y_j + 1)` for
`0 <= i <= d_j`, so `x = T^(r_j + d_j)(N) = 3^(d_j) (y_j + 1) / 2^(d_j) - 1`.
The next `g_j` parities are 0, so each of those steps halves:
`y_(j+1) = x / 2^(g_j)`. Hence
`2^(d_j + g_j) y_(j+1) = 3^(d_j) y_j + 3^(d_j) - 2^(d_j)`; and `y_j` is
odd as `w_(r_j) = 1`. ∎

**(W2) The boundary.** Let `d >= 1024`. The runs j with `d_j = d` are
those with `2^(d-6) <= j + 1 < 2^(d-5)`, that is `M - 1 <= j <= 2M - 2`,
and those with `d_j = e` are `2M - 1 <= j <= 4M - 2`. As `L <= M`,
`u_d` holds the choices of the last L runs of depth d and `v_d` those of
the first L runs of depth e. Put `J = 2M - 1`, `Z = y_J`,
`Y = y_(J-L)` and `W = y_(J+L)`. By (W1) and (E3),

    2^(s(u_d)) Z = 3^(dL) Y + A_d(u_d),    2^(s(v_d)) W = 3^(eL) Z + A_e(v_d),

so `3^(dL)` divides `2^(s(u_d)) Z - A_d(u_d)` and `2^(s(v_d))` divides
`3^(eL) Z + A_e(v_d)`: `V_- = alpha dL` and `V_+ = s(v_d)`, both at
their caps.

**(W3) The interval.** If `d >= 6 + ceil(log2(N + 2))`, then
`2^(2M-1) <= Z <= M 2^(6M)`.

*Proof.* Put `gamma_j = D_(d_j) / 2^(a_(d_j) + b_j)`, in `(2, 8)` by
(E1), and `Gamma_j = gamma_0 ... gamma_(j-1)`, so `Gamma_j >= 2^j`. By
(W1), `y_(j+1) = gamma_j (y_j + C_(d_j) / D_(d_j)) > 2 y_j`, so
`Z > 2^J N >= 2^(2M-1)`. By induction,
`y_j / Gamma_j = N + sum_(i<j) (C_(d_i) / D_(d_i)) / Gamma_i`, and the
sum is below `sum_(i>=0) 2^(-i) = 2`. So
`Z < Gamma_J (N + 2) < 8^(2M-1) (N + 2) = 2^(6M-3) (N + 2)`, and
`N + 2 <= 2^(d-6) = M`. ∎

**(W4) The violation.** For `d >= 1024`,
`alpha dL + s(v_d) > 6M + log2 M + M/4`.

*Proof.* `s(v_d) >= L a_e > L (alpha e - 3)`, so
`alpha dL + s(v_d) > L (2 alpha d + alpha - 3)`, which is at least
`(2M/d)(2 alpha d + alpha - 3) = 4 alpha M - 2 (3 - alpha) M/d`, as
`L >= 2M/d` and the bracket is positive. With `alpha > 19/12` and
`d >= 1024` this exceeds `(19/3 - 3/1024) M`, which is
`6M + M/4 + (1/12 - 3/1024) M`, and `(1/12 - 3/1024) M > d - 6 = log2 M`. ∎

*Proof of part (ii).* Let N follow the word, `k >= 0`, and
`d >= max(1024, k, 6 + ceil(log2(N + 2)))` a depth with
`h(u_d, v_d) <= k`. By (W2) to (W4), Z is an integer in the interval
and `V_- + V_+ = alpha dL + s(v_d) > log2 Z + M/4`, so `(u_d, v_d, Z)`
witnesses that d is bad for k. By part (i) there are at most
`2^(160 (k+2))` such depths. Now suppose that for every `d_0` some
`k >= 0` has more than `2^(160 (k+2))` depths `d >= max(d_0, 1024, k)`
with `h(u_d, v_d) <= k`. If N followed the word, the choice
`d_0 = 6 + ceil(log2(N + 2))` would give a contradiction. ∎

**Disjoint windows.** Windows at different depths use different choices:
among the 2M choices of depth e, `v_d` takes the first L and `u_(d+1)`
the last `ceil(4M/e)`, and `L + ceil(4M/e) < 6M/d + 2 <= 2M`. So the
windows `u_d` and `v_d` of all depths can be prescribed independently,
with every other choice free. Sections 13 and 15 use this.

## 12. The block form

**Corollary.** Let `0 < c < 1/160`. If, for infinitely many integers
`t >= 10`, more than `2^(160 (2+c)) 2^(160 c t)` depths d with
`2^t <= d < 2^(t+1)` have `h(u_d, v_d) <= floor(c log2 d)`, then no
positive integer follows the word. In particular none follows a word
with `h(u_d, v_d) <= floor(c log2 d)` at every sufficiently large depth,
or on a set of depths of positive upper density. For `c = 1/640` the
budget on the block is exactly `floor(t/640)`, and the number is
`2^(160 (floor(t/640) + 2)) <= 2^320 2^(t/4)`.

*Proof.* Suppose N follows the word and put
`d_N = 6 + ceil(log2(N + 2))`. On the block, `t <= log2 d < t + 1`, so
`floor(c log2 d) <= K_t = floor(c (t+1))`, and
`K_t <= c (t+1) < t + 1 <= 2^t <= d`. For `2^t >= max(1024, d_N)`, part
(ii) with `k = K_t` bounds the depths of the block with
`h(u_d, v_d) <= floor(c log2 d)` by
`2^(160 (K_t + 2)) <= 2^(160 c (t+1) + 320) = 2^(160 (2+c)) 2^(160 c t)`,
against the hypothesis at a large such t.

If the bound holds at every large depth, block t has all its `2^t`
depths with that property, and `2^t > 2^(160 (2+c) + 160 c t)` once
`(1 - 160 c) t > 160 (2 + c)`. If the depths with that property have
upper density `delta > 0`, then for infinitely many x at least
`delta x / 2` of them lie in `[1, x]`; but if N followed the word, with
`t_1` such that `2^(t_1) >= max(1024, d_N)`, their number in `[1, x]`
would be at most `2^(t_1)` plus the sum of
`2^(160 (2+c)) 2^(160 c t)` over `t <= log2 x`, and that sum is at most
`2^(160 (2+c)) 2^(160 c) x^(160 c) / (2^(160 c) - 1)`, of smaller order
than x as `160 c < 1`.

For `c = 1/640`: if `t <= x < t + 1` then `floor(x/640) = floor(t/640)`,
since `640 (floor(t/640) + 1) >= t + 1 > x`; and
`160 (floor(t/640) + 2) <= 320 + t/4`. ∎

## 13. How much the count says

**Frequency only.** Part (ii) bounds how many late depths meet a budget,
not where they lie. Let phi be any function on the integers that tends
to infinity. Choose depths `1024 <= q_0 < q_1 < ...` with
`phi(q_j) >= j`, and, using the disjoint windows of section 11, a choice
word whose windows at `q_j` are `u = 1^j 0^(L-j)` and `v = 0^L`, and
whose windows at every other depth `d >= 1024` alternate `0101...`. At
`q_j`, `h = j`, as `j < q_j <= L/2`. At the other depths, each window is
at distance at least `floor(L/2)` from both constant words, so
`h >= 2 floor(L/2) >= L - 1 > d`. So for every k and `d_0`, the depths
`d >= max(d_0, 1024, k)` with `h(u_d, v_d) <= k` are among
`q_0, ..., q_k`: at most `k + 1`, never more than `2^(160 (k+2))`. The
hypotheses of part (ii) and of the corollary fail, and the claim says
nothing about this word, although `h(u_d, v_d) <= phi(d)` at the
infinitely many depths `q_j`. So the count does not imply, for any
function phi that tends to infinity, that a followed word has more than
`phi(d)` deviations at every late depth. What it does
give is that a followed word has, for each k, at most `2^(160 (k+2))`
late depths with `h(u_d, v_d) <= k`; in particular `h(u_d, v_d)` tends
to infinity, at no rate the claim makes explicit.

**Where it starts.** For constant windows, `k = 0`, part (i) allows
`2^320` bad depths: it is consistent with every depth from 1024 to
`2^320 + 1023` being bad for 0. In the block form with `c = 1/640`, the
count `2^(160 (floor(t/640) + 2))` is below the number `2^t` of depths
of the block exactly when `t >= 321`: for `t <= 320` the budget is 0 and
the count `2^320` is at least `2^t`; for `321 <= t < 640` the count is
`2^320 < 2^t`; and for `t >= 640` the exponent is at most
`320 + t/4 < t`. The first such block starts at depth `2^321`, where
`M = 2^(2^321 - 6)`. The budget `floor(t/640)` is positive exactly when
`t >= 640`, that is from depth `2^640` on, where `M = 2^(2^640 - 6)` and
`L = 2^(2^640 - 645)`. For other c the start moves out as c approaches
1/160: with `k = floor(c (t+1))` the count is below `2^t` for every
`t >= 641` when `c = 1/300`, and for every `t >= 51681` when
`c = 1/161`; the evidence finds these thresholds by exhausting t below
200000, and for larger t the inequality
`160 c t + 160 (2+c) < t` holds outright.

## 14. What the count does not reach (a remark)

This section is a remark outside the claim.

**Words with many deviations.** Suppose `h(u_d, v_d) > (log2 d)/160` at
every depth `d >= d_1`. For every k, a depth `d >= d_1` with
`h(u_d, v_d) <= k` has `log2 d < 160 k`, so there are fewer than
`2^(160 k)` of them, never more than `2^(160 (k+2))`. The hypotheses of
part (ii) and of the corollary fail for every k, and the claim says
nothing about the word. This covers every word that matters for the
whole family: windows that each hold at least `L/3` zeros and `L/3`
ones are at distance at least `L/3` from both constant words, so
`h >= 2L/3`. The two windows that touch the plateau of depth d, the
first `ceil(M/(d-1))` of its M choices (the window `v_(d-1)`) and the
last L (the window `u_d`), hold fewer than `1/(d-1) + 2/d + 2/M` of
them, about `3/d`; nothing is said about the other choices.

**The limits of the method.** In this proof each deviation costs a
coordinate and, through (Q3), about `7e` bits of the product, and the
count of section 10 is exponential in the number of coordinates, so it
exceeds the number of depths of a block once the budget exceeds about
`(log2 d)/160`. Reaching budgets of the order of L needs a vector whose
terms cost nothing. The natural one writes each of the `4L` terms of the
two windows as a signed power of 2 times a power of 3. Split each
`C_f = 3^f - 2^f`:

    B_- = A_d(u) / 2^(s(u))
        = sum_(i<L) (3^(d(L-i)) 2^(s_i(u) - s(u)) -
                     2^(d + s_i(u) - s(u)) 3^(d(L-1-i))),
    B_+ = -A_e(v) / 3^(eL)
        = sum_(i<L) (-2^(s_i(v)) 3^(-e i) + 2^(e + s_i(v)) 3^(-e(i+1))).

Let x in `Q^m`, `m = 4L + 1`, be Z followed by these `4L` numbers, and
take the coordinate forms at inf; at 3, `X_0` minus the sum of the `2L`
coordinates of `B_-`; at 2, `X_0` minus the sum of the `2L` coordinates
of `B_+`, each in place of `X_0`. All three determinants are 1. Two
obstructions stop the count here.

- *Rank.* For `d >= 1024`, `L(d+1) > L(d)`: the difference of
  `2^(d-4)/(d+1)` and `2^(d-5)/d` is `2^(d-5) (d-1) / (d (d+1)) > 1`. So
  the dimension `4L + 1` takes a new value at every depth, and each
  dimension holds the vector of one depth only. One vector always lies
  in a proper subspace, so no positive bound on the number of covering
  subspaces, however small, contradicts it; the counting of section 10
  needs more than `m - 1` vectors of one dimension.
- *Cutoff.* Let N follow the word and `d >= 1024`, with Z, Y, W as in
  (W2). Since `J - L >= 1`, Y is the start of a run after a hop of some
  depth f and choice b, so `2^(a_f + b) Y = 3^f y + 3^f - 2^f` for the
  previous run start y; the right side is `-2^f` modulo 3, so 3 does not
  divide Y. W is odd. So `|Z - B_-|_3 = 3^(-dL)` and
  `|Z - B_+|_2 = 2^(-s(v))` exactly. Each of the `4L` numbers t has
  `|t| |t|_2 |t|_3 = 1`, and at a prime outside S every coordinate has
  absolute value at most 1 and the units exactly 1, so the product of
  `||x||_v` over S is H(x). Hence the normalized product of the forms is
  exactly `Z / (3^(dL) 2^(s(v)))` divided by `H(x)^m`. A system of
  Theorem 3.1 with some eps that x satisfies forces this product to be
  at most `H(x)^(-m-eps)`, so `eps log2 H(x)` is at most the gain
  `alpha dL + s(v) - log2 Z`; and the cutoff asks
  `eps log2 H(x) >= m log2 m`. Both need `m log2 m` at most the gain.
  But with `log2 Z >= 2M - 1`, `s(v) <= L (alpha e - 1)` and
  `L < 2M/d + 1`, the gain is below
  `(4 alpha - 2 + (2 alpha - 2)/d) M + alpha (2d + 1)`, below `4.41 M`
  as `alpha < 8/5`; while `m log2 m >= (8M/d) log2(8M/d)`, which is
  `8M (d - 3 - log2 d) / d > 7.89 M` for `d >= 1024`. So Theorem 3.1
  does not apply to these vectors at any depth `d >= 1024`.

The evidence checks the exact identity of the normalized product on
integers that follow the word for 36 hops, at the depths 8, 9 and 10,
and the two numbers at `d = 1024`: `m log2 m` is about `7.90 M`, and the
gain, with the sharper bound for alpha, at most about `4.34 M`.

## 15. An example

**The words.** At every depth `d >= 2^640` put
`k = floor(log2(d) / 640)` and `g = floor(L / (k + 2))`, let `u_d` be
the word of length L with ones exactly at the positions `i g + i^2`
(`1 <= i <= k`, positions counted from 0) and zeros elsewhere, and let
`v_d = 0^L`. By the disjoint windows of section 11, choice words with
these windows exist, with all their other choices free; each is an
**example**.

**The windows are well defined, and `h(u_d, v_d) = k`.** Here
`1 <= k < log2 d < d` and `L >= 2M/d = 2^(d-5)/d`, so
`k^2 (k+2) < 3 d^3 <= 2^(d-4)/d <= 2L`, as `3 d^4 <= 2^(d-4)` for
`d >= 64`. So `g >= 1` and the largest position is
`k g + k^2 <= k L/(k+2) + k^2 < k L/(k+2) + 2L/(k+2) = L`. The
positions increase strictly with i, so `u_d` has exactly k ones;
consecutive ones are `g + 2i + 1` apart, pairwise distinct gaps. The
distance of `u_d` to `0^L` is k and to `1^L` is `L - k > k`, and that of
`v_d` to `0^L` is 0; so `h(u_d, v_d) = k`.

**(a) The claim excludes every example.** For `t >= 640` every depth d
of the block `2^t <= d < 2^(t+1)` has `floor(log2(d)/640) = floor(t/640)`
(section 12), so all `2^t` depths of the block have
`h(u_d, v_d) <= floor(t/640)`, and `2^t > 2^(160 (floor(t/640) + 2))` by
section 13. Given `d_0`, take `t >= max(640, log2 d_0)`: the depths of
block t are at least `d_0`, 1024 and `floor(t/640)`, and more than
`2^(160 (floor(t/640) + 2))` of them have at most `floor(t/640)`
deviations. By part (ii), no positive integer follows an example.

**(b) No bounded number of deviations reaches it.** For every integer
`K >= 0` and every depth `d >= 2^(640 (K+1))`,
`floor(log2(d)/640) >= K + 1`, so `h(u_d, v_d) > K`. A statement that
excludes words whose windows have at most K deviations at infinitely
many depths, for a fixed K, therefore says nothing about the changes of
depth of an example from depth `2^(640 (K+1))` on.

## 16. A fallback with the 2002 count (a remark)

This section proves, conditional on Theorem 20.1 of Evertse and
Schlickewei (2002) in place of Evertse and Ferretti's Theorem 3.1, that
for every integer `k >= 0` at most `2^(3 (k+30)^2)` depths
`d >= max(1024, k)` are bad for k, and the consequence for words. It is
not part of the claim and does not use the 2013 theorem.

**16.1 The changes.** Sections 1 to 5, 9 and the variation sums of
section 6 are unchanged. The height becomes
`H_2 = (z_0^2 + ... + z_(m-1)^2)^(1/2) / g`, with g the greatest common
divisor of the coordinates: the height of z when the infinite place
carries the Euclidean norm and each prime the maximum norm, which is 1
for the primitive vector `z / g`. Since `H <= H_2 <= sqrt(m) H` and
`m <= d + 2`, (P4) gives `M < log2 H_2 < 17M + log2(d + 2) < 20M`. At
inf use the ratio `|z_j| / (z_0^2 + ... + z_(m-1)^2)^(1/2)`, at 2 and 3
keep `r_(j,v)`, and define `u'_(j,v)` by `ratio = H_2^(-u'_(j,v))`.

- Product: the denominators multiply to at least `H_2^m`, by the
  argument of (L1) with the Euclidean norm at inf, so the ratios
  multiply to at most `P(z) H_2^(-m) < 2^(-M/5) H_2^(-m)`, and
  `2^(-M/5) < H_2^(-1/100)`. So the `u'` sum to more than `m + 1/100`.
- Range: at inf the ratio is at least `1 / (sqrt(m) U)`, and at 2 and 3
  at least `1/(2U)`, so `0 <= u' < 20`.
- Variation: the differences `u'_(j+1,v) - u'_(j,v)` have the numerators
  of (L3) and the denominator `log2 H_2 > M`, so each sum is below 40.
- Grid: section 7 applies to `u'` word for word. There are fewer than
  `2^(90 m)` profiles, and for a profile tau with `s(tau) > m + 1/400`
  the exponents `f_(j,v)(tau)`, which are at most 0 and sum to
  `-(m + 1/400)`, satisfy `ratio <= H_2(z)^(f_(j,v)(tau))`.

**16.2 The theorem.** It is
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1|Theorem 20.1 of Evertse and Schlickewei, *A quantitative version of the Absolute Subspace Theorem*]],
J. reine angew. Math. 548 (2002), Section 20, which the library reads in
the author preprint, pages 90–91, displays (20.1)–(20.11), with the
norms and height of the library's
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/definitions|definitions page]].
In the corpus's words: let E be a number field, S a finite set of its
places with normalized absolute values extended to the algebraic
numbers, `N_v(x)` the Euclidean norm raised to the power
`[E_v : R] / [E : Q]` at infinite places and the maximum norm at finite
places, and `H(x)` the product of these norms over all places. Let
`L_1, ..., L_r` be linear forms of rank n (20.1), each with some
coefficient equal to 1 (20.2); for each v in S let n of them form a
tuple of rank n (20.3), with `Delta_v = ||det||_v` (20.4),
`[E(L) : E] <= D` (20.5) and `H(L) <= H` for the coefficient vectors
(20.6). Let `0 < delta <= 1` and reals `e_iv` satisfy
`sum e_iv <= -n - delta` (20.7) and `sum over v of max_i e_iv <= n`
(20.8). Then the solutions in `Qbar^n` of

    max over sigma of ||L_i^(v)(sigma x)||_v / (Delta_v^(1/n) N_v(sigma x))
        <= H(x)^(e_iv)    (20.10)

with `H(x) > max(H, n^(2n/delta))` (20.11) lie in at most
`2^(3(n+8)^2) delta^(-n-4) ln(4rD) ln ln(4rD)` (20.9) proper subspaces
defined over E; the logarithms are natural. Each hypothesis was compared
with the library's statement:

| Item | Value here |
| --- | --- |
| E, Galois maximum | `Q`; every sigma fixes the rational z |
| norms and height | Euclidean at inf, maximum at 2 and 3; `H(z) = H_2` |
| (20.1), (20.2) | the family `X_0, ..., X_(m-1), X_0 + ... + X_(m-1)`, of rank m, each with a coefficient 1; `r = m + 1` |
| (20.3), (20.4) | the tuples of section 5; `Delta_v = 1` |
| (20.5) | rational coefficients; `D = 1` |
| (20.6) | Euclidean coefficient heights 1 and `sqrt(m)`; `H = sqrt(m)` |
| (20.7) | `sum f = -(m + 1/400)`; `delta = 1/400` |
| (20.8) | all `f <= 0`, so the sum of the maxima is at most `0 <= m` |
| (20.10) | `ratio <= H_2(z)^(f_(j,v)(tau))`, from the grid |
| (20.11) | `log2 H_2 > M >= 800 (d+2) log2(d+2) >= 800 m log2 m`, so `H_2 > m^(800 m) = max(sqrt(m), m^(2m/delta))` |

For (20.11): at `d = 1024`,
`800 * 1026 * log2 1026 < 2^24 < 2^1018 = M`, and from one depth to the
next M doubles while `(d+2) log2(d+2)` grows by a smaller factor, as in
section 8.

The library holds Theorem 20.1 at read status *claims checked* in the
author preprint, proof not verified; it records that the statement has
not been compared with the journal edition. Its proof is not verified
here. The 2013 paper quotes the earlier count as its display (3.8), with
the constant `2^(3(n+9)^2)`; the library records that difference, and
this section uses the preprint's statement as the library holds it.

**16.3 The count.** With `r = m + 1`, `D = 1` and `delta = 1/400`, the
count is `C_2(m) = 2^(3(m+8)^2) 400^(m+4) ln(4(m+1)) ln ln(4(m+1))`.
Sections 9 and 10 apply unchanged with `2^(90 m) C_2(m)` subspaces in
dimension m, and since `C_2` increases with m the bad depths for k number
fewer than `g_k (k+1)^2 2^(90 (k+2)) C_2(k+2)`. With `x = k + 2`:
`log2 g_k < 3.2 + x`; `2 log2(k+1) < 2x`; `log2 400 < 8.65`; and since
`4(x+1) >= 12 > exp(1)`, both `ln(4(x+1))` and `ln ln(4(x+1))` are
positive and below `4(x+1)`, so each has `log2` below `2 + x`. Hence

    log2 C_2(x) < 3 (x+8)^2 + 8.65 (x+4) + 2 (x+2),

the total has `log2` below `3 (x+8)^2 + 103.65 x + 41.8`, and that is
below `3 (x+28)^2 = 3 (x+8)^2 + 120 x + 2160`. So at most
`2^(3 (k+30)^2)` depths are bad for k.

**16.4 The budget.** Let `0 < c < 1/sqrt(3)`. As in section 12, on the
block `2^t <= d < 2^(t+1)` with `2^t >= max(1024, d_N)`, a followed word
has at most `2^(3 (c sqrt(t+1) + 30)^2)` depths with
`h(u_d, v_d) <= floor(c sqrt(log2 d))`; more precisely at most
`2^(3 (K + 30)^2)` with `K = floor(c sqrt(t+1))`. The exponent is
`3 c^2 t + O(sqrt(t))` with `3 c^2 < 1`, so this is a vanishing fraction
of the `2^t` depths of the block: the budget `floor(c sqrt(log2 d))`,
of order `sqrt(log2 d)`, fails at almost every late depth. For
`c = 1/2`, `2^(3 (K + 30)^2)` is below `2^t` for every t from 149188 to
`10^6`, as the evidence finds by exhausting t, and for all larger t
since then `3 (sqrt(t+1)/2 + 30)^2 < t`. So the qualitative
conclusion, a budget tending to infinity at almost every late depth,
does not rest on the 2013 improvement; it is conditional on the 2002
theorem.

## 17. What the proof uses

- `d >= 1024` enters through (E8), hence (T3), (P2), (P3), (L3) and the
  cutoff, and through (W4).
- `k <= d` enters through (T3), (P2), (L3) and the cutoff, where
  `m <= k + 2 <= d + 2`.
- The interval for Z enters through (T3), its lower end, and through
  (P3) and (L3), its upper end.
- The constant words enter through the fixed points (E6) and the join
  valuation (E7): every term of (T4) vanishes except at a deviation and
  at the join.
- The increments `a_f` or `a_f + 1` of the dyadic clock enter through
  (E1), which gives (E5), (T3) and (T7), and through (E2), which gives
  the comparability (T6) on which the group cofactors (Q2) rest.
- The separation of the depths modulo `g_k` enters only in (I2).
- The published theorem enters only through the number of subspaces in
  (K); no bound for the heights of their points is used.

Finite checks of sections 1 to 15, and of the numbers of section 16, are
in `evidence/main.py`; the claim page lists them. They accompany this
proof and do not replace it.
