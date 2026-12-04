---
name: theory/g1_tower/L13495_h1_residence_exponent/_proof
desc: |
  Proof of the H1 residence exponent: three facts that hold on every
  orbit (the product formula with its congruence, the run law, the pd
  count on an interval), a price bound for parity windows under a product
  law with an all-one atom, the collision of distinct windows, and the
  limit; then the remark on the weight of the score, a finite lemma that
  would give the quadratic statement, and a formal word on which H1 holds.
tags: []
sources: []
created: 2026-11-29T09:14:54Z
updated: 2026-12-04T02:11:22Z
---

# theory/g1_tower/L13495_h1_residence_exponent/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim's result and no published theorem: every ingredient is
proved here in the form the proof needs. Section 10 names where the
corpus already holds each ingredient, and section 11 checks the one
published statement this page mentions.

## 1. Conventions and constants

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive
integers. Fix `n >= 1` and write `x_t = T^t(n)`, `w_t = x_t mod 2` (the
parity word of the orbit), `d_t = v2(x_t + 1)` (the checkpoint depth) and

    D_t = D3(x_t) = max_{h >= 0} (3 d_(t+h) - 2h).

Lemma 3 shows that the maximum is attained. A time t is **pd**
(present-dominated) when `D_t = 3 d_t`. For a set Y of times, `#pd(Y)` is
the number of pd times in Y and `O(Y)` is the number of t in Y with
`w_t = 1`. An **interval** of times is `[a, a+N) = {a, ..., a+N-1}`, or
in closed form `[a, c] = {a, ..., c}`.

The orbit is **divergent** when `x_t -> infinity`. It satisfies **H1**
when for every integer `V >= 0` there is K such that every pd time
`t >= K` has `d_t > V`. These are the definitions in the statement of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527, which fixes D3, pd times and the tending horn H1]].

For real `X >= 1`, `R_n(X)` is the largest integer `N >= 0` such that
`x_s, ..., x_(s+N-1)` are all at most X for some `s >= 0`. Section 5
shows that it exists.

Logarithms are to base 2. Put

    alpha = log2 3,    p = 1/alpha,    q = (p - 2/5)/(3/5),
    l1 = -log2 q,      l0 = -log2(1 - q),
    H2(z) = -z log2 z - (1 - z) log2(1 - z),    s* = (3/5) H2(q).

*Elementary facts.* (E1) `3^5 < 2^8` and `3^7 > 2^10` give
`10/7 < alpha < 8/5`. So `p > 5/8 > 2/5`, hence `q > 0`; `q < 1` because
`p < 1`; and `q < 1/2`, because `q < 1/2` means `p < 7/10`, that is
`alpha > 10/7`. So `l1 > l0 > 0`. (E2) Since `p - 2/5 = (3/5) q` and
`1 - p = (3/5)(1 - q)`,

    (p - 2/5) l1 + (1 - p) l0 = (3/5) (q l1 + (1 - q) l0)
                              = (3/5) H2(q) = s*.

Numerically `p = 0.6309297535...`, `q = 0.3848829226...`,
`H2(q) = 0.9614177966...`, `s* = 0.5768506779...` and
`1/s* = 1.7335508792...`; the evidence encloses each.

## 2. Three facts that hold on every orbit

**Lemma 1 (product formula).** For every interval `Y = [a, a+N)` of
times,

    (1.1)   x_(a+N) = x_a 3^(O(Y)) 2^(-N) *
                      prod_{t in Y, w_t = 1} (1 + 1/(3 x_t)).

Consequently:

- (a) If every `x_t` with t in Y is at most X, then
  `alpha O(Y) <= N + log2((3X + 1)/2)`.
- (b) For a binary word `u = (u_0, ..., u_(L-1))` with `|u|_1` ones, put
  `C_u = sum_{i<L} u_i 2^i 3^(u_(i+1) + ... + u_(L-1))`. If a positive
  integer y has parity word u over L steps, that is, `T^i(y)` has parity
  `u_i` for `0 <= i < L`, then `2^L T^L(y) = 3^(|u|_1) y + C_u`. Two
  positive integers with the same parity word of length `L >= 1` are
  congruent modulo `2^L`.
- (c) If the orbit is divergent, then for every `eps > 0` there is an
  integer `t_eps` such that for every interval Y as in (a),
  `alpha O(Y) >= N - log2 X - t_eps log2(4/3) - eps N`.

*Proof.* An even step gives `x_(t+1) = x_t / 2`, and an odd step gives
`x_(t+1) = (3 x_t + 1)/2 = (3/2) x_t (1 + 1/(3 x_t))`; the product over Y
is (1.1).

(a) The product in (1.1) is at least 1, `x_a >= 1`, and
`x_(a+N) = T(x_(a+N-1)) <= (3X + 1)/2`. Take logarithms in (1.1).

(b) Let `y_i = T^i(y)`, let `O_i` be the number of ones among
`u_0, ..., u_(i-1)`, and let `C_0 = 0`, `C_(i+1) = 3 C_i + 2^i` when
`u_i = 1` and `C_(i+1) = C_i` when `u_i = 0`. Then
`2^i y_i = 3^(O_i) y + C_i` for every `i <= L`, by induction: an even step
gives `2^(i+1) y_(i+1) = 2^i y_i`, and an odd step gives
`2^(i+1) y_(i+1) = 3 (2^i y_i) + 2^i`. Unrolling the recursion, each term
`2^i` with `u_i = 1` is multiplied by 3 once for every later one, so
`C_L = C_u`. If y and y' have the same word u, subtracting the two
identities gives `2^L (T^L(y) - T^L(y')) = 3^(|u|_1) (y - y')`. So `2^L`
divides `3^(|u|_1) (y - y')`, and since 3 is odd it divides `y - y'`.

(c) By (1.1),

    alpha O(Y) = N + log2(x_(a+N) / x_a) -
                 sum_{t in Y, w_t = 1} log2(1 + 1/(3 x_t)),

with `x_(a+N) >= 1` and `x_a <= X`. Since `x_t -> infinity`, there is
`t_eps` with `log2(1 + 1/(3 x_t)) <= eps` for all `t >= t_eps`. Each of
the at most `t_eps` terms with `t < t_eps` is at most `log2(4/3)`, because
`x_t >= 1`, and the other terms number at most N. ∎

**Lemma 2 (run law).** If `x_t` is even, then `d_t = 0`. If `d_t >= 1`,
write `x_t + 1 = 2^(d_t) m` with m odd. Then
`x_(t+s) + 1 = 3^s 2^(d_t - s) m` for `0 <= s <= d_t`. So
`w_t = ... = w_(t + d_t - 1) = 1`, and `d_(t+1) = d_t - 1` when `x_t` is
odd.

*Proof.* If `x_t` is even, `x_t + 1` is odd. For odd x,
`T(x) + 1 = (3x + 3)/2 = (3/2)(x + 1)`. If
`x_(t+s) + 1 = 3^s 2^(d_t - s) m` with `s < d_t`, then `x_(t+s) + 1` is
even, so `x_(t+s)` is odd and
`x_(t+s+1) + 1 = 3^(s+1) 2^(d_t - s - 1) m`. At `s = 1` the odd factor
is `3m`, so `d_(t+1) = d_t - 1`. ∎

**Lemma 3 (pd count on an interval).** (i) The maximum defining `D_t`
is attained, and `0 <= D_t <= 3 log2(x_t + 1)`. (ii)
`D_t = max(3 d_t, D_(t+1) - 2)`, and the increment `D_t + 2 - D_(t+1)`
lies in `[0, 5]` when t is pd and is 0 when t is not. (iii) For every
interval `Y = [a, a+N)` on which every `x_t` is at most X,

    (3.1)   5 #pd(Y) >= 2N - 3 log2((3X + 3)/2).

No hypothesis on the orbit is used.

*Proof.* (i) For odd x, `T(x) + 1 = (3/2)(x + 1)`; for even x,
`T(x) + 1 = x/2 + 1 <= (3/2)(x + 1)`. So
`x_(t+h) + 1 <= (3/2)^h (x_t + 1)`. Since `2^(d_(t+h))` divides
`x_(t+h) + 1`,

    3 d_(t+h) - 2h <= 3 log2(x_t + 1) - (2 - 3 log2(3/2)) h,

and `2 - 3 log2(3/2) = 5 - 3 alpha > 0` by (E1). The terms tend to minus
infinity, so the maximum is attained. It is at most `3 log2(x_t + 1)`,
and at least the term `h = 0`, which is `3 d_t >= 0`.

(ii) The terms with `h >= 1` are the terms of `D_(t+1)`, each lowered
by 2. So `D_t = max(3 d_t, D_(t+1) - 2)`, and the increment
`D_t + 2 - D_(t+1)` is at least 0. If t is not pd, then `D_t > 3 d_t`, so
`D_t = D_(t+1) - 2` and the increment is 0. If t is pd and `x_t` is odd,
then `D_t = 3 d_t` and, by Lemma 2, `D_(t+1) >= 3 d_(t+1) = 3 d_t - 3`, so
the increment is at most 5. If t is pd and `x_t` is even, then `d_t = 0`,
`D_t = 0` and the increment is `2 - D_(t+1) <= 2`.

(iii) Summing (ii) over Y telescopes:

    5 #pd(Y) >= sum_{t in Y} (D_t + 2 - D_(t+1)) = 2N + D_a - D_(a+N).

Here `D_a >= 0`, and `D_(a+N) <= 3 log2(x_(a+N) + 1)` by (i), with
`x_(a+N) = T(x_(a+N-1)) <= (3X + 1)/2`. ∎

## 3. The coding law and the coding inequality

Fix an integer `r >= 1` and a real y with `0 < y < 1/2`. Put
`e1 = -log2 y` and `e0 = -log2(1 - y)`, so `e1 > e0 > 0`; at `y = q` these
are `l1` and `l0`. For a binary block z of length r with `|z|_1` ones put

    Q(z) = (1/2) [z = 1^r] + (1/2) y^(|z|_1) (1 - y)^(r - |z|_1),

where `[z = 1^r]` is 1 when z is the all-one block and 0 otherwise. Over
the `2^r` blocks the first terms sum to 1/2 and the second terms sum to
`(1/2)(y + 1 - y)^r = 1/2`, so Q is a probability law. Since `Q(z) >= 1/2`
when `z = 1^r`, and `Q(z) >= (1/2) y^(|z|_1) (1 - y)^(r - |z|_1)` always,

    (P)   -log2 Q(z) <= 1 + [z != 1^r] (|z|_1 e1 + (r - |z|_1) e0).

For L a multiple of r, the **product law** of a word W of length L is
`P(W) = prod_j Q(W_j)`, over the L/r consecutive blocks `W_j` of length r
that start at the first letter of W. It is positive, and it sums to 1
over the `2^L` words of length L.

**Lemma 4 (coding inequality).** If `W_1, ..., W_M` are distinct words of
length L, then `sum_i -log2 P(W_i) >= M log2 M`.

*Proof.* `sum_i P(W_i) <= 1`, since the words are distinct. log2 is
concave, so by Jensen's inequality

    (1/M) sum_i log2(M P(W_i)) <= log2((1/M) sum_i M P(W_i))
                                = log2(sum_i P(W_i)) <= 0.

Rearranged, this is the claim. ∎

## 4. The price bound and the collision bound

From here on the orbit is divergent and satisfies H1. Fix `r >= 1`. H1
with `V = r - 1` gives K such that every pd time `t >= K` has `d_t >= r`.
So the number

    c_r = #{t >= 0 : t is pd and d_t < r}

is at most K, and finite. It depends on the orbit and on r.

**Lemma 5 (price bound).** Let r and y be as in section 3. Let
`[b, b+N)` be an interval on which every `x_t` is at most X, let L be a
multiple of r with `L <= N`, put `M = N - L + 1`, and let
`W_s = (w_s, ..., w_(s+L-1))` for s in `S = [b, b+N-L]`, a closed
interval of M times. Then

    (5.1)   sum_{s in S} -log2 P(W_s) <= M L (1/r + s(y)) + L E,

    s(y) = (p - 2/5) e1 + (1 - p) e0,
    E    = p (e1 - e0) log2((3X + 1)/2) +
           e1 ((3/5) log2((3X + 3)/2) + c_r).

*Proof.* Write `z_t = (w_t, ..., w_(t+r-1))` and `J = L/r`. The blocks of
`W_s` are `z_(s + jr)` for `0 <= j < J`. So, with
`S_j = S + jr = [b + jr, b + jr + N - L]`,

    sum_{s in S} -log2 P(W_s) = sum_{j<J} sum_{t in S_j} -log2 Q(z_t).

Each `S_j` has M elements. For `0 <= i < r` the shifted set `S_j + i` is
an interval of M times inside `[b, b+N)`: its last element is at most
`b + (J-1) r + (r-1) + N - L = b + N - 1`.

Fix j. Let `A_j` be the number of t in `S_j` with `z_t = 1^r`, and let
`U_j = sum_{t in S_j} |z_t|_1`. The t in `S_j` with `z_t != 1^r` number
`M - A_j`; their blocks carry `U_j - r A_j` ones and `rM - U_j` zeros.
Summing (P) over `S_j`,

    (5.2)   sum_{t in S_j} -log2 Q(z_t)
                <= M + (U_j - r A_j) e1 + (rM - U_j) e0
                 = M + rM e0 + (e1 - e0) U_j - r e1 A_j.

*Ones.* `U_j = sum_{i<r} O(S_j + i)`, and each `S_j + i` is an interval of
M times with values at most X. By Lemma 1(a),

    (5.3)   U_j <= r p (M + log2((3X + 1)/2)).

*All-one blocks; the one use of H1.* A pd time t in `S_j` with
`d_t >= r` has `z_t = 1^r`, by Lemma 2. At most `c_r` pd times have
`d_t < r`. By Lemma 3(iii) on the interval `S_j`,

    (5.4)   A_j >= #pd(S_j) - c_r
                >= (2/5) M - (3/5) log2((3X + 3)/2) - c_r.

*Combination.* `e1 - e0 > 0` and `e1 > 0`, so the upper bound (5.3) and
the lower bound (5.4) may be inserted in (5.2):

    sum_{t in S_j} -log2 Q(z_t)
        <= M + rM e0 + rM p (e1 - e0) - rM (2/5) e1 + r E
         = M + rM ((p - 2/5) e1 + (1 - p) e0) + r E
         = M (1 + r s(y)) + r E.

Summing over the J = L/r offsets gives (5.1). ∎

At `y = q`, `s(q) = s*` by (E2), and (5.1) reads
`sum_{s in S} -log2 P(W_s) <= M L (1/r + s*) + L E`.

**Proposition 6 (collision bound).** Let `X >= 1`,
`B = ceil(log2(X + 1))` and `L = r ceil(B/r)`. Let `[b, b+N)` be an
interval on which every `x_t` is at most X, with `N >= L`, and put
`M = N - L + 1`. Then, with E as in Lemma 5 at `y = q`,

    (6.1)   log2 M <= L (s* + 1/r) + (L/M) E.

*Proof.* A divergent orbit takes distinct values: if `x_i = x_j` with
`i < j`, the orbit is periodic from time i on, hence bounded. Let s and
s' be in S with `W_s = W_(s')`. These are the parity words of length L of
`x_s` and `x_(s')`, so `x_s ≡ x_(s') (mod 2^L)` by Lemma 1(b). Both values
lie in `[1, X]`, so `|x_s - x_(s')| < X < 2^B <= 2^L`. Hence
`x_s = x_(s')` and `s = s'`. So the M words `W_s` are distinct, and
Lemma 4 with Lemma 5 at `y = q` gives
`M log2 M <= M L (1/r + s*) + L E`. Divide by M. ∎

## 5. Proof of the claim

*`R_n(X)` exists.* `N = 0` qualifies. If `x_s, ..., x_(s+N-1)` are all
at most X, they are N distinct positive integers at most X, so `N <= X`.
So `R_n(X)` is the largest element of a nonempty set of integers in
`[0, X]`. Since `x_0 = n`, `R_n(X) >= 1` for `X >= n`.

*Clause (a).* Fix `eps > 0` and put `r = ceil(2/eps)`, so
`1/r <= eps/2`. Suppose that no `X_0` has the property in (a). Then
there are reals `X_i >= 1` with `X_i -> infinity` and
`R_n(X_i) >= X_i^(s* + eps)`. Let `N_i = R_n(X_i)`, let `[b_i, b_i + N_i)`
be an interval on which every value is at most `X_i`, and let `B_i`,
`L_i` and `M_i` be as in Proposition 6. Since `X_i + 1 <= 2 X_i`,
`B_i < log2(X_i + 1) + 1 <= log2 X_i + 2`, so
`L_i < B_i + r <= log2 X_i + 2 + r`. As `N_i >= X_i^(s* + eps)` while
`L_i` grows only logarithmically, `N_i >= 2 L_i` for large i, and then
`M_i = N_i - L_i + 1 > N_i/2`. Also `(3X + 1)/2 <= (3X + 3)/2 <= 3X` for
`X >= 1`, so `E <= K_1 log2(3 X_i) + l1 c_r` with
`K_1 = p (l1 - l0) + (3/5) l1`. Proposition 6 gives, for large i,

    (s* + eps) log2 X_i - 1 <= log2(N_i / 2) < log2 M_i
        <= (log2 X_i + 2 + r)(s* + eps/2) +
           2 (log2 X_i + 2 + r)(K_1 log2(3 X_i) + l1 c_r) *
             X_i^(-(s* + eps)).

The last term tends to 0, so

    (eps/2) log2 X_i <= 1 + (2 + r)(s* + eps/2) + o(1),

which fails for large i. So some `X_0` has `R_n(X) <= X^(s* + eps)` for
every `X >= X_0`.

For `X >= max(X_0, n, 2)` this gives
`0 <= log2 R_n(X) / log2 X <= s* + eps`; as eps is arbitrary, the limsup
is at most s*. Conversely, if the limsup is at most s*, then for every
`eps > 0` the ratio is at most `s* + eps` beyond some `X_0 >= 2`, which is
`R_n(X) <= X^(s* + eps)`. ∎

*Clause (b).* Fix `eps > 0`, take `X_0` from (a), and put
`L_0 = R_n(X_0)`. Let `L >= L_0` and `s >= 0`, and let Z be the largest of
`x_s, ..., x_(s+L)`. If `Z <= X_0`, these `L + 1 > R_n(X_0)` values would
form a run of values at most `X_0` longer than `R_n(X_0)`. So `Z > X_0`,
and `L + 1 <= R_n(Z) <= Z^(s* + eps)`. ∎

## 6. Where each hypothesis enters

- H1 enters once, in (5.4), through the finiteness of `c_r`. Lemmas 1(a),
  1(b), 2, 3 and 4 hold on every orbit, and so do (5.2) and (5.3).
- Divergence enters through the distinct values: in Proposition 6 and in
  the existence of `R_n(X)`. Lemma 1(c) also uses it, but the proof of
  the claim does not use Lemma 1(c); section 8 does.
- `X_0` and `L_0` depend on the orbit through `c_r`, which H1 bounds only
  by its index K. The bound is not effective.
- `q < 1/2` lets the combination step use only the upper bound (5.3) on
  the number of ones.
- *Why q.* For `0 < y < 1/2`,
  `s(y) = (3/5) (q e1 + (1 - q) e0) >= (3/5) H2(q) = s*` by Gibbs'
  inequality, with equality exactly at `y = q`. So q is the best
  parameter for this proof.

## 7. Remark: the weight of the score

The pd condition compares `3 d_(t+h) - 2h`, that is `(3/2) d - h`, so its
weight on the depth is 3/2. This section records what the same proof
gives with another weight. It is a statement about the method under a
hypothesis that is not known to hold on any orbit, not a result about
orbits.

For a real mu with `alpha - 1 < mu < 1/(alpha - 1)` put

    D^mu_t = max_{h >= 0} (mu d_(t+h) - h),

and call t **mu-dominated** when `D^mu_t = mu d_t`. At `mu = 3/2`,
`D^mu_t = D_t / 2`, and the mu-dominated times are the pd times. Let
**H1_mu** be H1 with mu-dominated times in place of pd times. Put
`f_mu = 1/(1 + mu)` and

    g(f) = (1 - f) H2((p - f)/(1 - f))    for 0 <= f < p.

**Remark.** Every divergent orbit satisfying H1_mu has
`limsup_{X -> infinity} log2 R_n(X) / log2 X <= g(f_mu)`. At `mu = 3/2`,
`f_mu = 2/5` and `g(2/5) = s*` by (E2): this is clause (a).

*Derivation.* The proof of sections 2 to 5 goes through with four
changes.

1. Lemma 3. `mu d_(t+h) - h <= mu log2(x_t + 1) - (1 - mu log2(3/2)) h`,
   and `mu log2(3/2) = mu (alpha - 1) < 1`. So the maximum is attained
   and `0 <= D^mu_t <= mu log2(x_t + 1)`. Also
   `D^mu_t = max(mu d_t, D^mu_(t+1) - 1)`, and the increment
   `D^mu_t + 1 - D^mu_(t+1)` is 0 off the mu-dominated times, at most
   `mu d_t + 1 - mu (d_t - 1) = 1 + mu` at an odd mu-dominated time, and
   at most 1 at an even one. Telescoping as in (3.1), for an interval Y
   of N times with values at most X, the number of mu-dominated times in
   Y is at least `f_mu N - f_mu mu log2((3X + 3)/2)`.
2. In (5.4), `c_r` counts the mu-dominated times of depth below r,
   finite by H1_mu, and the bound becomes
   `A_j >= f_mu M - f_mu mu log2((3X + 3)/2) - c_r`. The constant E
   changes accordingly: its term `(3/5) log2((3X + 3)/2)` becomes
   `f_mu mu log2((3X + 3)/2)`.
3. In the combination step the coefficient of `rM` becomes
   `(p - f_mu) e1 + (1 - p) e0`. Take `y = q_mu = (p - f_mu)/(1 - f_mu)`.
   Since `p - f_mu = (1 - f_mu) q_mu` and `1 - p = (1 - f_mu)(1 - q_mu)`,
   the coefficient is `(1 - f_mu) H2(q_mu) = g(f_mu)`.
4. The combination step needs `0 < q_mu < 1/2`. First, `q_mu > 0` means
   `f_mu < p`, that is `mu > alpha - 1`. Second, `mu < 1/(alpha - 1)`
   gives `f_mu > (alpha - 1)/alpha = 1 - p`, and `1 - p > 2p - 1` because
   `p < 2/3`, that is `alpha > 3/2`, which `3^2 > 2^3` gives. So
   `f_mu > 2p - 1`, which is `q_mu < 1/2`.

Lemmas 1, 2 and 4 and the distinctness step of Proposition 6 do not
involve the score. Section 5 is unchanged, with `g(f_mu)` in place of
s*. ∎

*The function g.* For `0 <= f < p` put `u = (p - f)/(1 - f)`, which lies
in `(0, p]`. Then `1 - u = (1 - p)/(1 - f)`,
`du/df = -(1 - p)/(1 - f)^2 = -(1 - u)/(1 - f)`, and
`H2'(u) = log2((1 - u)/u)`. So

    g'(f) = -H2(u) - (1 - u) log2((1 - u)/u) = log2 u < 0.

So g decreases strictly on `[0, p)`, from `g(0) = H2(p) = 0.9499555271...`
toward 0 as f tends to p. The evidence certifies
`g(2/5) = s* > 1/2 > g(1/2)`. So exactly one `f*` in `(2/5, 1/2)` has
`g(f*) = 1/2`; it is `f* = 0.4516320444...`, and `g(f) < 1/2` exactly
when `f > f*`. Put

    mu* = 1/f* - 1 = 1.2141918...

Then `g(f_mu) < 1/2` exactly when `mu < mu*`. The evidence checks
`alpha - 1 < mu* < 3/2 < 1/(alpha - 1)`.

*What the remark says.* For `alpha - 1 < mu < mu*`, an orbit as in the
remark has exponent below 1/2: with `eps` such that
`g(f_mu) + eps < 1/2`, clause (a) of the remark gives
`R_n(X) <= X^(g(f_mu) + eps)`, so `R_n(X) / sqrt(X) -> 0`, the quadratic
statement of section 8. For `mu <= 3/2` every pd time is mu-dominated:
t is pd exactly when `d_(t+h) - d_t <= 2h/3` for all `h >= 0`, t is
mu-dominated exactly when `d_(t+h) - d_t <= h/mu` for all `h >= 0`, and
`2h/3 <= h/mu`. So for these mu, H1_mu implies H1. Under H1 itself, at
weight 3/2, the method stops at s*. It would give the quadratic
statement if the weight could be lowered below `mu*`, which needs the
stronger hypothesis H1_mu.

## 8. The quadratic statement and a finite lemma

The **quadratic statement** is: every divergent orbit satisfying H1 has
`R_n(X) / sqrt(X) -> 0` as `X -> infinity`. It is open. Clause (a) gives
the exponent s*, which is above 1/2.

**Finite lemma (open).** There exist `eta > 0` and an integer `B_0` such
that for every integer `B >= B_0` the following holds. Put `X = 2^B`,
`r = 128` and `k = r floor(5B/(8r))`. For a binary word
`z = (z_0, ..., z_(k-1))` with `|z|_1` ones put
`C_z = sum_{i<k} z_i 2^i 3^(z_(i+1) + ... + z_(k-1))`. For words u and v
of length k, split their concatenation uv into `2k/r` consecutive blocks
a of length r and put

    P(uv) = prod_a [ (1/2) [a = 1^r] +
                     (1/2) (3/8)^(|a|_1) (5/8)^(r - |a|_1) ],
    J(u, v) = log2(2^k 3^(|u|_1) P(uv)).

Then at most `2^((1/2 - eta) B)` integers x with `1 <= x <= X` satisfy,
for some pair (u, v) with `J(u, v) >= (41/100) 2k`,

    2^k x ≡ C_u (mod 3^(|u|_1))   and   3^(|v|_1) x + C_v ≡ 0 (mod 2^k).

The lemma has no orbit hypothesis and no H1. It is open, and it could be
false. Both quantifiers matter. For `B < 205`, `floor(5B/1024) = 0`, so
`k = 0`: the words are empty, `P = 1`, `J = 0 >= 0`, and both congruences
are modulo 1, so all `2^B` integers pass and the bound fails. So the
lemma can hold only from some `B_0` on. And eta must not depend on B:
the proof below produces at least a fixed multiple of `2^(B/2)` passing
integers, which contradicts the bound only if eta is fixed.

**Proposition 7.** If the finite lemma holds, then every divergent orbit
satisfying H1 satisfies the quadratic statement.

*Proof.* Let eta and `B_0` be as in the lemma. Suppose that the orbit is
divergent and satisfies H1, and that there are `c > 0` and reals
`X_i -> infinity` with `R_n(X_i) >= c sqrt(X_i)`. Fix i and write
`X' = X_i`. Let `N = R_n(X')`, let `[b, b+N)` be an interval on which
every value is at most `X'`, and let `B = ceil(log2(X' + 1))`, `X = 2^B`,
`r = 128` and `k = r floor(5B/(8r))`. Then `X' < X`. Also
`X' + 1 > 2^(B-1)`, so `X' >= 2^(B-2)` once `B >= 2`, and
`N >= c 2^(B/2 - 1)`. Further `2k <= 5B/4`. For large i, `B >= B_0`,
`B >= 205` and `N >= 2k`.

*Midpoints.* Let `I_0 = [b + k, b + N - k]`, which has `M' = N - 2k + 1`
elements. For t in `I_0` put `u_t = (w_(t-k), ..., w_(t-1))`,
`v_t = (w_t, ..., w_(t+k-1))` and `j_t = |u_t|_1`. Lemma 1(b) for
`y = x_(t-k)` and the word `u_t` gives
`2^k x_t = 3^(j_t) x_(t-k) + C_(u_t)`, so
`2^k x_t ≡ C_(u_t) (mod 3^(j_t))`. Lemma 1(b) for `y = x_t` and the word
`v_t` gives `2^k x_(t+k) = 3^(|v_t|_1) x_t + C_(v_t)`, so
`3^(|v_t|_1) x_t + C_(v_t) ≡ 0 (mod 2^k)`. The values `x_t` are distinct
(section 4) and lie in `[1, X]`.

*The mean of J.* Write `J_t = J(u_t, v_t) = k + alpha j_t + log2 P(u_t v_t)`.
The word `u_t v_t` is the window of length 2k that starts at `t - k`;
its length is a multiple of `r = 128`, and `P(u_t v_t)` is its product
law in the sense of section 3 with `y = 3/8`. Since `3/8 < 1/2` and
`2k <= N`, Lemma 5 gives

    sum_{t in I_0} -log2 P(u_t v_t) <= 2k M' (1/128 + s(3/8)) + 2k E',

where `E'` is the E of Lemma 5 at `r = 128`, `y = 3/8` and the ceiling
`X'`. Next,
`sum_{t in I_0} j_t = sum_{i<k} O([b + i, b + i + M'))`, a sum of k
counts over intervals of `M'` times with values at most `X'`. Fix
`eps > 0`. Lemma 1(c) gives

    sum_{t in I_0} j_t >= k p (M' - log2 X' - t_eps log2(4/3) - eps M').

Since `alpha p = 1`, the mean of `J_t / (2k)` over `I_0` is at least

    1 - pi - eps/2 - (log2 X' + t_eps log2(4/3)) / (2 M') - E'/M',

    pi = 1/128 + (p - 2/5) log2(8/3) + (1 - p) log2(8/5) = 0.58484...

The evidence certifies `pi < 59/100`. Take `eps = 59/100 - pi`. As i
grows, `M' >= c 2^(B/2 - 1) - 5B/4` grows exponentially in B, while
`log2 X'` and `E'` grow at most linearly in B. So for large i the mean
of `J_t / (2k)` is at least `41/100 + delta`, with
`delta = (59/100 - pi)/4 > 0`.

*A fixed share passes.* `j_t <= k` and `P <= 1`, so
`J_t / (2k) <= (1 + alpha)/2`. Let phi be the share of t in `I_0` with
`J_t >= (41/100) 2k`. The mean of `J_t / (2k)` is at most
`(41/100)(1 - phi) + ((1 + alpha)/2) phi`, so

    phi >= delta / ((1 + alpha)/2 - 41/100) >= delta,

since `0 < (1 + alpha)/2 - 41/100 < 1` by (E1).

*Contradiction.* The t in `I_0` with `J_t >= (41/100) 2k` give at least
`delta M'` distinct integers `x_t` in `[1, X]`, each satisfying both
congruences with the pair `(u_t, v_t)`. And
`delta M' >= delta (c 2^(B/2 - 1) - 5B/4)`, which exceeds
`2^((1/2 - eta) B)` for large B. Since `B >= B_0` for large i, this
contradicts the finite lemma. ∎

**Remark (reported; not part of the proof).** *Report, not derived
here.* No second reader has read the arguments behind this remark;
only their author's text stands behind them. They are not part of the
proof of the claim, and the claim's standing does not cover them. Call
an integer x in `[1, X]` **passing** when it satisfies the two
congruences of the finite lemma for some pair (u, v) with
`J(u, v) >= (41/100) 2k`. The report has three statements.

- For `B = 8k/5`, with k a multiple of `128 * 800`, at least
  `2^((0.41025618... - o(1)) B)` integers in `[1, X]` are passing. So
  the finite lemma can hold only with `eta <= 0.08974...`. The family
  does not refute the lemma.
- For one divergent orbit satisfying H1, the quadratic statement is
  equivalent to this: in an interval of the orbit with values at most
  `2^B`, the times t at which `x_t` is passing with its own pair
  `(u_t, v_t)` number `o(2^(B/2))`, uniformly in the interval.
- The passing integers whose pair has `alpha |u|_1 <= 0.61 k`, and
  those whose pair has `|u|_1 >= 7k/8`, are fewer than `2^(B/2)` by a
  power, without the lemma. So the finite lemma follows from its
  restriction to the pairs between these two ranges.

[[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|A research page gives the three arguments, in its section on the finite lemma of this claim]].

## 9. A formal word on which H1 holds

This section concerns binary words, not orbits; whether the word below
is the parity word of an integer is not considered. The remark at the
end of this section reports an argument, not derived on this page,
that it is not. It supplies the
evidence with a word on which the H1 step of (5.4) can be exercised,
since H1 fails on every orbit a computer can follow.

*Positional notions.* For a binary word `w = (w_0, w_1, ...)` let `v_t`
be the number of consecutive ones starting at position t, and
`sigma_t = 3 v_t - 2t`. When `sigma_t -> -infinity`, call t pd when
`sigma_t >= sigma_u` for every `u > t`, and say that w satisfies H1 when
for every V there is K such that every pd position `t >= K` has
`v_t > V`. On an orbit, Lemma 2 gives `v_t = d_t` (the run of odd values
from t has length `d_t`), and `D_t = 2t + max_{u >= t} sigma_u`, so these
are the notions of section 1.

*The word.* Fix a base depth `D0`, and put `beta = 39/20` and
`gamma = 100 (alpha - 1)/(100 - 37 alpha)`. For `i >= 1` let

    d_i = D0 + floor(sqrt(log2(i + 1))),    S_i = d_1 + ... + d_i,
    M_0 = 0,
    M_i = floor(((alpha - 1) S_i - beta log2(i + 1)) / (100 - 37 alpha)),
    m_i = M_i - M_(i-1).

A **cell** is a 0, then any 98 letters of which exactly 37 are ones, then
a 0. Segment i is the run `1^(d_i)` followed by `m_i` cells (its **gap**),
and the word is segment 1, segment 2, and so on. Let `s_i` be the position
where segment i starts, `g_i = 100 m_i` the length of its gap, and

    Delta_i = 3 d_(i+1) - 2 g_i.

*Why this schedule.* After i segments the word has `S_i + 37 M_i` ones and
`S_i + 100 M_i` letters, so `log2(3^(ones) / 2^(letters))` is
`(alpha - 1) S_i - (100 - 37 alpha) M_i`. By the floor in `M_i` this
lies in `[beta log2(i + 1), beta log2(i + 1) + 100 - 37 alpha)`. That
growth of the multiplier is the reason for the choice; nothing below
uses it, and no other property of the word, such as its block entropy,
is claimed here.

**Proposition 8.** Let `D0 = 4000`. For every choice of the cells,
`m_i >= 56` and `Delta_i > 484` for every i; no position in a gap is pd;
and a position t of the run of segment i is pd exactly when its depth
`v_t` (the number of ones from t to the end of the run) satisfies
`5 v_t >= Delta_i`. So every pd position has depth at least 97, the least
pd depth in segment i is at least `((3 - 2 gamma) d_i - 200)/5`, which
tends to infinity, and the word satisfies H1 with no pd position of
depth below 97.

*Proof.* *Schedule.* Put
`Y_i = ((alpha - 1) S_i - beta log2(i + 1)) / (100 - 37 alpha)` and
`Y_0 = 0`, so that `M_i = floor(Y_i)` and `Y_i - 1 < M_i <= Y_i`. Then
`Y_i - Y_(i-1) - 1 < m_i < Y_i - Y_(i-1) + 1`, with

    Y_i - Y_(i-1) = ((alpha - 1) d_i - beta log2((i + 1)/i))
                    / (100 - 37 alpha)

and `0 < log2((i + 1)/i) <= 1`. Since
`(alpha - 1)/(100 - 37 alpha) = gamma/100`,

    (gamma/100) d_i - beta/(100 - 37 alpha) - 1
        < m_i < (gamma/100) d_i + 1.

The evidence certifies
`(gamma/100) 4000 - beta/(100 - 37 alpha) - 1 > 55`, so `m_i >= 56`
because `d_i >= 4000`; and `g_i < gamma d_i + 100`. For
`y_1 = log2(i + 2)` and `y_0 = log2(i + 1)`,
`sqrt(y_1) - sqrt(y_0) <= sqrt(y_1 - y_0) <= 1`, so the integer parts
of the square roots differ by 0 or 1, and `d_(i+1)` is `d_i` or
`d_i + 1`. With
`gamma < 3/2`, which `alpha < 8/5` gives (`gamma < 3/2` means
`311 alpha < 500`),

    Delta_i > 3 d_i - 2 gamma d_i - 200 = (3 - 2 gamma) d_i - 200
            >= (3 - 2 gamma) 4000 - 200 > 484,

the last step certified by the evidence.

*Scores.* The run of segment i occupies `[s_i, s_i + d_i)` and is followed
by a cell, which starts with 0 (`m_i >= 1`). So its position `s_i + j`
(`0 <= j < d_i`) has `v = d_i - j` and score `a_i - 5j`, where
`a_i = 3 d_i - 2 s_i`. A run of ones in a gap lies inside one cell,
between its two zeros, so it has at most 37 ones, and a gap position u
has `sigma_u <= 111 - 2u`.

*Anchor scores fall.* `s_(i+1) = s_i + d_i + g_i`, so
`a_(i+1) - a_i = 3 (d_(i+1) - d_i) - 2 (d_i + g_i) <= 3 - 2 d_i < 0`.

*Gap positions are beaten.* For u in the gap of segment i,
`u >= s_i + d_i`, so

    a_(i+1) - sigma_u >= 3 d_(i+1) - 2 (s_i + d_i + g_i) -
                         111 + 2 (s_i + d_i)
                       = Delta_i - 111 > 0.

So every position of segment `i' >= i + 1` scores at most `a_(i')`, which is
at most `a_(i+1)`, and every gap position of segment `i' >= i` scores less
than `a_(i'+1) <= a_(i+1)`. In particular `sigma_t -> -infinity`, since
the `a_i` fall by at least `2 d_i - 3 >= 7997` per segment, and pd
positions are defined.

*The pd positions.* A gap position u of segment i is not pd: it scores less
than `a_(i+1)`, the score at the later position `s_(i+1)`. For the run
position `s_i + j`, the later positions of its own run score less, and
every later position outside the run scores at most `a_(i+1)`, attained
at `s_(i+1)`. So `s_i + j` is pd exactly when `a_i - 5j >= a_(i+1)`. Now
`a_i - a_(i+1) = 5 d_i - 3 d_(i+1) + 2 g_i = 5 d_i - Delta_i`, so the
condition is `5 (d_i - j) >= Delta_i`, that is `5 v >= Delta_i` for the
depth `v = d_i - j`. The run's first position is pd, since
`Delta_i <= 3 d_i + 3 - 2 g_i < 5 d_i`. Every pd position has depth at
least `Delta_i / 5 > 484/5`, hence at least 97, and the least pd depth in
segment i is `ceil(Delta_i / 5) >= ((3 - 2 gamma) d_i - 200)/5`, which
tends to infinity with `d_i`. ∎

*At base depth 1000.* The same construction with `D0 = 1000` is the
control. There `(3 - 2 gamma) 1000 - 200` is negative, so the bound on
`Delta_i` gives nothing for the early segments. In its first 1500 segments
the evidence finds margins `Delta_i` at most 111 and pd positions of
depth at most 2. So on that word the H1 step "every pd position starts
the block `1^r`" fails already at `r = 3` in the first segments, where pd
positions of depth below 3 occur.

**Remark (reported; not part of the proof).** *Report, not derived
here.* No second reader has read the argument of this remark; only
its author's text stands behind it. It is not part of the proof of
the claim, and the claim's standing does not cover it. It uses the
finite-place rational Subspace theorem with two variables, which this
proof does not use, and a bound that a program computed in exact
integers. The program is not in the repository, and its figures were
not rerun.

The report says that, for every choice of the cells, at base depth
4000 and at base depth 1000, the word of this section is not the
parity word of the orbit of a positive integer under T. It rests on a
count. Call an **ordinary start** of a binary word of length L a
positive integer whose first L parity letters form the word. Take
`L = floor(4B/3)`, and consider words of length L made of runs of ones
and of cells, in `2^(o(B))` arrangements, in which every prefix has
the share `1/alpha` of ones and the share
`gamma/(100 (1 + gamma))` of cells, up to `o(B)`. Then the words with
an ordinary start in `[1, 2^B]` number at most
`2^((0.51268997... + o(1)) B)`. If the cells hold no four consecutive
ones, they number at most `2^((0.49849757... + o(1)) B)`. The computed
input is that two sums of two numerators `C_z` of independent uniform
cells z agree modulo `2^100` with probability at most `2^(-97.95)`,
and at most `2^(-97.25)` for cells with no four consecutive ones.

If the word were the parity word of the orbit of an integer `n >= 1`,
the orbit would have `x_t = t^(beta + o(1))`, by the schedule of the
word, so its values would be distinct. For a large N put
`B = ceil(log2(1 + max_{N <= t <= 2N} x_t))`, which is
`(beta + o(1)) log2 N`. The N values `x_t` with `N <= t < 2N` are
distinct ordinary starts in `[1, 2^B]` of the words of length L read
from these times, and these words are of the kind counted. So
`N <= 2^((0.51268997... + o(1)) B)`. But `N = 2^((1/beta - o(1)) B)`,
and `1/beta = 20/39 = 0.51282051...`.
[[research/g2_divergence/band_residence/l13495_records_words_finite_lemma|A research page gives the argument, in its section on the formal words of this claim]],
with the limit of the count: for these cells it cannot go below the
exponent `0.50868683...`, so it does not prove the quadratic
statement.

## 10. Relation to filed results

- Lemma 3(iii) is the telescoping that
  [[theory/g1_tower/L11125_present_dominated_density/_index|L11125]]
  carries out from time 0, where the endpoint is bounded by the growth
  envelope and the density is `kappa/5` with `kappa = 5 - 3 alpha`. Here
  the endpoint is bounded by the ceiling X instead, and the density on a
  confined interval is 2/5.
- Lemma 1(b) is one direction of the parity-class bijection, Lemma 1 of
  [[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]].
- *The constant of THEOREM D.* The page
  [[research/spine_potential/g1_tower_kill_l527/leads/corridor_family_dimension/_index|on corridor families]] has,
  in its THEOREM D, `rho* = (5 - 2 alpha)/(3 alpha)` and the limit
  `lam H2(rho*) / (lam + 1 - rho* alpha)` with `lam = alpha - 1`. Here
  `q = (1/alpha - 2/5)(5/3) = (5 - 2 alpha)/(3 alpha) = rho*`. The
  denominator is `alpha - q alpha = alpha (1 - q)`, and
  `1 - q = 5 (alpha - 1)/(3 alpha)`, so the limit is
  `(alpha - 1) H2(q) / (alpha (1 - q)) = (3/5) H2(q) = s*`. The evidence
  checks both identities numerically.

## 11. Published results

No published theorem is used. Lemma 1(b) is one direction of
[[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras's Theorem 1.2]],
which the library card holds at read status claims checked. As the card
and the held transcription state it, Theorem 1.2 says: for positive
integers n and m and a fixed positive integer k, `E_k(n) = E_k(m)` if
and only if `n ≡ m (mod 2^k)`, where T is the shortcut map of section 1
and `E_k(n) = (X_0(n), ..., X_(k-1)(n))` lists the parities of
`n, T(n), ..., T^(k-1)(n)`, the first letter being the parity of n
itself. Each hypothesis against its use here:

- *Positive integers.* The windows of Proposition 6 are the parity words
  of orbit values `x_s >= 1`, and those of section 8 of `x_(t-k) >= 1`
  and `x_t >= 1`.
- *The map and the encoding.* The map is T, and the word
  `W_s = (w_s, ..., w_(s+L-1))` is `E_L(x_s)`, starting with the parity
  of `x_s`.
- *k positive.* `L >= B >= 1` in Proposition 6, and `k >= 128` in
  section 8.

Only the direction from equal words to congruence is used, and Lemma
1(b) proves it, so the card's read status, under which the source proofs
were not audited, does not limit this proof. The citation is an
attribution.

## 12. What the evidence checks

[The evidence](evidence/main.py) encloses the constants of sections 1,
7, 8 and 9 in ball arithmetic. On real orbits it checks, exactly, Lemma
2, Lemma 3 (i)-(iii), the identity of Lemma 1(b) and the bound of Lemma
1(a) on every interval of each orbit prefix it reads, and the congruence
of Lemma 1(b) exhaustively for `L <= 12`. On stretches of real orbits it
checks (5.3) and both inequalities of (5.4) on every offset class, the
distinctness of the windows, Lemma 4 and (6.1), with `c_r` taken as the
number of pd times of depth below r in the stretch, since H1 fails on
real orbits. It checks the midpoint congruences of section 8 on real
orbits, and builds the formal word of section 9 at base depths 4000 and
1000.
It does not check the limits of section 5, Lemma 1(c), the reduction of
section 8, or the finite lemma, which is open.
