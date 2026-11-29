---
name: theory/g0_cycles/L13500_fast_height_crossing_count/_proof
desc: |
  Proof of the fast-crossing count: the deep runs kept in one crossing,
  the stretch and hop identities, the vector of a crossing with its
  saving and sizes, the local inequalities at infinity, 2 and 3, the
  grid of exponent profiles of bounded variation, Theorem 3.1 of
  Evertse and Ferretti, independence at separated scales, the count
  F(r) <= e^(95 r/2), and the check of the theorem's hypotheses.
tags: []
sources: []
created: 2026-11-29T09:42:17Z
updated: 2026-11-29T09:42:17Z
---

# theory/g0_cycles/L13500_fast_height_crossing_count/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
Theorem 3.1 of Evertse and Ferretti (2013) as published and no claim of
the corpus. Every other step is proved here.

## 1. Conventions and elementary facts

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive
integers. Write

    b = log2(3/2) = log2 3 - 1,    h(x) = log2(x + 1).

Since `3^5 < 2^8`, `b < 3/5`. Let `x_0, x_1, ...` be the orbit of a
positive integer, and `z_0, ..., z_M` the first terms of `M + 1`
consecutive maximal odd runs, at positions `c_0 < c_1 < ... < c_M`.
Put `h_i = h(z_i)`. A **circuit** is a maximal odd run with the even
terms after it, so z_i and `z_(i+1)` bound circuit i.

**(F1) Runs.** For odd z with `z + 1 = 2^d a`, a odd: the maximal odd
run beginning at z has exactly `d = v2(z + 1)` terms, and its first
even term, the **exit**, is `3^d a - 1`. Indeed
`T^s(z) + 1 = 3^s 2^(d-s) a` for `0 <= s <= d`, by induction, using the
odd branch `T(x) + 1 = (3/2)(x + 1)` while `T^s(z)` is odd, that is,
while `s < d`. Call d the **depth** and a the **bank** of z.

**(F2) Heights.** An odd step adds exactly b to the bit height. An even
step, `T(x) + 1 = ((x + 1) + 1)/2`, does not increase it, since
`(y + 1)/2 <= y` for `y >= 1`.

**(F3) Depth against height.** `2^d <= z + 1`, so `d <= h(z)`.

**(F4) One circuit.** By (F2) and (F3),
`h_(i+1) <= h_i + b d_i <= (1 + b) h_i < 2 h_i`.

**(F5) Even steps against odd steps.** An odd step at most doubles a
positive integer and an even step halves it. So if the orbit goes from
x to `x' >= 1` in o odd and e even steps, `e <= o + log2 x`.

**(F6) Stretches.** Let a stretch of `G >= 1` consecutive steps begin
with an even step and contain o odd steps. In the coordinate
`y = x + 1` it acts as

    y -> (3^o y + B) / 2^G,

with B a positive odd integer and `B <= 2^G (3/2)^o`. Write the map
after t steps as `y -> (3^(o_t) y + B_t)/2^t`, with `B_0 = 0`. An odd
step gives `B_(t+1) = 3 B_t`; an even step gives
`B_(t+1) = B_t + 2^t`. The first step is even, so `B_1 = 1`; later
steps multiply by 3 or add an even number, so every `B_t` with
`t >= 1` is odd and positive. The ratio `w_t = B_t / 2^t` is the image
of `y = 0`; an odd step multiplies it by `3/2` and an even step sends it
to `(w_t + 1)/2 <= max(w_t, 1)`, so `w_t <= (3/2)^(o_t)` by induction.

**(F7) Hops.** Let run starts at positions `c < c'` have depths d,
`d'` and banks a, `a'`, and let the stretch from the exit `c + d` to
`c'` have G steps, o of them odd, and toll B as in (F6). The exit has
`y = 3^d a`, so `2^(d') a' = (3^o 3^d a + B)/2^G`:

    2^(G + d') a' = 3^(d + o) a + B.

## 2. A fast crossing and its kept runs

Fix an integer `r >= 2` and an integer `j >= 0` such that `t_(j+1)` is
defined and `t_(j+1) - t_j <= r`. Put `U = 16^j h_0`.

**(C1)** `t_j < t_(j+1)`, `h_(t_j) < 2U`, `h_i < 16U` for every
`i < t_(j+1)`, and `h_(t_(j+1)) >= 16U`. If `j = 0` then `t_0 = 0` and
`h_0 = U`. If `j >= 1` then `t_j >= 1` and `h_(t_j - 1) < U`, so
`h_(t_j) < 2U` by (F4). In both cases `h_(t_j) < 16U`, so
`t_(j+1) > t_j`. The rest is the definition of `t_(j+1)`.

**(C2)** The circuits `t_j, ..., t_(j+1) - 1` have total depth above
`23U`. By (F2) the height rises by b per odd step and does not rise
otherwise, so their total depth is at least
`(h_(t_(j+1)) - h_(t_j))/b > 14U / b > (70/3) U > 23U`, using
`b < 3/5`.

**Kept runs.** Keep the runs of these circuits with depth at least
`U/r`, and discard the others. There are at most r circuits, so the
discarded runs have total depth below U. Let s be the number of kept
runs, D their total depth, and `h_f` the height at the first kept run.

**(C3)** `D > 22U`, `h_f + b o < 2U + bU < 3U` where o is the depth
discarded after the first kept run, `2 <= s <= r`, and `D < 16 r U`.
The first bound is (C2) less the discarded depth. Only discarded runs
lie between `t_j` and the first kept run, so by (F2) `h_f` is at most
`h_(t_j)` plus b times their depth; together with `b o` this adds b
times at most the whole discarded depth, below `bU`. The first kept run
has depth at most `h_f < 3U < D` by (F3), so `s >= 2`; and `s <= r`.
Each kept run starts before `t_(j+1)`, at a height below `16U`, so its
depth is below `16U` and `D < 16 s U <= 16 r U`.

Index the kept runs `0, ..., s - 1` in order, with depths `d_i` and
banks `a_i`. For `0 <= i <= s - 2` the stretch from the exit
of kept run i to the start of kept run `i + 1` begins with an even step
(the exit is even by (F1)); let it have `G_i >= 1` steps, `o_i` of them
odd, and toll `B_i`. Its odd steps are those of discarded runs, so
`o_0 + ... + o_(s-2) <= o`. Put

    L_i = G_i + d_(i+1),    E_i = d_i + o_i,
    S_i = L_0 + ... + L_(i-1)  (S_0 = 0),    N = S_(s-1),
    e_i = E_i + ... + E_(s-2)  (e_(s-1) = 0).

By (F7), `2^(L_i) a_(i+1) = 3^(E_i) a_i + B_i`. The stretches may be
arbitrarily long and may contain any number of shallow runs.

## 3. The vector of a crossing

Define positive integers

    Z_0 = 3^(e_0) a_0,    Z_(i+1) = 2^(S_i) 3^(e_(i+1)) B_i  (0 <= i <= s - 2).

**(P) Partial sums.** For `0 <= i <= s - 1`,
`Z_0 + ... + Z_i = 2^(S_i) 3^(e_i) a_i`. At `i = 0` both sides agree;
the step from i to `i + 1` is
`2^(S_i) 3^(e_(i+1)) (3^(E_i) a_i + B_i) = 2^(S_i + L_i) 3^(e_(i+1)) a_(i+1)`.
Since each `a_i` is odd, the 2-adic valuation of the i-th partial sum is
exactly `S_i`; the whole sum is `2^N a_(s-1)`. `Z_0` is odd, and
`Z_(i+1)` has valuation `S_i`.

**(S1) The saving.** `sigma := N - log2 a_0 - sum_i log2 B_i > (4/5) D`.
Here `N = G_0 + ... + G_(s-2) + D - d_0`, `log2 a_0 = h_f - d_0`, and
`log2 B_i <= G_i + b o_i` by (F6). The stretch lengths cancel:

    sigma >= D - h_f - b (o_0 + ... + o_(s-2)) > D - 3U > (19/22) D > (4/5) D.

**(S2)** `D - 3U < N < 2D + 5U < 3D`. From the first kept start to the
last kept exit there are `D + o_0 + ... + o_(s-2) < D + U` odd steps
and `(G_0 + ... + G_(s-2)) - (o_0 + ... + o_(s-2))` even steps, ending
at a positive exit. By (F5), with the start below `2^(h_f)`, the even
steps number less than `D + U + h_f`, so
`G_0 + ... + G_(s-2) < D + 2U + 3U`. Then `N < 2D + 5U`, and
`5U < (5/22) D`. Also `N >= D - d_0 > D - 3U`.

**(S3)** The start of the last kept run is below `16U` in height, so
`log2 a_(s-1) < 16U` and `log2(Z_0 + ... + Z_(s-1)) < 2D + 21U < 3D`.

**(S4) Hops.** `U/r < L_i < 48 r U`: `L_i > d_(i+1) >= U/r`, and
`L_i <= N < 3D < 48 r U` by (C3).

**(S5) Height.** Let `g = gcd(Z_0, ..., Z_(s-1))` and
`H = max_k Z_k / g`, the projective height of Z. Since `Z_0` is odd, g
is odd; it divides `2^N a_(s-1)`, hence `a_(s-1)`. The sum of
`Z_k / g` is `2^N (a_(s-1)/g) >= 2^N`, so `s H >= 2^N`; and `H` is at
most the sum. So `N - log2 s <= log2 H < 3D`.

**Eligible scales.** Call the scale U eligible when
`U >= 100 r log2(2r)`. Then `log2 s <= log2 r <= U/100`, and (S2),
(S5) give

    (S6)   log2 H > D - 3U - U/100 > (1 - 301/2200) D > D/2,
           log2 H > (1 - 301/2200) 22 U > 18 U >= 1800 r log2(2r),
           1800 r log2(2r) >= 16 s log2 s,

so `H >= s^(16 s)` and `H > 1`.

## 4. The local inequalities

Use the places infinity, 2 and 3 of Q, with the ordinary absolute value
and `|p^k u|_p = p^(-k)` for u prime to p. Take the linear forms in
`X_0, ..., X_(s-1)`:

    at infinity and at 3:  F_(k,v) = X_k              (0 <= k <= s - 1),
    at 2:                  F_(0,2) = X_0 + ... + X_(s-1),
                           F_(k,2) = X_k              (1 <= k <= s - 1).

At each place the forms are linearly independent with determinant 1.
Put `||Z||_v = max_k |Z_k|_v` and `rho_(k,v) = |F_(k,v)(Z)|_v / ||Z||_v`.

**(L1) Range.** `2^(-3D) < rho_(k,v) <= 1`. The upper bound is the
definition of the norm at infinity and at 3, and the ultrametric
inequality for the sum at 2. For the lower bound, let W be the sum of
the `Z_k`, so `log2 W < 3D` by (S3). At infinity
`rho >= 1/max_k Z_k >= 1/W`. At 2, `||Z||_2 = 1` since `Z_0` is odd,
`|F_(0,2)(Z)|_2 = 2^(-N) >= 1/W` and `|Z_k|_2 >= 1/Z_k >= 1/W`. At 3,
`rho >= |Z_k|_3 >= 1/Z_k >= 1/W`.

**(L2) The product.** `Pi = prod_v prod_k rho_(k,v) < H^(-s-1/5)`.
For each k let `Z_k'` be the part of `Z_k` prime to 6, so
`|Z_k| |Z_k|_2 |Z_k|_3 = Z_k'`. At 2 the form `F_(0,2)` replaces
`|Z_0|_2 = 1` by `2^(-N)`. So the numerator of Pi is
`2^(-N) prod_k Z_k' <= 2^(-N) a_0 B_0 ... B_(s-2) = 2^(-sigma)`, because
`Z_0' <= a_0` and `Z_(i+1)' <= B_i`. The denominator is
`(||Z||_inf ||Z||_2 ||Z||_3)^s = (max_k Z_k / 3^mu)^s` with mu the
least 3-adic valuation of the `Z_k`; `3^mu` divides g, so the
denominator is at least `H^s`. By (S1) and (S5),
`sigma > (4/5) D > (1/5) log2 H`, so `Pi <= 2^(-sigma) H^(-s) < H^(-s-1/5)`.

**Exponents.** Put `u_(k,v) = -log_H rho_(k,v)`. By (L1), (S6) and (L2),

    0 <= u_(k,v) < 3D / (D/2) = 6 < 8,    sum_(k,v) u_(k,v) > s + 1/5.

**(L3) Variation.** For each place v,
`V_v = |u_(1,v) - u_(0,v)| + ... + |u_(s-1,v) - u_(s-2,v)| < 22`. Since
`log2 ||Z||_v` does not depend on k,
`V_v = (1/log2 H) sum_k |log2 |F_(k+1,v)(Z)|_v - log2 |F_(k,v)(Z)|_v|`.
We use `log2 H > D/2` (S6), `N < 3D` (S2),
`E_0 + ... + E_(s-2) < D + U < (23/22) D`, `log2 3 < 8/5`, and
`log2 a_0 + sum_i log2 B_i = N - sigma < N`.

- At infinity write `Z_k = 2^(alpha_k) 3^(beta_k) w_k`, with
  `(alpha_0, beta_0, w_0) = (0, e_0, a_0)` and
  `(alpha_(i+1), beta_(i+1), w_(i+1)) = (S_i, e_(i+1), B_i)`. The alpha
  are nondecreasing up to `S_(s-2) <= N`, the beta nonincreasing from
  `e_0 = E_0 + ... + E_(s-2)` to 0, and the variation of `log2 w_k` is
  at most twice their sum. So the sum of the changes of `log2 Z_k` is
  below `N + (log2 3)(23/22) D + 2N < 9D + (8/5)(23/22) D`, and so
  `V_inf < 18 + 368/110 < 22` at infinity.
- At 3, `log2 |Z_k|_3 = -(log2 3)(beta_k + v3(w_k))`, and
  `(log2 3) v3(w_k) <= log2 w_k`. So the sum of the changes is below
  `(8/5)(23/22) D + 2N < (8/5)(23/22) D + 6D`, and `V_3 < 368/110 + 12`.
- At 2 the valuations of the form values are N, then `S_0 = 0`, then
  `S_1, ..., S_(s-2)`, so the sum of the changes is
  `N + S_(s-2) <= 2N < 6D`, and `V_2 < 12`.

## 5. Fixed systems

For each place v and each k put `g_(k,v) = floor(100 s u_(k,v))`. The
**profile** of Z at v is `(g_(0,v), ..., g_(s-1,v))`; the triple of the
three profiles is the **type** of Z.

**(G1)** `0 <= g_(k,v) <= 800 s`, and since
`|floor(p) - floor(q)| < |p - q| + 1`, the sum of
`|g_(k+1,v) - g_(k,v)|` is below `100 s V_v + s - 1 < 2201 s - 1`.

**(G2) Number of profiles.** A profile is fixed by its first entry,
with at most `800 s + 1` values, and its `s - 1` increments, integers
whose absolute values sum to at most `T = 2201 s - 1`. The vectors of
`s - 1` nonnegative integers with sum at most T number
`C(T + s - 1, s - 1)`, and each has at most `2^(s-1)` choices of signs.
So there are at most

    P(s) = (800 s + 1) 2^(s-1) C(2202 s - 2, s - 1)

profiles at each place, and at most `P(s)^3` types.

**(G3) The system of a type.** Put `u'_(k,v) = g_(k,v) / (100 s)`.
Then `u_(k,v) - 1/(100 s) < u'_(k,v) <= u_(k,v)`, so the sum of the
`3s` truncated exponents exceeds `s + 1/5 - 3/100 > s + 1/16`. Let
`kappa = (s + 1/16) / sum_(k,v) u'_(k,v)`, in `(0, 1)`, and

    d_(k,v) = -kappa u'_(k,v).

Then every `d_(k,v) <= 0` and their sum is `-(s + 1/16)`. Since
`H > 1` and `u_(k,v) >= u'_(k,v) >= kappa u'_(k,v) >= 0`,

    rho_(k,v) = H^(-u_(k,v)) <= H^(d_(k,v))    for every k and v.

The numbers `d_(k,v)` depend on the type only. So every vector Z of a
fast crossing at an eligible scale, with s kept runs, satisfies the
fixed system of its type.

## 6. Applying Theorem 3.1

Fix `s >= 2` and a type. Theorem 3.1 of Evertse and Ferretti, with
`n = s`, `eps = 1/16`, the forms of Section 4, `d_(k,v)` as in (G3),
`R = s + 1`, `D = 1` and `H* = 1`, says that the nonzero `x` in
`Qbar^s` with `rho_(k,v)(x) <= H(x)^(d_(k,v))` at every place and form,
and `H(x) >= s^(16 s)`, lie in at most

    N_EF(s) = 10^9 2^(2s) s^14 16^3 ln(48 (s + 1)) ln(16 ln(3 (s + 1)))

proper linear subspaces of `Qbar^s` defined over Q. Section 10 checks
each hypothesis. For a vector of integers, `H(x)` is the largest
absolute value of a coordinate divided by their gcd, which is the H of
(S5), so (S6) puts every Z of the type above the height bound. Taking
all types: **for each `s >= 2`, the vectors Z with s kept runs of all
fast crossings at eligible scales, on all orbits, lie in the union of
at most `P(s)^3 N_EF(s)` proper subspaces of `Q^s`.**

## 7. Independence at separated scales

Let

    q(r) = 1 + ceil(log16(48 r^2)),

so that `16^(q(r)) >= 16 * 48 r^2`.

**Lemma.** On one segment, let `j_1 < j_2 < ... < j_s` be indices of
fast crossings at eligible scales, all with s kept runs and all
congruent modulo `q(r)`. Then their vectors `Z^(1), ..., Z^(s)` are
linearly independent.

*Proof.* Write `L_i^(a)`, `S_i^(a)` for the hops and partial hop sums
of row a. For `a < c`, `j_c >= j_a + q(r)`, so the scales satisfy
`U_c >= 16 * 48 r^2 U_a`, and by (S4) every hop of row c is at least
`U_c / r >= 768 r U_a`, above every hop of row a, which is below
`48 r U_a`. Hence for `a < c` and columns `i < k`,

    S_k^(c) - S_i^(c) > S_k^(a) - S_i^(a),

both sides being sums of the `k - i` hops `L_i, ..., L_(k-1)` of their
rows. Replace each column by the sum of the columns up to it; this
multiplies the matrix of the rows by a triangular matrix of
determinant 1. By (P), the entry in row a and column i becomes
`2^(S_i^(a))` times an odd number. In the expansion of the determinant
over permutations pi, the term of pi has 2-adic valuation
`V(pi) = sum_a S_(pi(a))^(a)`. If `a < c` and `pi(a) < pi(c)`,
exchanging the values `pi(a)` and `pi(c)` changes V by

    -[(S_(pi(c))^(c) - S_(pi(a))^(c)) - (S_(pi(c))^(a) - S_(pi(a))^(a))] < 0.

So a permutation of least V has no such pair: it is the reversal
`pi(a) = s - 1 - a`, the only permutation without one. Every other
permutation therefore has a strictly larger, integer V. The sum is the
reversal's term, of valuation `V_min`, plus terms divisible by
`2^(V_min + 1)`, so it has valuation exactly `V_min` and is not 0. ∎

So a proper subspace of `Q^s` contains at most `s - 1` vectors of
such a set.

## 8. The count

Fix a segment and `r >= 2`.

- A crossing at a scale that is not eligible has
  `16^j <= 16^j h_0 < 100 r log2(2r)`, using `h_0 >= 1`, so there are
  at most `ceil(log16(100 r log2(2r)))` of them.
- Split the fast crossings at eligible scales into classes by their
  number s of kept runs, `2 <= s <= r`, and by j modulo `q(r)`: at most
  `(r - 1) q(r)` classes. By Section 6, assign to each crossing of a
  class with s kept runs one of at most `P(s)^3 N_EF(s)` proper
  subspaces that contains its vector. If one subspace were assigned s
  crossings of one class, their s vectors would lie in a proper
  subspace of `Q^s`, against the Lemma. So the class has at most
  `(s - 1) P(s)^3 N_EF(s)` crossings.

Hence the number of fast crossings is at most

    F(r) = ceil(log16(100 r log2(2r))) +
           q(r) sum_(s=2)^(r) (s - 1) P(s)^3 N_EF(s),

which depends on r only.

## 9. F(r) <= e^(95 r/2)

**Small r.** Evaluation in ball arithmetic, done by the evidence, gives
`ln F(r) / r` below 47.44, 43.95, 41.59 and 39.94 at `r = 2, 3, 4, 5`;
all are below `95/2`.

**r >= 6.** Bound each factor of `t(s) = (s - 1) P(s)^3 N_EF(s)`:
`ln(800 s + 1) <= ln(801 s)`;
`C(2202 s - 2, s - 1) <= C(2202 s, s) <= (2202 e)^s`, by Pascal's rule
and `C(n, k) <= (e n / k)^k`; and `ln ln y < ln y` for `y > 1`, so
`ln ln(48(s + 1)) < ln 48 + ln(s + 1)` and
`ln ln(16 ln(3(s + 1))) < ln 16 + ln(3(s + 1)) = ln 48 + ln(s + 1)`.
So

    ln P(s) <= ln 400.5 + ln s + s ln(4404 e),
    ln N_EF(s) < ln(4096 * 10^9) + 2 s ln 2 + 14 ln s + 2 ln 48 + 2 ln(s + 1),

and with `ln(s - 1) <= ln s`, for every `s >= 2`,

    ln t(s) < g(s) = 54.762 + 29.558 s + 18 ln s + 2 ln(s + 1),

where `54.762 > 3 ln 400.5 + ln(4096 * 10^9) + 2 ln 48` and
`29.558 > 3 ln(4404 e) + 2 ln 2`. Since g increases, the sum over s is
below `(r - 1) e^(g(r))`; the first term of F(r) is below
`e^(g(r))`; and `q(r) <= 2 + log16 48 + 2 log16 r <= r` for `r >= 5`.
So `F(r) < 2 r^2 e^(g(r))` and

    ln F(r) < ln 2 + 54.762 + 29.558 r + 20 ln r + 2 ln(r + 1).

The difference `phi(r)` between `95 r/2` and this bound has derivative
`95/2 - 29.558 - 20/r - 2/(r + 1) > 0` for `r >= 2`, and `phi(6) > 0`.
So `F(r) < e^(95 r/2)` for every `r >= 6`.

This proves the claim with `A = 95/2`. Since `ln F(2) / 2` lies between
47.43 and 47.44, this count gives no constant A below 47.43. ∎

## 10. The hypotheses of Theorem 3.1

The statement used is Theorem 3.1 with (3.1) to (3.10), journal pages
523 and 524, as the library holds it
([[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|its result page]],
read status claims checked; its proof is not verified here). For this
application it was compared with the page images of pages 523 and 524
and with the library's
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|definitions page]].

- **Field.** `K = Q`. The normalized absolute values of Q are the
  ordinary ones, `|.|_p^(a_K(v))` with `a_K(v) = 1`. The Galois group
  acts trivially on rational vectors, so the maximum over sigma in
  (3.7) is the value at x itself.
- **Dimension.** `n = s >= 2`, as Theorem 3.1 requires.
- **Places.** `S = {infinity, 2, 3}`, a finite subset of the places of
  Q. The count (3.10) does not depend on the number of places.
- **Forms, (3.1).** At each place the s forms of Section 4 are linearly
  independent: at infinity and 3 they are the coordinates; at 2 the
  matrix of `X_0 + ... + X_(s-1), X_1, ..., X_(s-1)` is triangular with
  ones on the diagonal.
- **Determinants, (3.6).** All three determinants are `+-1`, so
  `A_v = 1` at every place.
- **Heights and degrees of the coefficients, (3.2).** Every coefficient
  is 0 or 1, so `H*(L) = H(1, coefficients) = 1` and
  `[Q(L) : Q] = 1`; hence `H* = 1` and `D = 1`.
- **Number of distinct forms, (3.3).** The union over the three places
  is `X_0, ..., X_(s-1)` and the sum: `s + 1` forms, so `R = s + 1`.
- **Exponents, (3.4) and (3.5).** The `d_(k,v)` of (G3) are at most 0
  and sum to `-(s + 1/16)`, so `eps = 1/16`, within `0 < eps <= 1`.
  They are fixed for each type, as the theorem requires; Section 5
  reduces the variable exponents of the vectors to finitely many fixed
  systems.
- **The system, (3.7).** Each vector Z of the type satisfies
  `rho_(k,v)(Z) <= A_v H(Z)^(d_(k,v))` with `A_v = 1`, by (G3), with the
  sup norms `||x||_v = max_k |x_k|_v` of the theorem.
- **Height cutoff, (3.9).** The cutoff is
  `C_1 = max((H*)^(1/(3RD)), n^(n/eps))`, here `max(1, s^(16 s))`,
  that is `s^(16 s)`. Eligible scales give `H(Z) >= s^(16 s)` by (S6);
  the scales below are counted separately in Section 8.
- **Count, (3.10).** With natural logarithms the bound reads
  `10^9 2^(2n) n^14 eps^-3 log(3 eps^-1 R D) log(eps^-1 log 3RD)`; at
  these values it is `N_EF(s)` of Section 6. The conclusion is a union
  of proper subspaces defined over Q for the whole solution set of one
  fixed system; it bounds the number of subspaces, not the heights of
  the solutions.
- **Dependence of the theorem.** In the transcription, the proof of
  Theorem 3.1 (Section 5) applies Theorem 2.1, whose proof uses
  Theorem 2.3 and Proposition 4.2. It does not pass through Theorem 2.2
  or Proposition 4.4, the small-Q statements on which the library's
  card records a qualification.

## 11. What the proof uses

Integrality and positivity enter through (F3), through the positivity
of the tolls and banks, and through `h_0 >= 1`. Two controls in the
evidence show where. Cleared of its denominator q, the vector of a
rational cycle of the word `1^k 0 1 0^(n-k-2)` pays `log2 q` for each
of its two coordinates against a 2-adic gain `N = 2`, so its saving
(S1) is negative. And two windows with equal hops never give the
reverse-diagonal valuation of Section 7, so the separation of scales is
what makes the determinant nonzero there.

The evidence checks, in exact arithmetic: (F6), (F7), (P), (S1) in the
form `sigma >= D - h_f - b (o_0 + ... + o_(s-2))`, the even-step count
of (S2), (S5), the product (L2) and the three variation sums of (L3)
before division, on windows built from prescribed parity words with
shallow runs and long stretches; the determinant and its valuation on
chains of windows with separated hops; (F3) and (F4) at every circuit
start of the orbits of the odd numbers below `2^18`; the rational
constants of Sections 2 to 5 and of `q(r)`; and, in ball arithmetic,
the values of Section 9. It does not rerun Theorem 3.1. Its windows do
not satisfy the bounds of a fast crossing, and no orbit it follows
crosses a factor 16 in bit height at all: the lemma is an upper bound,
and these checks test its steps, not instances of it.
