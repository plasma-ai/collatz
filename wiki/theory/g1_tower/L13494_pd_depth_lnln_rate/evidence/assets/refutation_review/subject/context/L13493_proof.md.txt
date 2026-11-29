---
name: theory/g1_tower/L13493_increasing_hop_window_count/_proof
desc: |
  Proof of the window count: the hop identity, the toll bound and the
  height bound, the window vector and its prefix sums, its height, the
  three-place product, bounded variation of the local exponents, a grid
  of fixed systems for Evertse and Ferretti's Theorem 3.1 with its
  hypotheses checked, and the independence of windows whose hops
  increase.
tags: []
sources: []
created: 2026-11-29T09:40:00Z
updated: 2026-11-29T11:44:49Z
---

# theory/g1_tower/L13493_increasing_hop_window_count/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim. It uses one published theorem, Theorem 3.1 of Evertse and
Ferretti (2013), as published; section 8 states it and checks each of
its hypotheses. Sections 1 to 7 and 9 to 11 are elementary.

## 1. Conventions

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. For a positive
integer x write `x_t = T^t(x)` and `y_t = x_t + 1`, so `y_t >= 2`. In
these coordinates an odd value gives `y_(t+1) = 3 y_t / 2` and an even
value gives `y_(t+1) = (y_t + 1)/2`. Put

    alpha = log2 3,    b = alpha - 1.

Since `3^5 = 243 < 256 = 2^8`, `alpha < 8/5` and `b < 3/5`. Here `log2`
is the base-2 logarithm, and `ln` and `exp` are natural. For a nonzero
integer y and a prime p, `v_p(y)` is the exponent of p in y,
`v2 = v_2`, `v3 = v_3`, and `|y|_p = p^(-v_p(y))`; `|y|_inf = |y|`.

**Odd runs.** Let x be odd, with `x + 1 = 2^d m`, m odd and `d >= 1`.
Then

    T^s(x) = 3^s 2^(d-s) m - 1    for 0 <= s <= d.

This holds at `s = 0`. If it holds at some `s < d`, the value is odd
because `d - s >= 1`, and T sends it to
`(3 (3^s 2^(d-s) m - 1) + 1)/2 = 3^(s+1) 2^(d-s-1) m - 1`. The values
for `s < d` are odd, and the value `3^d m - 1` at `s = d` is even.

**Anchors.** An anchor of the orbit of x is a time `c >= 0` with `x_c`
odd and either `c = 0` or `x_(c-1)` even. Its depth is
`d = v2(x_c + 1) >= 1`, its bank is the odd number `m = y_c / 2^d`, and
its exit is `e = c + d`. By the odd-run fact the times `c, ..., e - 1`
carry odd values, and `x_e = 3^d m - 1` is even.

**Windows.** Fix `k >= 1` and put `n = k + 1`. A window of k hops is a
positive integer x with anchors `c_0 < c_1 < ... < c_k` of its orbit.
Write `d_i`, `m_i` and `e_i` for the depth, bank and exit of `c_i`, and

    G_i = c_(i+1) - e_i,    K_i = G_i + d_(i+1)    (0 <= i < k),
    N = K_0 + ... + K_(k-1),    h = log2(x_(c_0) + 1) = d_0 + log2 m_0.

The times `c_i + 1, ..., e_i - 1` have odd predecessors and `x_(e_i)` is
even, so none of the times `c_i + 1, ..., e_i` is an anchor. Hence
`c_(i+1) >= e_i + 1` and `G_i >= 1`. The **stretch** of hop i is the
times `e_i, ..., c_(i+1) - 1`: `G_i` values, the first of them even. It
may contain whole runs of odd values. Let `o_i` be the number of odd
values in it, so `o_i <= G_i`, and put `D_i = d_i + o_i`.

The window is **admissible** when

    (W1)  2 G_i < 3 d_(i+1)    for every i < k,
    (W2)  N >= 100 h,
    (W3)  N >= 1000 n log2(2n).

By (W1), `5 G_i < 3 (G_i + d_(i+1)) = 3 K_i`. Summing over the `k >= 1`
hops,

    (W1')  G_0 + ... + G_(k-1) < (3/5) N.

## 2. The hop identity, the toll and the height bound

**The stretch map.** Each value of stretch i applies `y -> 3y/2` (odd)
or `y -> (y+1)/2` (even). After its first s values the composed map is
`y -> (3^(o(s)) y + A(s)) / 2^s`, where `o(s)` counts the odd values
among them, `A(0) = 0`, and

    A(s+1) = A(s) + 2^s    after an even value,
    A(s+1) = 3 A(s)        after an odd value,

because `((3^o y + A)/2^s + 1)/2 = (3^o y + A + 2^s)/2^(s+1)` and
`(3/2)(3^o y + A)/2^s = (3^(o+1) y + 3A)/2^(s+1)`. The first value is
even, so `A(1) = 1`. After that an even value adds the even number
`2^s` (`s >= 1`) and an odd value multiplies by 3. So
`A_i := A(G_i)`, the **toll** of hop i, is a positive odd integer.

**(T1) The hop identity.** By the odd-run fact
`y_(e_i) = 3^(d_i) m_i`, and `y_(c_(i+1)) = 2^(d_(i+1)) m_(i+1)`. The
stretch map gives `2^(G_i) y_(c_(i+1)) = 3^(o_i) y_(e_i) + A_i`, that is

    2^(K_i) m_(i+1) = 3^(D_i) m_i + A_i,    A_i odd, A_i >= 1.

**(T2) The toll bound.** `A(s) / 2^s` is the image of 0 after s values.
By induction on s, `A(s) / 2^s <= (3/2)^(o(s))`: this holds at
`s = 0`; an even value sends u with `0 <= u <= (3/2)^(o(s))` to
`(u + 1)/2 <= max(u, 1) <= (3/2)^(o(s))`; an odd value multiplies both
sides by 3/2. With `o_i <= G_i`,

    A_i <= 2^(G_i) (3/2)^(o_i) <= 3^(G_i),    log2 A_i <= alpha G_i.

**(T3) The letter count.** The times `c_0, ..., c_k - 1` number
`c_k - c_0 = sum_(i<k) (d_i + G_i) = N + d_0 - d_k`, and `D_i` counts
the odd values among the times `c_i, ..., c_(i+1) - 1`. So

    D := D_0 + ... + D_(k-1) <= N + d_0 - d_k <= N + d_0.

**(T4) The height bound.** Every step multiplies y by at most 3/2,
since `(y + 1)/2 <= y` for `y >= 1`. With `L = c_k - c_0 = N + d_0 - d_k`,
`y_(c_k) <= (3/2)^L y_(c_0)`, so

    2^N m_k = 2^(N - d_k) y_(c_k)
            <= 2^(N - d_k - L) 3^L 2^(d_0) m_0 = 3^L m_0 <= 3^(N + d_0) m_0.

The same step bound gives `log2 y_s <= log2 y_t + b (s - t)` for times
`s >= t` of one orbit.

## 3. The window vector and its prefix sums

Put `S_i = K_0 + ... + K_(i-1)` for `0 <= i <= k` (so `S_0 = 0` and
`S_k = N`), `D_(>=i) = D_i + ... + D_(k-1)` and `D_(>i) = D_(>=i+1)`,
with empty sums 0. The **window vector** is `z` in `Z^n`, with
coordinates indexed by `j = 0, ..., k`:

    z_0 = 3^D m_0,    z_(i+1) = 2^(S_i) 3^(D_(>i)) A_i    (0 <= i < k).

Its coordinates are positive integers.

**(P) Prefix sums.** For `0 <= i <= k`,

    z_0 + ... + z_i = 2^(S_i) 3^(D_(>=i)) m_i.

At `i = 0` both sides are `3^D m_0`. If (P) holds at some `i < k`, then
by (T1)

    z_0 + ... + z_(i+1) = 2^(S_i) 3^(D_(>i)) (3^(D_i) m_i + A_i)
                        = 2^(S_i) 3^(D_(>i)) 2^(K_i) m_(i+1)
                        = 2^(S_(i+1)) 3^(D_(>=i+1)) m_(i+1).

Since every bank is odd, (P), (T1) and the oddness of the tolls give

    z_0 + ... + z_k = 2^N m_k,    v2(z_0 + ... + z_i) = S_i,
    v2(z_0) = 0,    v2(z_(i+1)) = S_i,
    v3(z_0) = D + v3(m_0),    v3(z_(i+1)) = D_(>i) + v3(A_i).

Write `w_0 = m_0` and `w_(i+1) = A_i`. Then `z_j = 2^(s_j) 3^(t_j) w_j`
with `s_0 = 0`, `s_(i+1) = S_i`, `t_0 = D` and `t_(i+1) = D_(>i)`: the
sequence s is nondecreasing from 0 to `S_(k-1) <= N`, and t is
nonincreasing from D to 0.

## 4. The height of the window vector

Let `g` be the greatest common divisor of `z_0, ..., z_k`, `x = z / g`
the primitive vector, and `H = max_j x_j`. For a primitive integer
vector this is the absolute projective height of section 8; it is also
the height of z, which is a multiple of x. Since `z_0` is odd, g is odd.
Since g divides `2^N m_k`, it divides `m_k`. So
`x_0 + ... + x_k = 2^N (m_k / g)` with `m_k / g` odd, and `x_0` is odd.

**(H)** For an admissible window,

    N - log2 n <= log2 H <= log2(z_0 + ... + z_k) <= (202/125) N < 2N,
    log2 n <= N/1000,    log2 H >= (999/1000) N.

*Proof.* `2^N <= x_0 + ... + x_k <= n H`. Next,
`H <= max_j z_j <= z_0 + ... + z_k = 2^N m_k <= 3^(N + d_0) m_0` by
(T4), so, as `alpha >= 1` and `h = d_0 + log2 m_0`,
`log2 H <= alpha (N + d_0) + log2 m_0 <= alpha (N + h)`. By (W2) this is
at most `alpha (101/100) N < (8/5)(101/100) N = (202/125) N`. By (W3),
`N >= 1000 n log2(2n) >= 1000 log2 n`. ∎

## 5. Three places, their forms, and the product

Let `S = {inf, 2, 3}` and `||x||_v = max_j |x_j|_v`. In the variables
`X_0, ..., X_k` take the forms

    at inf and at 3:  L_(j,v) = X_j                  (0 <= j <= k),
    at 2:             L_(0,2) = X_0 + X_1 + ... + X_k,
                      L_(j,2) = X_j                  (1 <= j <= k),

and the local ratios `r_(j,v) = |L_(j,v)(x)|_v / ||x||_v`. A ratio is
unchanged when x is replaced by a nonzero rational multiple, such as z.
Since `H > 1` by (H), each ratio defines a real `u_(j,v)` by

    r_(j,v) = H^(-u_(j,v)).

**(R) Range.** For an admissible window, `0 <= u_(j,v) <= 1000/999` for
all j and v; in particular `u_(j,v)` lies in `[0, 4]`.

*Proof.* x is primitive, so for each prime p some coordinate is prime
to p: `||x||_2 = ||x||_3 = 1`, and `||x||_inf = H`.

- At inf, `r_(j,inf) = x_j / H` lies in `[1/H, 1]`, as
  `1 <= x_j <= H`; so `0 <= u <= 1`.
- At `p = 2, 3`, for a coordinate form, `r = |x_j|_p = p^(-v_p(x_j))`
  lies in `[1/x_j, 1]`, inside `[1/H, 1]`; so `0 <= u <= 1`.
- At 2, for the sum form, `r = |x_0 + ... + x_k|_2 = 2^(-N)`, so
  `u = N / log2 H`, which lies in `[0, 1000/999]` by (H). ∎

**(M) The product.** For an admissible window,

    sum over v in S and 0 <= j <= k of u_(j,v)  >  n + 1/100.

*Proof.* Write `out(y)` for the part of a positive integer y prime to 6.
As `|x_0|_2 = 1`, the product of the numerators `|L_(j,v)(x)|_v` over
all j and v is

    prod_j x_j * prod_j |x_j|_3 * |x_0 + ... + x_k|_2 * prod_(j>=1) |x_j|_2
        = 2^(-N) prod_j (x_j |x_j|_2 |x_j|_3) = 2^(-N) prod_j out(x_j),

and the product of the denominators is
`(||x||_inf ||x||_2 ||x||_3)^n = H^n`. Since `out(x_j) = out(z_j)/out(g)`,
`out(x_0) <= out(z_0) = out(m_0) <= m_0` and
`out(x_(i+1)) <= out(z_(i+1)) = out(A_i) <= A_i`. Hence

    H^(-sum u) = prod r_(j,v) <= 2^(-N) m_0 A_0 ... A_(k-1) H^(-n).

By (T2) and (W1'),

    sum_i log2 A_i <= alpha sum_i G_i < (3 alpha / 5) N < (24/25) N,

and `log2 m_0 <= h <= N/100` by (W2). So

    N - log2 m_0 - sum_i log2 A_i > (1 - 1/100 - 24/25) N = (3/100) N
                                  > (1/100) log2 H,

the last step by (H). Taking `log2` of the product,
`(sum u) log2 H >= N - log2 m_0 - sum_i log2 A_i + n log2 H`, which
exceeds `(n + 1/100) log2 H`. ∎

The same bounds give

    (C)  sum_j log2 w_j = log2 m_0 + sum_i log2 A_i < (97/100) N.

## 6. Bounded variation in the column order

**(V)** For an admissible window and each place v,

    sum_(j<k) |u_(j+1,v) - u_(j,v)| <= 12.

More precisely the three sums are below `4556/999`, `2000/999` and
`3556/999` at inf, 2 and 3.

*Proof.* At each place,
`u_(j+1,v) - u_(j,v) = (log2 |L_(j,v)(x)|_v - log2 |L_(j+1,v)(x)|_v) / log2 H`:
the denominator `||x||_v` does not depend on j. Replacing x by z adds
`log2 |g|_v` to every `log2 |L_(j,v)(x)|_v`, so the differences may be
taken with z. Let `V_v` be the sum of their absolute values before the
division by `log2 H`. The total variation of a sum of sequences is at
most the sum of their total variations.

- At inf, `log2 z_j = s_j + alpha t_j + log2 w_j`. The sequence s is
  nondecreasing with total increase `S_(k-1) <= N`; `alpha t` is
  nonincreasing with total decrease `alpha D`; and since
  `log2 w_j >= 0`, the variation of `log2 w` is at most
  `sum_(j<k) (log2 w_j + log2 w_(j+1)) <= 2 sum_j log2 w_j`. So
  `V_inf <= N + alpha (N + d_0) + 2 sum_j log2 w_j`, and by (T3), (C)
  and `d_0 <= h <= N/100` this is less than
  `(1 + 202/125 + 97/50) N = (1139/250) N`.
- At 3, `log2 |z_j|_3 = -alpha t_j - alpha v3(w_j)`, and
  `alpha v3(w_j) = log2 3^(v3(w_j)) <= log2 w_j`. So
  `V_3 <= alpha D + 2 sum_j log2 w_j < (202/125 + 97/50) N = (889/250) N`.
- At 2, `-log2 |L_(j,2)(z)|_2` reads `N` (the sum form), then
  `v2(z_1), ..., v2(z_k) = S_0, ..., S_(k-1)`, with `S_0 = 0` and S
  nondecreasing. So `V_2 = N + S_(k-1) <= 2N`.

Dividing by `log2 H >= (999/1000) N` from (H) gives the three bounds
`(1139/250)(1000/999) = 4556/999`, `2000/999` and
`(889/250)(1000/999) = 3556/999`, each less than 5. ∎

## 7. A grid of fixed systems

For an admissible window put `p_(j,v) = floor(600 n u_(j,v))`. By (R)
each `p_(j,v)` is an integer in `{0, 1, ..., 2400 n}`. The **profile**
of the window is the triple of integer sequences
`tau = (p_(.,inf), p_(.,2), p_(.,3))`.

**(G1)** Each sequence `p_(.,v)` has
`sum_(j<k) |p_(j+1,v) - p_(j,v)| <= 7201 n`. Indeed
`|floor a - floor b| < |a - b| + 1`, so by (V) the sum is less than
`600 n * 12 + k = 7201 n - 1`.

**(G2)** The number of integer sequences `(p_0, ..., p_k)` with
`0 <= p_0 <= 2400 n` and `sum_(j<k) |p_(j+1) - p_j| <= 7201 n` is less
than `e^(16 n)` for every `n >= 2`. So fewer than `e^(48 n)` profiles
occur in dimension n.

*Proof.* Choose `p_0` (`2400 n + 1` ways) and the k differences
`delta_j = p_(j+1) - p_j`. The map from `(delta_1, ..., delta_k)` to
`(|delta_1|, ..., |delta_k|)` is at most `2^k`-to-one, and there are
`C(V + k, k)` nonnegative integer k-tuples with sum at most V, where
`C(a, b)` is the binomial coefficient. With `V = 7201 n` and `k = n - 1`
the count is at most

    (2400n + 1) 2^(n-1) C(7202n - 1, n - 1) <= (2400n + 1) 2^n C(7203n, n),

since `C(7202n - 1, n - 1) = C(7202n, n) / 7202`. Next,
`C(7203n, n) <= (7203 n)^n / n! <= (7203 e)^n`, because
`e^n >= n^n / n!`. With `2400n + 1 <= 2401 n`, `ln 2401 < 7.79`,
`ln n <= n/e < 0.37 n` (the function `ln u - u/e` has maximum 0 at
`u = e`), `ln 2 < 0.7` and `ln 7203 < 8.9`,

    ln(count) <= ln 2401 + ln n + n ln 2 + n (1 + ln 7203)
              < 7.79 + 0.37 n + 0.7 n + 9.9 n.

For `n >= 2`, `7.79 <= 3.895 n`, so `ln(count) < 14.865 n < 16 n`. ∎

**(G3)** For every admissible window the profile sum
`s(tau) = (sum over j, v of p_(j,v)) / (600 n)` exceeds `n + 1/200`.
Each of the `3n` entries loses less than `1/(600 n)` in the floor, so
by (M) `s(tau) > n + 1/100 - 3n/(600 n) = n + 1/200`.

**(G4) The system of a profile.** For a profile `tau` with
`s(tau) > n + 1/200` define

    f_(j,v)(tau) = -(p_(j,v) / (600 n)) (n + 1/200) / s(tau).

Then every `f_(j,v)(tau) <= 0`, their sum over j and v is exactly
`-(n + 1/200)`, and every admissible window with profile tau satisfies

    r_(j,v)(x) <= H(x)^(f_(j,v)(tau))    for all j and v.

Indeed `0 < (n + 1/200) / s(tau) < 1`, so
`0 <= -f_(j,v)(tau) <= p_(j,v) / (600 n) <= u_(j,v)`, and `H > 1` gives
`H^(-u_(j,v)) <= H^(f_(j,v)(tau))`. The system depends only on tau, and
there are fewer than `e^(48 n)` profiles. This is the step that keeps
the dimension cost single-exponential: the profiles have bounded
variation, so they are counted by (G2) instead of by all grid points of
`[0, 4]^(3n)`.

## 8. The published theorem and its hypotheses

The input is
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Theorem 3.1 of Evertse and Ferretti, *A further improvement of the Quantitative Subspace Theorem*, Annals of Mathematics 177 (2013)]],
journal pages 523–524, displays (3.1)–(3.10). In the corpus's words:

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

with (3.9) `H(x) >= max((H*)^(1/(3RD)), n^(n/eps))` lie in the union of
at most

    (3.10)  10^9 2^(2n) n^14 eps^(-3) ln(3 eps^(-1) R D) ln(eps^(-1) ln(3RD))

proper linear subspaces, all defined over K. Here `H(x)` is the
absolute projective height with the maximum norm at every place, which
for a primitive integer vector is `max_j |x_j|`, and the logarithms are
natural. The source numbers the variables `X_1, ..., X_n`; here they
are `X_0, ..., X_k`.

**The check.** Each hypothesis above was compared with the journal
statement. With the forms of section 5 and the system of a profile from
(G4):

| Item | Value here | Where the proof meets it |
| --- | --- | --- |
| field K | `Q`; its normalized absolute values are the ordinary absolute value at inf and `p^(-v_p)` at a prime p | section 5 uses exactly these |
| Galois maximum | x is rational, so every sigma fixes x and the maximum is the single ratio `r_(j,v)(x)` | section 5 |
| n | `n = k + 1 >= 2` | `k >= 1` |
| places S | `{inf, 2, 3}` | section 5 |
| (3.1) | at inf and 3 the identity matrix; at 2 the identity with its first row replaced by ones, upper triangular with unit diagonal | all three determinants are 1 |
| (3.2) | `H*(X_j) = H(1, 0, ..., 1, ..., 0) = 1`, `H*(X_0 + ... + X_k) = H(1, ..., 1) = 1`; rational coefficients | `H* = 1`, `D = 1` |
| (3.3) | the distinct forms are `X_0, ..., X_k` and `X_0 + ... + X_k` | `R = n + 1` |
| (3.4), (3.5) | `f_(j,v)(tau)` of (G4), all `<= 0`, sum `-(n + 1/200)` | `eps = 1/200` |
| (3.6) | all determinants 1 | `A_v = 1` |
| (3.7) | `r_(j,v)(x) <= H(x)^(f_(j,v)(tau))` | (G4) |
| (3.9) cutoff | `max(1^(1/(3(n+1))), n^(200 n)) = n^(200 n)` | below |
| (3.10) count | `C(n) = 10^9 2^(2n) n^14 200^3 ln(600(n+1)) ln(200 ln(3(n+1)))` | below |

*The cutoff.* By (H) and (W3),
`log2 H >= N - log2 n >= 1000 n log2(2n) - log2 n`, and
`1000 n log2(2n) - log2 n - 200 n log2 n = 1000 n + (800 n - 1) log2 n > 0`.
So `H >= n^(200 n)` for every admissible window.

*The count.* `C(n) < e^(50 n)` for every `n >= 2`. For `n >= 2`,

    C(n+1) / C(n) = 4 ((n+1)/n)^14 *
        (ln(600(n+2)) / ln(600(n+1))) *
        (ln(200 ln(3(n+2))) / ln(200 ln(3(n+1)))).

Here `((n+1)/n)^14 <= (3/2)^14 < 292`, as `3^14 = 4782969` and
`292 * 2^14 = 4784128`. Next `600(n+2) <= 2 * 600(n+1)`, so
`ln(600(n+2)) <= ln 2 + ln(600(n+1)) <= 2 ln(600(n+1))`. Also
`3(n+2) <= (3(n+1))^2`, so `ln(3(n+2)) <= 2 ln(3(n+1))` and
`ln(200 ln(3(n+2))) <= ln 2 + ln(200 ln(3(n+1))) <= 2 ln(200 ln(3(n+1)))`,
because `200 ln(3(n+1)) >= 200 ln 9 > 2`. So
`C(n+1) < 4 * 292 * 2 * 2 * C(n) = 4672 C(n) < e^50 C(n)`. At `n = 2`,
`ln 1800 < 8`, and `ln 9 < 2.2` gives `200 ln 9 < 440` and
`ln 440 < 7`, so

    C(2) < 10^9 * 16 * 2^14 * 8 * 10^6 * 8 * 7 < 1.2 * 10^23 < 2^100 < e^100.

By induction `C(n) < e^(50 n)` for all `n >= 2`.

**(E) The covering.** For every `n >= 2` let `cal T_n` be the union,
over the profiles tau in dimension n with `s(tau) > n + 1/200`, of the
at most `C(n)` subspaces that Theorem 3.1 gives for the system of tau.
It is a family of fewer than `e^(48 n) e^(50 n) = e^(98 n)` proper
subspaces, each defined over `Q`, and it depends only on n. By (G3),
(G4) and the cutoff, the vector x of every admissible window of
`k = n - 1` hops solves the system of its own profile with
`H(x) >= n^(200 n)`, so x, and with it z, lies in a member of
`cal T_n`. A proper subspace defined over `Q` contains at most `n - 1`
linearly independent rational vectors.

**Standing of the input.** The library card records this statement at
read status *claims checked*: hypotheses, count and cutoff compared
clause by clause with the journal's page images; proof not verified. Its
proof is not verified here either. In the source,
Theorem 3.1 is proved in Section 5 by a substitution into Theorem 2.1,
the source's count for large Q, as the library page of Theorem 3.1
records. The library card records a qualification on Theorem 2.2 and
Proposition 4.4, the small-height statements, and none on Theorem 2.1 or
Theorem 3.1. Whether the source's proof of Theorem 2.1 uses Theorem 2.2
or Proposition 4.4 has not been checked here or in the library. The theorem bounds the
number of exceptional subspaces and gives no effective bound for the
heights of the points in them; this proof uses only the number.

## 9. Windows whose hops increase are independent

**(I)** Let `W^(1), ..., W^(n)` be windows of `k = n - 1` hops, on the
orbits of any positive integers and not necessarily admissible, such
that `K_i^(r) < K_i^(s)` whenever `r < s`, for every `i < k`. Then their
vectors `z^(1), ..., z^(n)` are linearly independent.

*Proof.* Let Z be the `n x n` integer matrix with rows `z^(r)`, and
`Y = Z U` with U the upper triangular matrix of ones, so that
`Y_(r,j) = z_0^(r) + ... + z_j^(r)`. Since `det U = 1`,
`det Y = det Z`. By (P), `v2(Y_(r,j)) = S_j^(r)`. In the expansion of
`det Y` over the bijections pi from the rows `{1, ..., n}` to the
columns `{0, ..., k}`, the term of pi has 2-adic valuation

    V(pi) = sum_r S_(pi(r))^(r).

Suppose pi has rows `r < s` with `pi(r) < pi(s)`, and let pi' exchange
the two values. With `i = pi(r) < j = pi(s)`,

    V(pi) - V(pi') = (S_j^(s) - S_i^(s)) - (S_j^(r) - S_i^(r))
                   = sum_(i <= q < j) (K_q^(s) - K_q^(r)) > 0,

a nonempty sum of positive terms. So no such pi minimizes V. The only
bijection with no such pair is the decreasing one, `pi_0(r) = n - r`.
V has a minimum on the finite set of bijections, so `pi_0` is its
unique minimizer, and every other term has valuation above `V(pi_0)`.
An integer sum with one term of valuation `V_0` and all others of
larger valuation has valuation `V_0`. So
`v2(det Z) = V(pi_0) = sum_r S_(n-r)^(r)` is finite and `det Z != 0`. ∎

This uses only (T1) and (P): positivity of the coordinates and the
three conditions of admissibility play no part in it.

## 10. Proof of the claim

Let `W_1, ..., W_M` be admissible windows of k hops whose i-th hop
length increases strictly from `W_r` to `W_(r+1)` for every `i < k`. By
(E), choose for each r a member of `cal T_n` that contains the vector
of `W_r`. If one member were chosen for n windows
`W_(r_1), ..., W_(r_n)` with `r_1 < ... < r_n`, their hops would
increase strictly along this subsequence, so their vectors would be
linearly independent by (I), which is impossible in a proper subspace.
So each member is chosen at most `n - 1` times, and

    M <= (n - 1) #cal T_n < (n - 1) e^(98 n) = k e^(98k + 98).

Since `ln k <= k - 1`, `ln k + 98k + 98 <= 99k + 97 < 1000k` for
`k >= 1`. So `M < e^(1000 k)`. ∎

## 11. No window of one hop is admissible

Let `k = 1` and suppose (W1). Then `N = G_0 + d_1 < (5/2) d_1`. The
`d_0 + G_0` steps from `c_0` to `c_1` give
`log2 y_(c_1) <= h + b (d_0 + G_0)` by section 2, and `d_0 <= h`,
`G_0 < (3/2) d_1 <= (3/2) log2 y_(c_1)`, since `2^(d_1)` divides
`y_(c_1)`. So `(1 - 3b/2) log2 y_(c_1) < (1 + b) h`. As `b < 3/5`,
`1 - 3b/2 > 1/10` and `1 + b < 8/5`, so `log2 y_(c_1) < 16 h`. Hence
`N < (5/2) d_1 < 40 h < 100 h`, and (W2) fails. The claim holds for
`k = 1` with `M = 0` and has content only for `k >= 2`.

## 12. What the proof uses

- (W1) enters through (W1'), the toll budget of (M), (C) and (V), and
  directly in section 11.
- (W2) enters through the upper bound of (H), the margin of (M), the
  budget (C), and `d_0 <= h <= N/100` in (V).
- (W3) enters through `log2 n <= N/1000` in (H), hence (R) and (V), and
  through the cutoff `n^(200 n)`.
- Positivity of the orbit enters through the positive tolls and banks,
  which make every coordinate of z positive; this gives
  `H <= z_0 + ... + z_k` in (H) and the bound `r_(j,inf) >= 1/H` in
  (R).
- The multiplier 3 enters through `alpha < 8/5`, which makes the margin
  `1 - 1/100 - 3 alpha / 5` of (M) positive.
- The published theorem enters only through the number of subspaces;
  no bound for the heights of their points is used.

Finite checks of sections 1 to 11 are in `evidence/main.py`;
the claim page lists them. They accompany this proof and do not replace
it.
