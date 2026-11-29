---
name: theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof
desc: |
  Proof of the few-circuit finiteness: the run, gap and hop identities,
  the vector of r consecutive runs and its partial sums, Evertse's
  Theorem 2 at the places infinity, 2 and 3, the bound on the depth of r
  runs, the least element of a cycle from the cycle identity and L328,
  the iteration over blocks of r circuits, and the check of the
  theorem's hypotheses against its printed statement.
tags: []
sources: []
created: 2026-11-29T09:42:17Z
updated: 2026-11-29T12:42:37Z
---

# theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
Evertse (1984), Theorem 2, as published, and L328 as its card states
it. Every other step is proved here.

## 1. Conventions and five elementary facts

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. All orbits
here consist of positive integers. Write

    b = log2(3/2) = log2 3 - 1,    h(x) = log2(x + 1).

Since `3^5 < 2^8`, `log2 3 < 8/5` and `b < 3/5`. In the coordinate
`y = x + 1` the map reads

    odd x:   T(x) + 1 = (3/2) (x + 1),
    even x:  T(x) + 1 = ((x + 1) + 1) / 2.

**(F1) Runs.** Let z be odd and write `z + 1 = 2^d a` with a odd, so
`d = v2(z + 1) >= 1`. Then `T^s(z) + 1 = 3^s 2^(d-s) a` for
`0 <= s <= d`: this holds at `s = 0`, and if it holds at some `s < d`
then `T^s(z)` is odd, because `3^s 2^(d-s) a` is even, so the odd
branch gives `T^(s+1)(z) + 1 = 3^(s+1) 2^(d-s-1) a`. At `s = d` the
value `3^d a - 1` is even. So the maximal odd run beginning at z has
exactly d odd terms, and its first even term, the **exit**, is
`3^d a - 1`. Call d the **depth** of z and a its **bank**.

**(F2) Heights.** An odd step adds exactly b to the bit height. An even
step does not increase it, because `y >= 1` gives `(y + 1)/2 <= y`.

**(F3) Depth against height.** `2^d` divides the positive integer
`z + 1`, so `2^d <= z + 1` and `d <= h(z)`.

**(F4) Even gaps.** If w and the next `G - 1` terms of its orbit are
even, then `T^G(w) + 1 = (w + 1 + 2^G - 1) / 2^G`. For `G = 1` this is
the even branch; if it holds for G, one more even step gives
`((w + 1 + 2^G - 1)/2^G + 1)/2 = (w + 1 + 2^(G+1) - 1)/2^(G+1)`.

**(F5) Even steps against odd steps.** On the positive integers an odd
step at most doubles x, since `(3x + 1)/2 <= 2x` for `x >= 1`, and an
even step halves it. So if an orbit goes from x to x' in o odd and e
even steps, then `x' <= 2^(o-e) x`; when `x' >= 1` this gives
`e <= o + log2 x`.

## 2. The vector of r consecutive runs

Fix an integer `r >= 2` and an odd positive integer z. Let
`z_0 = z, z_1, ..., z_(r-1)` be the starts of the first r maximal odd
runs of the orbit of z, with depths `d_i` and banks `a_i`, so that
`z_i + 1 = 2^(d_i) a_i`. These runs exist: by (F1) a run from an odd x
has `v2(x + 1)` terms, and a stretch of even terms ends, since an even
step strictly decreases x. Between the exit of run i and the start
`z_(i+1)` the orbit has only even terms, `G_i >= 1` of them, since the
runs are consecutive and the exit is even. By (F1) the exit of run i is
`3^(d_i) a_i - 1`, and by (F4)

    (H)    2^(G_i + d_(i+1)) a_(i+1) = 3^(d_i) a_i + B_i,
           B_i = 2^(G_i) - 1,    0 <= i <= r - 2.

The **toll** `B_i` is a positive odd integer. Put

    L_i = G_i + d_(i+1),    S_i = L_0 + ... + L_(i-1)  (S_0 = 0),
    N = S_(r-1),    D = d_0 + ... + d_(r-1) = D_r(z),
    e_i = d_i + d_(i+1) + ... + d_(r-2)  (e_(r-1) = 0),

so that `N = G_0 + ... + G_(r-2) + D - d_0`. Define the vector
`Z = (Z_0, ..., Z_(r-1))` of positive integers

    Z_0 = 3^(e_0) a_0,    Z_(i+1) = 2^(S_i) 3^(e_(i+1)) B_i  (0 <= i <= r - 2).

**(P) Partial sums.** For `0 <= i <= r - 1`,

    Z_0 + Z_1 + ... + Z_i = 2^(S_i) 3^(e_i) a_i.

At `i = 0` both sides are `3^(e_0) a_0`. If it holds at i, then by (H)
and `e_i = d_i + e_(i+1)`,

    2^(S_i) 3^(e_i) a_i + 2^(S_i) 3^(e_(i+1)) B_i
        = 2^(S_i) 3^(e_(i+1)) (3^(d_i) a_i + B_i)
        = 2^(S_i + L_i) 3^(e_(i+1)) a_(i+1).

In particular `Z_0 + ... + Z_(r-1) = 2^N a_(r-1)` with `a_(r-1)` odd,
and `Z_0` is odd.

**Sizes.** From z to the exit of run `r - 1` the orbit takes D odd
steps and `G_0 + ... + G_(r-2)` even steps and ends at an even number
at least 2, so by (F5)

    G_0 + ... + G_(r-2) <= D + log2 z < D + h(z),    N < 2D + h(z).

By (F2), `h(z_(r-1)) <= h(z) + b (d_0 + ... + d_(r-2)) <= h(z) + b D`,
and `a_(r-1) <= z_(r-1) + 1`. Every `Z_k` is at most the sum, so

    (M)    log2 max_k Z_k <= N + log2 a_(r-1) < 2 h(z) + (2 + b) D.

## 3. The published inequality at these parameters

Evertse (1984), Theorem 2 (page 228), over the field Q with the set of
places `S = {infinity, 2, 3}` and the subset `T = {2}`, applied to a
vector `x = (x_0, ..., x_n)` of integers no nonempty subsum of which
vanishes, reads: for every `eps > 0` there is `C > 0`, depending only
on eps and n, such that

    (prod_k |x_k| |x_k|_2 |x_k|_3) |x_0 + ... + x_n|_2
        >= C (max_k |x_k|_2) (max_k |x_k|)^(-eps).

Here `|.|_p` is the p-adic absolute value with `|p|_p = 1/p`. Section 7
checks each hypothesis and each normalization against the printed
statement.

Apply it to `x = Z`, so `n = r - 1`. All coordinates are positive, so
no nonempty subsum vanishes. For each k, `|Z_k| |Z_k|_2 |Z_k|_3` is the
part `Z_k'` of `Z_k` prime to 6, and `Z_0' <= a_0`,
`Z_(i+1)' <= B_i`. The sum has 2-adic absolute value `2^(-N)` by (P).
Since `Z_0` is odd, `max_k |Z_k|_2 = 1`. Hence

    a_0 B_0 ... B_(r-2) 2^(-N) >= C(eps, r) (max_k Z_k)^(-eps),

and with `c_0(r, eps) = max(0, log2(1/C(eps, r)))`,

    (E)    N <= log2 a_0 + sum_i log2 B_i + eps log2 max_k Z_k + c_0(r, eps).

## 4. Proof of claim (i)

For `r = 1`, `D_1(z) = d_0 <= h(z) <= lam h(z)` by (F3), so
`C(1, lam) = 0` serves.

Let `r >= 2`. In (E), `log2 a_0 = h(z) - d_0` and
`log2 B_i < G_i`. With `N = G_0 + ... + G_(r-2) + D - d_0` the gap
lengths cancel:

    D < h(z) + eps log2 max_k Z_k + c_0(r, eps).

The gaps may be arbitrarily long; they cost nothing here because each
toll is below `2^(G_i)`. By (M),

    (1 - (2 + b) eps) D < (1 + 2 eps) h(z) + c_0(r, eps).

Given `lam > 1`, take

    eps = (lam - 1) / (2 + (2 + b) lam).

Then `1 - (2 + b) eps = (4 + b) / (2 + (2 + b) lam) > 0` and
`1 + 2 eps = (4 + b) lam / (2 + (2 + b) lam) = lam (1 - (2 + b) eps)`.
Dividing,

    D_r(z) < lam h(z) + C(r, lam),
    C(r, lam) = c_0(r, eps) (2 + (2 + b) lam) / (4 + b).

The constant depends only on r and lam. ∎ (i)

## 5. Proof of claim (ii)

**The circuits of a cycle.** Let a positive cycle have n elements in a
least period, K of them odd. It has an odd element, since a cycle of
even numbers would strictly decrease, and an even one, since a cycle of
odd numbers would strictly increase. Its least element `x_min` is odd,
since otherwise `T(x_min) = x_min/2 < x_min`, and the predecessor y of
`x_min` is even, since for odd y, `x_min = (3y + 1)/2 > y`. So `x_min`
is a circuit start. List the circuit starts as
`z_0 = x_min, z_1, ..., z_(m-1)` in the order of the cycle, with
indices read modulo m, and put `h_i = h(z_i)`, `d_i = v2(z_i + 1)`.
By (F1) run i has `d_i` odd elements, so `K = d_0 + ... + d_(m-1)`.
The orbit of `z_i` runs around
the cycle, so for every `r >= 1` its first r maximal odd runs are those
of circuits `i, i + 1, ..., i + r - 1`.

**The cycle identity.** T permutes the n elements of the cycle, so the
product of `T(x)/x` over them is 1. This ratio is `1/2` at even x and
`(3/2)(1 + 1/(3x))` at odd x, so

    2^n = 3^K prod_(x odd) (1 + 1/(3x)),
    n - K log2 3 = sum_(x odd) log2(1 + 1/(3x)).

Each term is positive and at most `1/(3 x ln 2) <= 1/(3 x_min ln 2)`,
because `log2(1 + u) <= u / ln 2`. So

    0 < n - K log2 3 <= K / (3 x_min ln 2).

**The least element.** L328 with `p = n`, `q = K` gives
`n/K - log2 3 > 1/(360 K^(143/10))`, so
`1/(360 K^(133/10)) < K/(3 x_min ln 2)` and

    (L)    x_min < (120 / ln 2) K^(143/10).

Let `K >= 2`. Since `120/ln 2 + 1 < 175` and `K^(143/10) >= 1`,
`h_0 = log2(x_min + 1) < log2 175 + (143/10) log2 K`. Since
`log2 175 < 77/10 <= (77/10) log2 K`, this gives
`h_0 < 22 log2 K = (22/ln 2) ln K`, and since `ln(22/ln 2) < 7/2`,

    (L')   ln h_0 < 7/2 + ln ln K.

**Blocks of r circuits.** Fix `r >= 2`, let `C_r = C(r, 2)` from claim
(i), and put `Q = 1 + 2b`. For every i, claim (i) with `lam = 2` gives
`d_i + ... + d_(i+r-1) <= 2 h_i + C_r`, and (F2) gives, for
`0 <= j <= r`,

    h_(i+j) <= h_i + b (d_i + ... + d_(i+j-1)) <= Q h_i + b C_r.

Let `B = ceil(m/r)` and `H_t = h_(tr)` for `0 <= t <= B - 1`; all these
indices are below m. Put `w = C_r / 2`, so that `b C_r = (Q - 1) w`.
Then `H_(t+1) + w <= Q H_t + b C_r + w = Q (H_t + w)`, and by induction
`H_t + w <= Q^t (H_0 + w)`. Every index i in `[0, m - 1]` is `tr + j`
with `0 <= t <= B - 1` and `0 <= j < r`, so

    h_i + w <= Q (H_t + w) <= Q^(t+1) (H_0 + w) <= Q^B (H_0 + w).

Since `H_0 = h_0 >= 1`, the largest height `h_max` satisfies
`h_max <= Q^B (1 + w) h_0`, and as `B <= m/r + 1`,

    ln(h_max / h_0) <= (m/r + 1) ln Q + ln(1 + C_r/2).

**The number of odd steps.** By (F3),
`K = d_0 + ... + d_(m-1) <= m h_max`. For `K >= 2`, with (L'),

    ln K <= ln m + ln h_0 + ln(h_max / h_0)
         < ln m + 7/2 + ln ln K + (m/r + 1) ln Q + ln(1 + C_r/2).

Since `ln u <= u/2` for every `u > 0` (the maximum of `ln u - u/2` is
`ln 2 - 1 < 0`, at `u = 2`), `ln ln K <= (ln K)/2`, and

    (R)    ln K < 2 ln m + 2 (m/r) ln Q + 2 g_r,
           g_r = 7/2 + ln Q + ln(1 + C_r/2),

for every positive cycle with `K >= 2` and every `r >= 2`.

**Finiteness.** Fix `c > 0` and take `r = max(2, ceil(4 c ln Q))`, so
that `2 ln Q / r <= 1/(2c)`. Suppose a positive cycle has
`m < c ln K`. Then `ln K > 0`, so `K >= 2`, and (R) gives

    m/c < ln K < 2 ln m + m/(2c) + 2 g_r,    so    m < 4c ln m + 4c g_r.

The positive integers m with `m < 4c ln m + 4c g_r` form a finite set,
since `(ln m)/m` tends to 0. If the set is empty, no positive cycle has
`m < c ln K`. Otherwise let `M_c` be its largest element. Then (R)
gives `ln K < 2 ln M_c + M_c/(2c) + 2 g_r`, so K is bounded, and by (L)
so is the least element. A cycle is the orbit of its least element, so
distinct cycles have distinct least elements, and only finitely many
cycles have `m < c ln K`.

**The equivalent form.** If `ln K / m` failed to tend to 0 along some
sequence of distinct positive cycles, then for some `delta > 0`
infinitely many of them would have `m < (1/delta) ln K`, against the
finiteness with `c = 1/delta`. Conversely, infinitely many distinct
cycles with `m < c ln K` would form a sequence along which
`ln K / m > 1/c`. ∎ (ii)

## 6. Why the statement is ineffective

Every constant above is explicit except `C(eps, r)` of Evertse's
Theorem 2, which the theorem asserts to exist and of which its
statement gives no value. This proof uses only that statement; the
theorem's own proof is not verified here. `C(eps, r)` enters
`c_0(r, eps)`, hence `C(r, lam)` for `r >= 2`, `g_r` and `M_c`. So the
proof gives no value of `C(r, lam)` for `r >= 2` (Section 4 gives
`C(1, lam) = 0`), and for each c no bound on K or m for the cycles
with `m < c ln K`.

## 7. The hypotheses of Evertse's Theorem 2

The statement used is display (14) of Theorem 2, page 228, as the
library holds it
([[../library/evertse_1984_sums_of_s_units/theorem_2|its result page]],
read status claims checked; its proof is not verified here). That page
was read against the page images of pages 225, 226 and 228.

- **Field.** `K = Q`, of degree `D = 1`, with ring of integers Z and one
  embedding into C.
- **Normalization.** The paper sets `||alpha||_v = |alpha|_p^[K_v:Q_p]`
  for alpha in Q; over Q the exponent is 1, so the theorem's
  `||.||_v` are the ordinary and p-adic absolute values used in Section
  3.
- **Places.** S must be a finite set of primes of K containing the
  infinite ones. `S = {infinity, 2, 3}` is finite and contains the one
  infinite prime of Q.
- **The subset T.** T must be a nonempty subset of S; `T = {2}`.
- **Dimension.** n must be a nonnegative integer and x a vector in
  `O_K^(n+1)`. Here `n = r - 1 >= 1` and `x = Z` in `Z^r`. The theorem
  is applied at each fixed r, and nothing uniform in n is used.
- **Nondegeneracy (13).** For each nonempty subset of the indices, the
  sum of those coordinates must be nonzero. Every coordinate of Z is a
  positive integer, so every such sum is positive.
- **The norm of x.** Display (2) defines `||x||` as the largest absolute
  value of a conjugate of a coordinate; over Q it is `max_k |Z_k|`.
- **The constant.** C depends only on eps, S, K and n, so here on eps
  and r, and through `eps(lam)` on r and lam. It is the same for every
  T, though only `T = {2}` is used. Its value is not given; Section 6
  records what that leaves unknown. The print does not say that C is
  positive. The proof reads it with `C > 0`, as Section 3 states it:
  with `C <= 0`, (14) would hold for every x satisfying (13) and say
  nothing. This positivity is a reading of the print, neither a
  printed clause nor a consequence of one, and the claim is
  conditional on the theorem so read.
- **Conclusion.** Display (14) is used exactly as printed, with the
  left side bounded above by `a_0 B_0 ... B_(r-2) 2^(-N)` and the right
  side evaluated with `max_k ||Z_k||_2 = 1`.

## 8. Two remarks on claim (i)

**The coefficient cannot be below 1.** For `z = 2^a - 1`, `z + 1 = 2^a`,
so by (F1) the first run has exactly `a = h(z)` odd terms and
`D_r(z) >= h(z)` for every r. A bound `D_r(z) <= lam h(z) + C` with
`lam < 1` fails once a is large.

**At r = 2 the coefficient cannot be 1.** Let `d_0 >= 2`,
`d_1 = 2 * 3^(d_0 - 1) - 1` and `a_0 = (2^(d_1 + 1) - 1) / 3^(d_0)`.
Since `d_1 + 1` is the order of the group of units modulo `3^(d_0)`,
Euler's theorem makes `a_0` an integer, and it is odd. Let
`z = 2^(d_0) a_0 - 1`. Its first run has depth `d_0` and exit
`3^(d_0) a_0 - 1 = 2 (2^(d_1) - 1)`; one even step gives
`2^(d_1) - 1`, whose run has depth `d_1`. So
`D_2(z) = d_0 + d_1` and

    D_2(z) - h(z) = d_1 - log2 a_0 = d_0 log2 3 - 1 - log2(1 - 2^(-d_1 - 1))
                  > d_0 log2 3 - 1,

which is unbounded as `d_0` grows. So no constant C gives
`D_2(z) <= h(z) + C` for every z, and claim (i) needs `lam > 1`.

## 9. What the proof uses

Integrality and positivity enter in several places: the depth of a run
is at most the bit height of its start (F3); Evertse's theorem needs
integer coordinates; the bank `a_0` and the tolls are positive, so no
subsum vanishes; an odd step at most doubles a positive integer (F5);
and the least element of a cycle is at least 1. The
rational cycles of the words `1^k 0 1 0^(n-k-2)` satisfy (H), (P) and
the cycle identity with banks that are rationals of odd denominator,
but their first run has depth k while `z + 1 < 4`; at fixed `m = 2`
their K is unbounded. The
evidence checks this control and a second one: a map affine on
residue classes modulo 30, which lacks the odd-run identity (F1), has a
cycle with one circuit and `k + 1` odd elements for every k: from
`3^k` it multiplies by 5/3 k times to `5^k`, doubles to `2 * 5^k`,
multiplies by 3/5 k times to `2 * 3^k`, and halves back to `3^k`.

The evidence checks, in exact arithmetic: (H), (P), the toll formula,
`N = G_0 + ... + G_(r-2) + D - d_0` and the bounds of Section 2 on real
orbits; the two families of Section 8; the cycle identity and the bound
(L), in its form `x_min < q (120 / ln 2) K^(143/10)`, on the cycles of
the maps `3x + q`, where it cannot fail, since their least elements lie
far below it; and the constants of (L'). Logarithms are compared in
ball arithmetic, not exactly. It does not rerun
Evertse's theorem or L328.
