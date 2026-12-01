---
name: theory/g2_divergence/L13506_paid_move_game_even_step_floor/_proof
desc: |
  Proof that every orbit endpoint is reachable in a finite game with few
  paid moves, that exponential growth of the game's maximum gives a
  linear floor on even steps, and that this growth is equivalent to a
  power bound for one Fourier transform: the sets, the inclusion, the
  floors, the transform, a lower bound from a path, a short path from a
  large value, the equivalences, the finite values, and what the proof
  does not give.
tags: []
sources: []
created: 2026-11-30T16:57:06Z
updated: 2026-11-30T21:36:18Z
---

# theory/g2_divergence/L13506_paid_move_game_even_step_floor/_proof

[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|..]]

This page proves the five clauses of
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]].
Sections 2 to 4 prove clauses (a), (b) and (c) and use only integer
arithmetic. Sections 5 to 8 prove clause (d). Section 9 holds the one
finite computation, for clause (e). A step marked **Certificate** is
rerun by [the evidence program](evidence/_index.md).

## 1. Notation

`T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for odd x, on the
positive integers. For a seed `n >= 1` put `x_s = T^s(n)` and
`y_s = x_s + 1`. A step from `x_s` is **odd** or **even** as `x_s` is;
`E_t = E_t(n)` counts the even steps among the first t, and
`O_t = t - E_t` the odd ones. In the shifted coordinate

    odd step:  2 y_(s+1) = 3 y_s,        even step:  2 y_(s+1) = y_s + 1.

`v_2(x)` is the exponent of 2 in x, `||z||` is the distance from a real
z to the nearest integer, and `ln` is the natural logarithm.

**The game.** A **state** is a positive integer. A **free move** takes x
to `27x/8` when 8 divides x. A **paid move** takes x to any positive
integer y with

    |8y - 3^b x| <= 44     for some b in {2, 3, 4}.

A **walk** is a finite sequence of moves. `R_k` is the set of states
that a walk from 1 with at most k paid moves reaches, and
`M_k = max R_k`.

## 2. The sets (clause (a))

**Lemma 2.1.** `R_0 = {1}`. For `k >= 0`, `R_(k+1)` is the set of free
descendants of `R_k` and of the paid successors of `R_k`. Each `R_k` is
finite.

*Proof.* A free move lowers `v_2` by 3, so a state x has at most
`v_2(x)/3` free descendants; in particular 1 has none, and
`R_0 = {1}`. Take a walk with at most `k + 1` paid moves. If it has at
most k, its end is in `R_k`. Otherwise cut it at its last paid move:
before the cut it ends in `R_k`, the paid move reaches a paid successor
of `R_k`, and after it only free moves follow. Conversely each such
state is reached with at most `k + 1` paid moves. A state has finitely
many paid successors, since `|8y - 3^b x| <= 44` bounds y. So `R_(k+1)`
is finite when `R_k` is. ∎

**Lemma 2.2.** `M_(k+1) >= 10 M_k`, and `R_k` contains every integer
from 1 to `10^k`.

*Proof.* For a state x put `y = floor(81x/8)`. Then
`0 <= 81x - 8y <= 7`, so y is a paid successor of x with `b = 4`, and
`y >= 10x` because `81x/8 = 10x + x/8`. With `x = M_k` this gives the
first claim.

For the second, `R_0 = {1}`. Suppose `R_k` contains the integers from 1
to B, with `B >= 1`. The paid successors of a state x with `b = 4` are
the integers of the real interval of radius `44/8` about `81x/8`. The
centres for consecutive x are `81/8 < 88/8` apart, so these intervals
overlap for `x = 1, ..., B` and their union is the interval from
`37/8` to `(81B + 44)/8`. Its integers run from 5 to
`floor((81B + 44)/8) >= 10B`. The paid successors of 1 with `b = 2`
are the positive y with `|8y - 9| <= 44`, which are 1 to 6. So
`R_(k+1)` contains the integers from 1 to `10B`. ∎

## 3. The inclusion (clause (b))

**Lemma 3.1 (three steps).** Let `w_0, w_1, w_2` be 1 for an odd step
and 0 for an even one, for three consecutive steps from `y_s`, and let
f be the number of even steps among them. Then

    8 y_(s+3) = 3^(3-f) y_s + c,
    c = 3^(w_1+w_2) (1 - w_0) + 2 * 3^(w_2) (1 - w_1) + 4 (1 - w_2).

In particular `0 <= c <= 9`, and `c = 0` when `f = 0`.

*Proof.* Each step reads `2 y' = 3^w y + (1 - w)`. Compose three. The
eight values of c, for `w_0 + 2 w_1 + 4 w_2 = 0, ..., 7`, are
7, 6, 7, 4, 9, 6, 9, 0. ∎

**Proposition 3.2.** Let `n >= 1`, `N >= 0`, `T = 3N` and `e = E_T(n)`.
Then `y_T = T^T(n) + 1` lies in `R_k` with
`k = e + ceil(log10(n + 1))`.

*Proof.* For `0 <= i < N` let `f_i` be the number of even steps among
the three steps from `y_(3i)`, and `c_i` the constant of Lemma 3.1, so
that `8 y_(3i+3) = 3^(3-f_i) y_(3i) + c_i`.

*A queue.* Put `Q_N = 0` and, for `i = N - 1, ..., 0`,

    s_i = min(1, Q_(i+1) + f_i),      Q_i = Q_(i+1) + f_i - s_i.

Every `Q_i` is a non-negative integer, `s_i` is 0 or 1, and
`sum_i s_i = e - Q_0 <= e`. If `s_i = 0` then `Q_(i+1) = f_i = 0`, hence
`Q_i = 0` and `c_i = 0`.

*Scaled states.* Put `v_i = y_(3i) / 3^(Q_i)` and let `p_i` be the
integer nearest to `v_i`, replaced by 1 if that integer is 0. Then
`p_i >= 1` and `|p_i - v_i| <= 1`. Also `p_N = y_T`, because `Q_N = 0`,
and `1 <= p_0 <= n + 1`, because `0 < v_0 <= y_0 = n + 1`. Dividing the
equation of the three steps by `3^(Q_(i+1))` and using
`Q_i - Q_(i+1) = f_i - s_i` gives

    8 v_(i+1) = 3^(3-s_i) v_i + c_i / 3^(Q_(i+1)).

*The moves.* If `s_i = 0`, then `v_i = y_(3i)` and `v_(i+1) = y_(3i+3)`
are integers and `8 p_(i+1) = 27 p_i`: a free move from `p_i` to
`p_(i+1)`. If `s_i = 1`, then

    |8 p_(i+1) - 9 p_i| <= 8 |p_(i+1) - v_(i+1)| + 9 |p_i - v_i| + c_i
                        <= 8 + 9 + 9 = 26:

a paid move with `b = 2`. So a walk from `p_0` reaches `y_T` with at
most e paid moves.

*The launch.* Put `r = ceil(log10(n + 1))`. Then `p_0 <= 10^r`, so
`p_0` is in `R_r` by Lemma 2.2, and `y_T` is in `R_(r+e)`. ∎

The paid moves of this walk have defect at most 26. The window 44 of
the game is the one that section 7 needs.

## 4. The floors (clause (c))

**Proposition 4.1.** Suppose `A > 1` and `M_k <= A^(k+1)` for every
`k >= 0`. Then for every `n >= 1` and `t >= 0`,

    E_t(n) >= ((t - 2) ln(3/2) - (1 + ceil(log10(n + 1))) ln A)
              / (ln 3 + ln A).

*Proof.* Put `T = 3 floor(t/3)`, `e = E_T(n)` and
`r = ceil(log10(n + 1))`. By
[[theory/g2_divergence/L982_growth_exponent_odd_density/_index|L982]](i),
`3^(T-e) (n + 1) <= 2^T y_T`, so
`ln y_T >= T ln(3/2) - e ln 3`. By Proposition 3.2 and the hypothesis,
`ln y_T <= (e + r + 1) ln A`. Hence
`e (ln 3 + ln A) >= T ln(3/2) - (r + 1) ln A`. Finally `E_t >= e` and
`T >= t - 2`. ∎

Dividing by t, every orbit then has
`liminf E_t / t >= ln(3/2) / (ln 3 + ln A)`, so its upper odd density
is at most `1 - ln(3/2) / (ln 3 + ln A)`. The constant does not depend
on the seed. This is the explicit form of
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984]].

**Proposition 4.2.** Suppose `C > 0`, `D >= 1` and
`ln M_k <= C (k + 1)^D` for every `k >= 0`. Then for every `n >= 1` and
every `0 < delta < 1/D`, `E_t(n) > t^delta` for all large t.

*Proof.* Fix n and suppose `E_t <= t^delta` for arbitrarily large t.
With `T = 3 floor(t/3)` and `e = E_T <= t^delta`, Proposition 3.2 gives
`ln y_T <= C (t^delta + r + 1)^D`, which is `O(t^(delta D))` with
`delta D < 1`. And L982(i) gives
`ln y_T >= (t - 2) ln(3/2) - t^delta ln 3`. These disagree for large
t. ∎

**Remark 4.3 (the trivial bound).** A paid successor y of a state x has
`y <= (81x + 44)/8`, and f free moves from y need `8^f <= y`, so they
end at `y (27/8)^f <= y^(log_8 27)`. Since `log_8 27 = log_2 3`,

    ln M_(k+1) <= log_2(3) * ln((81 M_k + 44) / 8).

So `ln M_k` grows at most like `(log_2 3)^k`, and Proposition 3.2 then
gives only `E_t >= c ln t`. That is the floor from the length of an odd
run.
[[theory/g2_divergence/L983_superlogarithmic_even_step_floor/_index|L983]]
is stronger, and nothing in this claim improves on it.
[[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512]]
replaces this bound by `ln ln M_k = o(k)`, from the chain lemma of
L13511.

## 5. The transform

Let `b_0, b_1, ...` be independent letters with values 2, 3, 4 and
probabilities `1/4, 1/2, 1/4`. Put `g(z) = (3 + cos(2 pi z))/4`. For a
real u put `z_0 = u` and `z_(i+1) = 8 z_i / 3^(b_i)`, and

    phi(u) = E prod_(i>=0) g(z_i).

**Lemma 5.1 (the mask).** `1/2 <= g <= 1`, and for every real z

    -ln g(z) <= sin^2(pi z) <= pi^2 ||z||^2 <= pi^2 ||z||.

*Proof.* `1 - g(z) = sin^2(pi z)/2`, which lies in `[0, 1/2]`. On
`[1/2, 1]` the concave function `2(1 - v) + ln v` is non-negative at
both ends, so `-ln v <= 2(1 - v)`. And `|sin(pi z)| <= pi ||z||`. ∎

**Lemma 5.2.** The product converges, `0 < phi <= 1`, `phi(0) = 1` and
`phi` is even. For every `L >= 0`,

    phi(u) = E [ prod_(i<L) g(z_i) * phi(z_L) ],

and the same holds with L replaced by a stopping time of the letters
that is bounded. If `|u| <= 144` then
`phi(u) >= kappa = 2^(-43) exp(-81 pi^2 / 17)`.

*Proof.* `|z_i| <= (8/9)^i |u|`, so by Lemma 5.1 the sum of
`-ln g(z_i)` converges on every sequence of letters, and the product is
positive. The identity holds because the letters from index L on are
independent of the earlier ones and `z_L` is a function of the earlier
ones; for a bounded stopping time, sum over its values. If
`|u| <= 144`, then `|z_i| < 1` from `i = 43` on, since
`144 (8/9)^43 < 1`. The first 43 factors are at least `1/2` each. The
later ones have `-ln g(z_i) <= pi^2 z_i^2 <= pi^2 (64/81)^(i-43)`, with
sum at most `81 pi^2 / 17`. ∎

**Remark 5.3.** Let `D_0, D_1, ...` be independent of the letters and
of each other, with values `-1, 0, 1` and probabilities
`1/8, 3/4, 1/8`. Then `phi` is the Fourier transform
`u -> E exp(2 pi i u Z)` of the law of

    Z = sum_(j>=0) D_j prod_(i<j) 8 / 3^(b_i),

because `E exp(2 pi i z D_j) = g(z)`. This law is a self-similar measure
with the nine maps `x -> (8/3^b) x + d`. The proof does not use this.

## 6. From a walk to a lower bound for the transform

**Lemma 6.1.** Let `u` be in `R_k`. Then

    phi(u) >= kappa * 4^(-k) * exp(-44 pi^2 k) * (1 + 2L/(k+1))^(-(k+1)),

for some integer L with `0 <= L <= 1 + ln u / ln(50/47)`.

*Proof.* Reverse a walk from 1 to u with at most k paid moves: its
states are `n_0 = u, n_1, ..., n_J = 1`, and each edge reads

    8 n_i = 3^(b_i) n_(i+1) + d_i,    b_i in {2, 3, 4},  |d_i| <= 44,

with `b_i = 3` and `d_i = 0` on a free edge. Let L be the first index
with `n_L <= 100`. For `i < L`,
`n_(i+1) <= (8 n_i + 44)/9 < (47/50) n_i`, which bounds L as stated.
Among the first L edges at most k are paid. The free ones form at most
`k + 1` maximal **stretches** of consecutive edges, of lengths `l_s`
with sum at most L.

*An event.* Take independent letters `beta_0, ..., beta_(L-1)` with the
law above. Let `EV` be the event that `beta_i = b_i` on every paid edge
and that, on each stretch, the letters sum to three times its length. A
letter minus 2 is a sum of two fair bits, so the letters of a stretch
of length l sum to `3l` with probability
`binomial(2l, l) / 4^l >= 1/(2l + 1)`, the largest of `2l + 1`
coefficients. The conditions concern disjoint sets of indices, so

    P(EV) >= 4^(-k) prod_s (2 l_s + 1)^(-1) >= 4^(-k) (1 + 2L/(k+1))^(-(k+1)),

by the inequality between the arithmetic and geometric means applied to
`k + 1` numbers `2 l_s + 1`, with lengths 0 added if there are fewer
stretches.

*Integer states on the event.* Define `nu_0 = u` and
`nu_(i+1) = (8 nu_i - d_i) / 3^(beta_i)`, with `d_i = 0` on free edges.
A stretch of length l that starts at an index i with `nu_i = n_i` has
`n_i` divisible by `3^(3l)`, because `8^l n_i = 27^l n_(i+l)`. On `EV`
every partial sum of its letters is at most `3l`, since the remaining
letters are at least 2 each. So every `nu` on the stretch is an integer
and `nu_(i+l) = 8^l n_i / 3^(3l) = n_(i+l)`. On a paid edge the letters
agree, so `nu` follows the walk. Hence on `EV` every `nu_i` is an
integer and `nu_L = n_L`.

*Errors.* Put `z_0 = u`, `z_(i+1) = 8 z_i / 3^(beta_i)` and
`U_i = z_i - nu_i`. Then `U_0 = 0`, and
`U_(i+1) = (8 U_i + d_i) / 3^(beta_i)`, so

    |U_(i+1)| <= (8/9) |U_i| + (44/9) [edge i is paid].

Each paid edge therefore adds at most `(44/9) (8/9)^j` to `|U|` at the
j-th later index. Summing the geometric series,

    sum_(i<L) |U_i| <= 44 k,      |U_L| <= 44.

*Conclusion.* On `EV`, `||z_i|| <= |U_i|`, so by Lemma 5.1
`prod_(i<L) g(z_i) >= exp(-44 pi^2 k)`. Also
`z_L = n_L + U_L` lies in `[-43, 144]`, so `phi(z_L) >= kappa`. Lemma
5.2, restricted to `EV`, gives the bound. ∎

## 7. From a large value of the transform to a short walk

Put `q = 1 - sin^2(pi/89)/2 < 1`.

**Lemma 7.1 (concentration).** Let `X_1, ..., X_H` be independent with
mean zero and `|X_i| <= 1`. Then
`P(X_1 + ... + X_H >= t) <= exp(-t^2 / (2H))` for `t >= 0`.

*Proof.* For real `lambda` and `|x| <= 1`, convexity gives
`exp(lambda x) <= (1 - x)/2 * exp(-lambda) + (1 + x)/2 * exp(lambda)`.
So `E exp(lambda X_i) <= cosh(lambda) <= exp(lambda^2/2)`, and
`P(sum >= t) <= exp(-lambda t + H lambda^2/2)`. Take
`lambda = t/H`. ∎

**Lemma 7.2.** Let `u >= 16` be an integer, `a = -ln phi(u)`,
`H = ceil(1 + ln u / ln(9/8))`, `B >= 1` an integer and `eta > 0`.
Suppose

    (A)  q^(B/2) <= exp(-a) / 2,
    (B)  (H + 1) 2^(B+1) (sum_(s<=B) binomial(H, s)) exp(-eta^2 H / 2) < exp(-a) / 2.

Then u is in `R_k` for some `k <= 2 + B + eta H`.

*Proof.* Take independent letters `b_0, ..., b_(H-1)` and the
frequencies `z_i` from `z_0 = u`. Let `tau` be the first index with
`z_tau < 16`; `tau <= H` because `z_i <= (8/9)^i u`.

*Rounded states.* For `i <= tau` let `n_i` be an integer nearest to
`z_i`. Then `n_i >= 16` for `i < tau`, and `2 <= n_tau <= 16`, because
`128/81 <= z_tau < 16`. For `i < tau` put
`d_i = 8 n_i - 3^(b_i) n_(i+1)`. Since `8 z_i = 3^(b_i) z_(i+1)`,

    |d_i| = |8 (n_i - z_i) - 3^(b_i) (n_(i+1) - z_(i+1))|
          <= 8 ||z_i|| + 81 ||z_(i+1)|| <= 89/2,

so `|d_i| <= 44`. If `d_i` is not 0 then
`89 max(||z_i||, ||z_(i+1)||) >= 1`, and the mask at that index is at
most q.

*Few defects.* Let D be the number of `i < tau` with `d_i` not 0. Each
such edge other than the last one, `tau - 1`, marks an index below
`tau` whose mask is at most q, and an index is marked by at most two
edges. So `prod_(i<tau) g(z_i) <= q^((D-1)/2)` when `D >= 1`. By Lemma
5.2 at the stopping time `tau`, and `phi <= 1`,

    exp(-a) = phi(u) <= E prod_(i<tau) g(z_i) <= P(D <= B) + q^(B/2).

By (A), `P(D <= B) >= exp(-a)/2`.

*Balanced stretches.* Consider a triple of an index `t <= H`, a set X
of at most B indices below H, and a sign for each maximal run of
consecutive indices of `{0, ..., t-1}` outside X; there are at most
`B + 1` runs. There are at most
`(H + 1) 2^(B+1) sum_(s<=B) binomial(H, s)` triples. For one triple let
S be the sum over its runs I of the sign of I times
`sum_(i in I) (b_i - 3)`. It is a sum of H independent variables of mean
zero and absolute value at most 1, so `P(S >= eta H) <= exp(-eta^2 H/2)`
by Lemma 7.1. By (B) and the bound on `P(D <= B)`, some sequence of
letters has `D <= B` and `S < eta H` for every triple. On it, take
`t = tau`, X the set of edges with a non-zero defect, and for each run
I the sign of `Delta_I = sum_(i in I) (b_i - 3)`. This gives

    sum_I |Delta_I| < eta H,

the sum over the maximal runs I of edges below `tau` with defect 0.

*The walk.* Fix that sequence of letters. Take a run I of length l from
index i, and put `s = 3l + Delta_I`, the sum of its letters. Then
`8^l n_i = 3^s n_(i+l)`, so `3^s` divides `n_i`, and
`|Delta_I| <= l`. Replace the letters of the run by `l - |Delta_I|`
letters 3 and `|Delta_I|` letters `3 + sign(Delta_I)`. The sum is still
s, every partial sum is at most s, so the states
`8^j n_i / 3^(partial sum)` are positive integers, and the run still
ends at `n_(i+l)`. Read from the small end, a step of the run with
letter 3 is a free move, and a step with letter 2 or 4 is a paid move
with defect 0. So the run costs at most `|Delta_I|` paid moves. An edge
with a non-zero defect, read from `n_(i+1)` to `n_i`, is one paid move.
Finally `n_tau` lies in `[2, 16]`, and every integer from 1 to 16 is in
`R_2`: the paid successors of 1 are 1 to 6 with `b = 2`, 1 to 8 with
`b = 3` and 5 to 15 with `b = 4`, and 16 is a paid successor of 2 with
`b = 4`. Altogether u is reached with at most
`2 + D + sum_I |Delta_I| <= 2 + B + eta H` paid moves. ∎

## 8. The equivalences (clause (d))

The four assertions are:

- (i) there are `C, gamma > 0` with `phi(m) <= C m^(-gamma)` for every
  integer `m >= 1`;
- (ii) there are `C, gamma > 0` with `phi(M_k) <= C M_k^(-gamma)` for
  every `k >= 0`;
- (iii) there is `A > 1` with `M_k <= A^(k+1)` for every `k >= 0`;
- (iv) there are `C, gamma > 0` with
  `phi(M_(2^r)) <= C M_(2^r)^(-gamma)` for every `r >= 0`.

**(i) implies (ii) implies (iv).** Each is a restriction of the one
before.

**(iv) implies (iii).** Suppose (iii) fails. Then
`ln M_k / (k + 1)` is unbounded. For `k >= 1` let K be the least power
of 2 that is at least k; then `K < 2k` and `M_K >= M_k`, so
`s_K = ln M_K / (K + 1)` is unbounded along powers of 2. Put
`u = M_K` and `p = K + 1`. Lemma 6.1 gives

    -ln phi(u) <= -ln kappa + (ln 4 + 44 pi^2) p + p ln(3 + 33 s_K),

because `2L/p <= 2/p + 33 s_K`. Divided by `ln u = s_K p`, the right
side tends to 0 along a sequence with `s_K` tending to infinity. On
that sequence `M_K` tends to infinity, by Lemma 2.2, so (iv) fails.

**(iii) implies (i).** Suppose (i) fails. Then there are integers u
tending to infinity with `a = -ln phi(u) = o(ln u)`: otherwise
`a >= delta ln u` for some `delta > 0` and all large integers u, which
is (i). With H as in Lemma 7.2, `a = o(H)`. Put
`B = ceil(sqrt(H (1 + a)))`, so that `B = o(H)` and `B/(1 + a)` tends
to infinity; then (A) holds for large u. Since
`sum_(s<=B) binomial(H, s) <= (eH/B)^B`, the logarithm of the left side
of (B) without its last factor is `o(H)`, and so is `a`. So (B) holds
with some `eta = eta(u)` tending to 0. Lemma 7.2 puts u in `R_k` with
`k <= 2 + B + eta H = o(ln u)`. Under (iii),
`ln u <= ln M_k <= (k + 1) ln A`, which is false for large u. So (iii)
fails.

The bound on the binomial sum: for `1 <= B <= H`,
`(B/H)^B sum_(s<=B) binomial(H, s) <= (1 + B/H)^H <= e^B`. ∎

No one of the four assertions is proved here.

**Remark 8.1 (free moves and the valuation).** A paid move from x to y
has `9x <= 8y + 44 <= 52y` and `8y <= 81x + 44 <= 125x`. So a walk from
1 with k paid moves and t free moves ends at a state u with

    (9/52)^k (27/8)^t <= u <= (125/8)^k (27/8)^t.

Hence (iii) holds exactly when there is a constant c with
`t <= c (k + 1)` on every walk. A free move lowers `v_2` by 3, and the
walk starts at 1, so its paid moves raise `v_2` by `3t + v_2(u)` in
total. Assertion (iii) therefore says that k paid moves gain at most a
constant times `k + 1` in 2-adic valuation.

## 9. The finite values (clause (e))

**Certificate.** By Lemma 2.1 the sets `R_0, ..., R_6` are computed
exhaustively. Their sizes are 1, 16, 184, 2097, 24153, 280639 and
3279963, and their largest elements are the first seven values of
clause (e).

For `M_7`: an element of `R_7` outside `R_6` is a free descendant
`y (27/8)^f` of a paid successor y of some x in `R_6`, with
`y <= (81 M_6 + 44)/8`. If `f <= 2` it is at most
`729 (81 M_6 + 44) / 512 < 9286060974642`, an integer comparison. If
`f >= 3` then 512 divides y. The paid successors of x for one b are at
most 12 consecutive integers, so they hold at most one multiple of 512.
The program takes that multiple, for every x in `R_6` and every b,
makes all its free moves, and finds the largest end
`9286060974642`.

For `8 <= k <= 14` the statement gives a lower bound, by a walk with k
paid moves that the program replays. From `k = 13`,
`70^14 < 70009623362344166281288449`, so (iii) fails for every
`A <= 70`.

## 10. What the proof does not give

- **None of (i) to (iv).** The growth of `M_k` is open in both
  directions. Remark 4.3 is the only upper bound proved on this page,
  and the walks of clause (e) the only lower bounds.
  [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (a) improves the upper bound to ln ln M_k = o(k)]],
  with constants that are not effective. That is still far from (iii).
- **No converse.** Proposition 4.1 is one-way. The explicit form of L984
  is not known to give (iii): the game has many more walks than there
  are orbits, since a paid move may land on any integer of an interval.
- **No improvement of the floor on this page.** Here the unconditional
  consequence of Proposition 3.2 is Remark 4.3. With the bound of
  L13512 (a), Proposition 3.2 gives L13512 (b): the floor of L983,
  every multiple of `ln t`, with a constant that is uniform in the
  seed.
- **The seed must be a positive integer.** For `n = -1` every step is
  odd and `y_s = 0`, which is not a state. For a rational seed the
  scaled states of Proposition 3.2 are not integers when `s_i = 0`, and
  the free move fails: from `1/7`, three odd steps take `y` from `8/7`
  to `27/7`, and the rounded states 1 and 4 are not joined by a free
  move. For `3x - 1` and `5x + 1` Lemma 3.1 has no analogue with the
  multiplier `27/8`.
