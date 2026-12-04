---
name: theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_proof
desc: |
  Proof of the count of fast crossings from the deepest half of their
  runs and of the ceilings it gives: the elementary facts, the retained
  runs of a crossing, the vector of a crossing with its saving and
  sizes, the local inequalities at infinity, 2 and 3, the grid of
  exponent profiles, Theorem 3.1 of Evertse and Ferretti, independence
  at separated scales, the count and its bound, the segment bound, the
  three statements for cycles, and the check of the theorem's
  hypotheses.
tags: []
sources: []
created: 2026-12-03T03:05:06Z
updated: 2026-12-04T02:15:00Z
---

# theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
Theorem 3.1 of Evertse and Ferretti (2013) as published and L328 as its
card states it. Every other step is proved here. The facts of
Section 1, the identity (P) of Section 3 and the lemma of Section 7 are
also in the proof of L13500; they are repeated here with their proofs,
so that this proof uses no statement of L13500 or of L13501.

## 1. Conventions and elementary facts

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x, on the positive
integers; ln is the natural logarithm. Write

    b = log2(3/2) = log2 3 - 1,    h(x) = log2(x + 1).

Since `3^5 < 2^8`, `b < 3/5`. Let `x_0, x_1, ...` be the orbit of a
positive integer, and `z_0, ..., z_M` the first terms of `M + 1`
consecutive maximal odd runs. Put `h_i = h(z_i)`. A **circuit** is a
maximal odd run with the even terms after it, so `z_i` and `z_(i+1)`
bound circuit i.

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
`h_(i+1) <= h_i + b d_i <= (1 + b) h_i = (log2 3) h_i < 2 h_i`.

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

## 2. A fast crossing and its retained runs

For each integer `j >= 0` such that some `i <= M` has
`h_i >= 16^j h_0`, let `t_j` be the least such i. Fix an integer
`r >= 2` and an integer `j >= 0` such that `t_(j+1)` is defined and
`p := t_(j+1) - t_j <= r`. Put `U = 16^j h_0`.

**(C1)** `t_j < t_(j+1)`, `h_(t_j) < 2U`, `h_i < 16U` for every
`i < t_(j+1)`, and `h_(t_(j+1)) >= 16U`. If `j = 0` then `t_0 = 0` and
`h_0 = U`. If `j >= 1` then `t_j >= 1` and `h_(t_j - 1) < U`, so
`h_(t_j) < 2U` by (F4). In both cases `h_(t_j) < 16U`, so
`t_(j+1) > t_j`. The rest is the definition of `t_(j+1)`.

**(C2)** The runs of the circuits `t_j, ..., t_(j+1) - 1` have total
depth `W > 23U`. By (F2) the height rises by b per odd step and does
not rise otherwise, so
`W >= (h_(t_(j+1)) - h_(t_j))/b > 14U / b > (70/3) U > 23U`.

**Retained runs.** Of the p runs, choose the `ceil(p/2)` of largest
depth, ties broken by position. Of the chosen runs, retain those of
depth at least `U/(4r)`, and call the other runs of the crossing
**omitted**. Let s be the number of retained runs, D their total
depth, and `V = W - D` the total depth of the omitted runs.

**(R1)** `s <= ceil(r/2)`, `D >= W/2 - U/4 > (45/4) U`, and
`V <= D + U/2`. The chosen runs can be matched with the others so that
each chosen run is at least as deep as its partner, with one chosen run
left over when p is odd; so the chosen runs have total depth at least
`W/2`. The chosen runs that are not retained number at most
`ceil(r/2) <= (r + 1)/2`, each of depth below `U/(4r)`, so their depth
is below `(r + 1) U/(8r) <= (3/16) U < U/4`. This gives the bound on D,
and `W/2 - U/4 > (23/2 - 1/4) U`. Finally
`V = W - D <= W/2 + U/4 <= D + U/2`.

Let `h_f` be the height at the first retained run, and O the number of
odd steps of omitted runs that lie between the first retained run and
the last one.

**(R2)** `h_f + b O < 2U + b V`, and

    D - h_f - b O > (2/5) D - (23/10) U > (44/225) D > (19/100) D.

Only omitted runs lie between circuit `t_j` and the first retained
run, and their depth is at most `V - O`. By (F2),
`h_f <= h_(t_j) + b (V - O) < 2U + b (V - O)`. Then by (R1) and
`b < 3/5`,
`D - h_f - b O > D - 2U - (3/5)(D + U/2) = (2/5) D - (23/10) U`, and
`U < (4/45) D` gives `(2/5 - 92/450) D = (44/225) D`.

**(R3)** `2 <= s`, and `D < 16 s U`. A single retained run would have
`D = d_0 <= h_f` by (F3), against (R2). Each retained run starts before
`t_(j+1)`, at a height below `16U`, so its depth is below `16U`.

Index the retained runs `0, ..., s - 1` in order, with depths `d_i`
and banks `a_i`. For `0 <= i <= s - 2` the stretch from the exit of
retained run i to the start of retained run `i + 1` begins with an even
step (the exit is even by (F1)); let it have `G_i >= 1` steps, `o_i` of
them odd, and toll `B_i`. Its odd steps are those of omitted runs, so
`o_0 + ... + o_(s-2) = O`. Put

    L_i = G_i + d_(i+1),    E_i = d_i + o_i,
    S_i = L_0 + ... + L_(i-1)  (S_0 = 0),    N = S_(s-1),
    e_i = E_i + ... + E_(s-2)  (e_(s-1) = 0).

By (F7), `2^(L_i) a_(i+1) = 3^(E_i) a_i + B_i`. The stretches may be
arbitrarily long and may contain any number of omitted runs, deep or
shallow.

## 3. The vector of a crossing

Define positive integers

    Z_0 = 3^(e_0) a_0,    Z_(i+1) = 2^(S_i) 3^(e_(i+1)) B_i  (0 <= i <= s - 2).

**(P) Partial sums.** For `0 <= i <= s - 1`,
`Z_0 + ... + Z_i = 2^(S_i) 3^(e_i) a_i`. At `i = 0` both sides agree;
the step from i to `i + 1` is
`2^(S_i) 3^(e_(i+1)) (3^(E_i) a_i + B_i) = 2^(S_i + L_i) 3^(e_(i+1)) a_(i+1)`.
Since each `a_i` is odd, the 2-adic valuation of the i-th partial sum is
exactly `S_i`; the whole sum is `Z_* = 2^N a_(s-1)`. `Z_0` is odd, and
`Z_(i+1)` has valuation `S_i`.

**(S1) The saving.**
`sigma := N - log2 a_0 - sum_i log2 B_i > (44/225) D > (19/100) D`,
and `sigma <= N`. Here `N = G_0 + ... + G_(s-2) + D - d_0`,
`log2 a_0 = h_f - d_0`, and `log2 B_i <= G_i + b o_i` by (F6). The
stretch lengths cancel: `sigma >= D - h_f - b O`, and (R2) applies. The
second bound holds because `a_0 >= 1` and every `B_i >= 1`.

**(S2)** `N < 4D + 3U < (64/15) D`. From the first retained start to
the last retained exit there are `D + O` odd steps and
`(G_0 + ... + G_(s-2)) - O` even steps, ending at a positive exit. By
(F5), with the start below `2^(h_f)`,
`G_0 + ... + G_(s-2) <= D + 2 O + h_f`. By the first line of the proof
of (R2), `h_f + 2 O < 2U + b (V - O) + 2 O <= 2U + 2V`. So
`N < 2D + 2V + 2U <= 4D + 3U` by (R1), and `3U < (4/15) D`.

**(S3)** The start of the last retained run is below `16U` in height,
so `log2 a_(s-1) < 16U` and
`log2 Z_* < 4D + 19U < (256/45) D < 6D`.

**(S4) Hops.** `U/(4r) < L_i < 69 r U`: `L_i > d_(i+1) >= U/(4r)`, and
`L_i <= N < (64/15) D < (64/15) 16 s U < 69 r U` by (R3) and `s <= r`.

**(S5) Height.** Let `g = gcd(Z_0, ..., Z_(s-1))` and
`H = max_k Z_k / g`, the projective height of Z. Since `Z_0` is odd, g
is odd; it divides `2^N a_(s-1)`, hence `a_(s-1)`. The sum of
`Z_k / g` is `2^N (a_(s-1)/g) >= 2^N`, so `s H >= 2^N`; and H is at
most the sum. So `N - log2 s <= log2 H < 6D`.

**Eligible scales.** Call the scale U eligible when
`U >= 10^4 r log2(2r)`. Then
`log2 s <= log2 r <= U/(2 * 10^4) < D/225000`, and (S1), (S5) give

    (S6)   log2 H > (44/225 - 1/225000) D > (18/100) D,
           log2 H > (18/100)(45/4) U > 2U >= 2 * 10^4 r log2(2r) >= 100 s log2 s,

so `H >= s^(100 s)` and `H > 1`.

## 4. The local inequalities

Use the places infinity, 2 and 3 of Q, with the ordinary absolute value
and `|p^k u|_p = p^(-k)` for u prime to p. Take the linear forms in
`X_0, ..., X_(s-1)`:

    at infinity and at 3:  F_(k,v) = X_k              (0 <= k <= s - 1),
    at 2:                  F_(0,2) = X_0 + ... + X_(s-1),
                           F_(k,2) = X_k              (1 <= k <= s - 1).

At each place the forms are linearly independent with determinant 1.
Put `||Z||_v = max_k |Z_k|_v` and `rho_(k,v) = |F_(k,v)(Z)|_v / ||Z||_v`.

**(L1) Range.** `1/Z_* <= rho_(k,v) <= 1`. The upper bound is the
definition of the norm at infinity and at 3, and the ultrametric
inequality for the sum at 2. For the lower bound: at infinity
`rho >= 1/max_k Z_k >= 1/Z_*`. At 2, `||Z||_2 = 1` since `Z_0` is odd,
`|F_(0,2)(Z)|_2 = 2^(-N) >= 1/Z_*` and `|Z_k|_2 >= 1/Z_k >= 1/Z_*`. At 3,
`rho >= |Z_k|_3 >= 1/Z_k >= 1/Z_*`.

**(L2) The product.**
`Pi = prod_v prod_k rho_(k,v) <= 2^(-sigma) H^(-s)`. For each k let
`Z_k'` be the part of `Z_k` prime to 6, so
`|Z_k| |Z_k|_2 |Z_k|_3 = Z_k'`. At 2 the form `F_(0,2)` replaces
`|Z_0|_2 = 1` by `2^(-N)`. So the numerator of Pi is
`2^(-N) prod_k Z_k' <= 2^(-N) a_0 B_0 ... B_(s-2) = 2^(-sigma)`, because
`Z_0' <= a_0` and `Z_(i+1)' <= B_i`. The denominator is
`(||Z||_inf ||Z||_2 ||Z||_3)^s = (max_k Z_k / 3^mu)^s` with mu the
least 3-adic valuation of the `Z_k`; `3^mu` divides g, so the
denominator is at least `H^s`.

**Exponents.** Put `u_(k,v) = -log_H rho_(k,v)`. By (L1), (S3), (S6),
(L2) and (S1),

    0 <= u_(k,v) < 6D / ((18/100) D) < 34,
    sum_(k,v) u_(k,v) >= s + sigma / log2 H > s + (19/100)/6 = s + 19/600.

**(L3) Variation.** For each place v,
`V_v = |u_(1,v) - u_(0,v)| + ... + |u_(s-1,v) - u_(s-2,v)| < 100`. Since
`log2 ||Z||_v` does not depend on k,
`V_v = (1/log2 H) sum_k |log2 |F_(k+1,v)(Z)|_v - log2 |F_(k,v)(Z)|_v|`.
We use `log2 H > (18/100) D` (S6), `N < (64/15) D` (S2),
`e_0 = E_0 + ... + E_(s-2) <= D + O <= D + V <= 2D + U/2 < (92/45) D`
by (R1), `log2 3 < 8/5`, and
`log2 a_0 + sum_i log2 B_i = N - sigma < N`.

- At infinity write `Z_k = 2^(alpha_k) 3^(beta_k) w_k`, with
  `(alpha_0, beta_0, w_0) = (0, e_0, a_0)` and
  `(alpha_(i+1), beta_(i+1), w_(i+1)) = (S_i, e_(i+1), B_i)`. The alpha
  are nondecreasing up to `S_(s-2) <= N`, the beta nonincreasing from
  `e_0` to 0, and the variation of `log2 w_k` is at most twice the sum
  of the `log2 w_k`, which are nonnegative. So the sum of the changes of
  `log2 Z_k` is below
  `3N + (8/5)(92/45) D < (64/5 + 736/225) D = (3616/225) D < 17 D`.
- At 3, `log2 |Z_k|_3 = -(log2 3)(beta_k + v3(w_k))`, and
  `(log2 3) v3(w_k) <= log2 w_k`. So the sum of the changes is below
  `(8/5)(92/45) D + 2N < (2656/225) D < 12 D`.
- At 2 the valuations of the form values are N, then `S_0 = 0`, then
  `S_1, ..., S_(s-2)`, so the sum of the changes is
  `N + S_(s-2) <= 2N < (128/15) D < 9 D`.

Each is below `17 D`, and `17 / (18/100) < 95 < 100`.

## 5. Fixed systems

For each place v and each k put `g_(k,v) = floor(150 s u_(k,v))`. The
**profile** of Z at v is `(g_(0,v), ..., g_(s-1,v))`; the triple of the
three profiles is the **type** of Z.

**(G1)** `0 <= g_(k,v) <= 5100 s`, and since
`|floor(p) - floor(q)| < |p - q| + 1`, the sum of
`|g_(k+1,v) - g_(k,v)|` is below `150 s V_v + s - 1 < 15001 s - 1`.

**(G2) Number of profiles.** A profile is fixed by its first entry,
with at most `5100 s + 1` values, and its `s - 1` increments, integers
whose absolute values sum to at most `15001 s - 1`. The vectors of
`s - 1` nonnegative integers with sum at most T number
`C(T + s - 1, s - 1)`, and each has at most `2^(s-1)` choices of signs.
So there are at most

    P(s) = (5100 s + 1) 2^(s-1) C(15002 s - 2, s - 1)

profiles at each place, and at most `P(s)^3` types.

**(G3) The system of a type.** Put `u'_(k,v) = g_(k,v) / (150 s)`.
Then `u_(k,v) - 1/(150 s) < u'_(k,v) <= u_(k,v)`, so the sum of the
`3s` truncated exponents exceeds `s + 19/600 - 12/600 > s + 1/100`. Let
`kappa = (s + 1/100) / sum_(k,v) u'_(k,v)`, in `(0, 1)`, and

    d_(k,v) = -kappa u'_(k,v).

Then every `d_(k,v) <= 0` and their sum is `-(s + 1/100)`. Since
`H > 1` and `u_(k,v) >= u'_(k,v) >= kappa u'_(k,v) >= 0`,

    rho_(k,v) = H^(-u_(k,v)) <= H^(d_(k,v))    for every k and v.

The numbers `d_(k,v)` depend on the type only. So every vector Z of a
fast crossing at an eligible scale, with s retained runs, satisfies the
fixed system of its type.

## 6. Applying Theorem 3.1

Fix `s >= 2` and a type. Theorem 3.1 of Evertse and Ferretti, with
`n = s`, `eps = 1/100`, the forms of Section 4, `d_(k,v)` as in (G3),
`R = s + 1`, `D = 1` and `H* = 1`, says that the nonzero `x` in
`Qbar^s` with `rho_(k,v)(x) <= H(x)^(d_(k,v))` at every place and form,
and `H(x) >= s^(100 s)`, lie in at most

    N_EF(s) = 10^15 4^s s^14 ln(300 (s + 1)) ln(100 ln(3 (s + 1)))

proper linear subspaces of `Qbar^s` defined over Q. Section 12 checks
each hypothesis. For a vector of integers, `H(x)` is the largest
absolute value of a coordinate divided by their gcd, which is the H of
(S5), so (S6) puts every Z of the type above the height bound. Taking
all types: **for each `s >= 2`, the vectors Z with s retained runs of
all fast crossings at eligible scales, on all orbits, lie in the union
of at most `P(s)^3 N_EF(s)` proper subspaces of `Q^s`.**

## 7. Independence at separated scales

Let

    q(r) = ceil(log16(276 r^2)),

so that `16^(q(r)) >= 276 r^2 = 4 * 69 r^2`.

**Lemma.** On one segment, let `j_1 < j_2 < ... < j_s` be indices of
fast crossings at eligible scales, all with s retained runs and all
congruent modulo `q(r)`. Then their vectors `Z^(1), ..., Z^(s)` are
linearly independent.

*Proof.* Write `L_i^(a)`, `S_i^(a)` for the hops and partial hop sums
of row a. For `a < c`, `j_c >= j_a + q(r)`, so the scales satisfy
`U_c >= 276 r^2 U_a`, and by (S4) every hop of row c exceeds
`U_c / (4r) >= 69 r U_a`, which exceeds every hop of row a. Hence for
`a < c` and columns `i < k`,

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
  `16^j <= 16^j h_0 < 10^4 r log2(2r)`, using `h_0 >= 1`, so there are
  at most `I(r) = ceil(log16(10^4 r log2(2r)))` of them.
- Split the fast crossings at eligible scales into classes by their
  number s of retained runs, `2 <= s <= ceil(r/2)`, and by j modulo
  `q(r)`. By Section 6, assign to each crossing of a class with s
  retained runs one of at most `P(s)^3 N_EF(s)` proper subspaces that
  contains its vector. If one subspace were assigned s crossings of one
  class, their s vectors would lie in a proper subspace of `Q^s`,
  against the Lemma. So the class has at most
  `(s - 1) P(s)^3 N_EF(s)` crossings.

Hence the number of fast crossings is at most

    F(r) = I(r) + q(r) sum_(s=2)^(ceil(r/2)) (s - 1) P(s)^3 N_EF(s),

which depends on r only. For `r = 2` the sum is empty.

**A crossing takes at least 5 circuits.** By (C1) the height grows by
a factor above 8 over a crossing, and by (F4) by a factor at most
`log2 3` over a circuit; `(log2 3)^4 < 8` because `(log2 3)^2 < 64/25`
and `(64/25)^2 < 8`. So no crossing takes at most 4 circuits, whatever
`F(2)`, `F(3)` and `F(4)` are.

## 9. F(r) < r^22 e^(A r + 81)

Put

    A' = 3 ln(30004 e) + ln 4,    A = A'/2,    C = A ln 16.

In ball arithmetic, done by the evidence, `35.3135 < A' < 35.3136`,
`17.6567 < A < 17.6568` and `48.9549 < C < 48.9550`.

Write `t(s) = (s - 1) P(s)^3 N_EF(s)`. Bound each factor for `s >= 2`:
`5100 s + 1 <= 5101 s`;
`C(15002 s - 2, s - 1) <= C(15002 s, s) <= (15002 e)^s`, by Pascal's
rule and `C(n, k) <= (e n / k)^k`; and `ln y < y` for `y > 0`, so
`ln ln(300 (s + 1)) < ln 300 + ln(s + 1)` and
`ln ln(100 ln(3 (s + 1))) < ln 100 + ln ln(3 (s + 1)) < ln 300 + ln(s + 1)`.
So

    ln P(s) <= ln 2550.5 + ln s + s ln(30004 e),
    ln N_EF(s) < 15 ln 10 + s ln 4 + 14 ln s + 2 ln 300 + 2 ln(s + 1),

and with `ln(s - 1) <= ln s`,

    ln t(s) < g(s) = c_g + A' s + 18 ln s + 2 ln(s + 1),
    c_g = 3 ln 2550.5 + 15 ln 10 + 2 ln 300 < 69.479.

Let `r >= 3` and `S = ceil(r/2) >= 2`. Since g increases, the sum over
s is below `(S - 1) e^(g(S))`. Also `q(r) <= r`: by evaluation at
`r = 3, 4`, and for `r >= 5` because
`q(r) < 1 + log16 276 + 2 log16 r < 3.03 + 0.73 ln r <= r`. And
`I(r) <= r + 3 < e^(g(S))`, since `2 * 10^4 r^2 <= 16^(r + 3)`. So
`F(r) < r S e^(g(S))`. With `S <= (r + 1)/2`, `S + 1 <= (r + 3)/2` and
`ln(1 + y) <= y`,

    ln F(r) < A (r + 1) + c_g + ln r + 19 ln((r + 1)/2) + 2 ln((r + 3)/2)
            <= A r + 22 ln r + (A + c_g - 21 ln 2 + 25/r),

and `A + c_g - 21 ln 2 + 25/3 < 80.92 < 81`. At `r = 2`,
`F(2) = I(2) = 4`. So `F(r) < r^22 e^(A r + 81)` for every `r >= 2`,
which with Section 8 is claim (a).

**Values.** By the evidence, `ln F(r)` is below 112.42, 112.71, 155.10
and 155.10 at `r = 3, 4, 5, 6`, and `ln F(r) - A r - 22 ln r` is at
most 35.28 for `2 <= r <= 400`, its largest value there being at
`r = 3`. The count of L13500 is `e^(95 r/2)`; `ln F(r) < 95 r/2` for
every `r >= 2`, since `A r + 22 ln r + 81 < 95 r/2` for `r >= 6` and
the values above settle `r <= 5`.

## 10. Claim (b): the segment bound

Let `M >= 1` and let `r >= 2` be an integer. Put

    J = floor(log16(max_(i <= M) h_i / h_0)) >= 0.

Then `t_0, ..., t_J` are defined and `t_(J+1)` is not, so exactly the J
integers `0, ..., J - 1` have `t_(j+1)` defined, and by (C1) the sets
of circuits `t_j, ..., t_(j+1) - 1` are disjoint subsets of
`{0, ..., M - 1}`. A crossing that takes more than r circuits takes at
least `r + 1` of the M, so there are at most `M/(r + 1)` of them; at
most `F(r)` take at most r. Since `max_i h_i / h_0 < 16^(J+1)`,

    (B)    ln(max_i h_i / h_0) < ln 16 (1 + M/(r + 1) + F(r)).

**The choice of r.** Let `0 < delta <= 1`, `lam = ln(1/delta) >= 0`,
`T = T(delta) = (30000/delta)(1 + lam)`, and let `x >= T` be real. Put

    eta = delta / (2 ln 16),    B = A + eta,    r = floor(x/B).

So `C + delta = ln 16 (B + eta)`, `r >= 2`, and `r + 1 > x/B`. We show

    (T1)   F(r) <= (eta/2) e^x / x,
    (T2)   (2x + 7/2)/ln 16 + 1 <= (eta/2) e^x / x.

*(T1).* By Section 9 and `r <= x/B`,
`ln F(r) < 22 ln(x/B) + A x/B + 81`. Since `x - A x/B = (eta/B) x`,
(T1) follows from

    (eta/B) x >= 81 - 22 ln B + ln(2/eta) + 23 ln x.

Here `eta <= 1/(2 ln 16)`, so `2 ln 16 * B <= 2 ln 16 * A + 1 < 99` and
`eta/B > delta/99`; `22 ln B >= 22 ln A > 63.16`; and
`ln(2/eta) = ln(4 ln 16) + lam < 2.41 + lam`. So it is enough that

    phi(x) := delta x / 99 - 23 ln x >= 20.25 + lam.

The derivative of phi is nonnegative for `x >= 2277/delta`, and
`T >= 30000/delta`. At `x = T`: `delta T/99 > 303 (1 + lam)`, and
`23 ln T = 23 (ln 30000 + lam + ln(1 + lam)) < 237.2 + 46 lam`. So
`phi(T) > 65.8 + 257 lam >= 20.25 + lam`.

*(T2).* For `x >= 30000` the left side is below x. On the right,
`delta >= 30000/x`, so `(eta/2) e^x / x >= 30000 e^x / (4 ln 16 * x^2)`,
which exceeds x because `e^x > x^3`.

*Claim (b).* Let `ln M >= T(delta)` and take `x = ln M`. By (B),
`r + 1 > x/B`, (T1) and (T2), whose left side is at least 1,

    ln(max_i h_i / h_0) < ln 16 (B + eta/2 + eta/2) M / ln M = (C + delta) M / ln M. ∎

## 11. Claim (c): cycles

Let a positive cycle have n elements in one least period, K of them
odd, and m circuits, and let `K >= 2`.

**The least element.** The least element `x_min` is odd, since
otherwise `T(x_min) < x_min`, and its predecessor y is even, since for
odd y, `x_min = (3y + 1)/2 > y`. So `x_min` starts a circuit. List the
circuit starts in the order of the cycle as
`z_0 = x_min, z_1, ..., z_(m-1)`, and `z_m = z_0`. By (F1) circuit i
has `d_i = v2(z_i + 1)` odd elements, so `K = d_0 + ... + d_(m-1)`.

T permutes the elements of the cycle, so the product of `T(x)/x` over
them is 1; the ratio is `1/2` at even x and `(3/2)(1 + 1/(3x))` at odd
x. Hence `n - K log2 3 = sum_(x odd) log2(1 + 1/(3x))`, a sum of K
positive terms each at most `1/(3 x_min ln 2)`. L328 with `p = n`,
`q = K` gives `n - K log2 3 > 1/(360 K^(133/10))`, so
`x_min < (120 / ln 2) K^(143/10)`. Since `120/ln 2 + 1 < 175` and
`log2 175 < 77/10 <= (77/10) log2 K`,

    h_0 = h(x_min) < 22 log2 K,    ln h_0 < ln(22 / ln 2) + ln ln K < 7/2 + ln ln K.

**The inequality (K).** `z_0, ..., z_m` start `m + 1` consecutive
maximal odd runs of the orbit of `x_min`, and they include every
circuit start of the cycle. Let `h_max` be the largest bit height of a
circuit start. By (F3), `K <= m h_max`. So by (B) with `M = m`, for
every integer `r >= 2`, writing `Y = ln K`,

    (K)    Y - ln Y < a(r) := ln m + 7/2 + ln 16 (1 + m/(r + 1) + F(r)).

**The comparison.** The function `u - ln u` increases on `u >= 1`. So
if a real `Y_1 >= 1` has `Y_1 - ln Y_1 >= a(r)` for some r, then
`Y < Y_1`: otherwise `Y - ln Y >= Y_1 - ln Y_1 >= a(r)`.

**(c1).** Let `0 < delta <= 1` and `x = ln m >= T(delta)`. Take r, eta
and B as in Section 10 and `Y_1 = (C + delta) m / x`. By
`r + 1 > x/B` and (T1),
`a(r) < x + 7/2 + ln 16 + ln 16 (B + eta/2) m/x`, so by (T2)

    Y_1 - a(r) > ln 16 (eta/2) m/x - x - 7/2 - ln 16 >= x.

And `ln Y_1 = ln(C + delta) + x - ln x <= x`, since
`C + delta < 50 < x`. So `Y_1 - ln Y_1 > a(r)`, and
`ln K < (C + delta) m / ln m`. ∎

**(c2).** Take `r = 6` and `Y_1 = lam_0 m` with
`lam_0 = ln(log2 3)`. The condition `Y_1 - ln Y_1 >= a(6)` reads

    psi(x) := (lam_0 - (ln 16)/7) e^x - 2x - 7/2 - ln lam_0 - ln 16 (1 + F(6)) >= 0,    x = ln m.

By the evidence, in ball arithmetic with the exact `F(6)`:
`lam_0 - (ln 16)/7 > 0.0644`, and `psi(159) > 0`. The derivative of psi
is positive for `x >= 4`. So for `ln m >= 159`, `ln K < m ln(log2 3)`.
∎

With `r = 5` the coefficient is `lam_0 - (ln 16)/6 < 0`, so the same
argument gives nothing there; and `psi(158) < 0`.

**(c3).** First, every positive cycle with `K >= 2` has
`ln K < 3m + 5`. By (F4), `h_max <= (log2 3)^(m-1) h_0`, so
`ln K <= ln m + lam_0 m + ln h_0 < ln m + lam_0 m + 7/2 + ln ln K`;
with `ln ln K <= (ln K)/2`, `ln m <= m - 1` and `2 lam_0 < 1` this
gives `ln K < 2 (m - 1) + m + 7`.

Let `0 < delta <= 1`, `T = T(delta)` and `ln ln K >= T + 2`. If
`ln m < T`, then `ln K < 3 e^T + 5 < e^(T + 2)`, which is false; so
`ln m >= T`, and by (c1), with `L = ln K`,
`L < (C + delta) m / ln m`. Suppose `m <= L ln L / (C + delta)`. The
function `m / ln m` increases for `m >= e`, so

    L < (C + delta) (L ln L / (C + delta)) / ln(L ln L / (C + delta))
      = L ln L / (ln L + ln ln L - ln(C + delta)) < L,

because `ln L >= T + 2 > 50 > C + delta`. This is absurd, so
`m > (ln K)(ln ln K)/(C + delta)`. ∎

## 12. The hypotheses of Theorem 3.1

The statement used is Theorem 3.1 with (3.1) to (3.10), journal pages
523 and 524, as the library holds it
([[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|its result page]],
read status claims checked; its proof is not verified here).

- **Field.** `K = Q`. The normalized absolute values of Q are the
  ordinary ones. The Galois group acts trivially on rational vectors,
  so the maximum over sigma in (3.7) is the value at x itself.
- **Dimension.** `n = s >= 2`, as Theorem 3.1 requires, by (R3).
- **Places.** `S = {infinity, 2, 3}`, a finite subset of the places of
  Q. The count (3.10) does not depend on the number of places.
- **Forms, (3.1).** At each place the s forms of Section 4 are linearly
  independent: at infinity and 3 they are the coordinates; at 2 the
  matrix of `X_0 + ... + X_(s-1), X_1, ..., X_(s-1)` is triangular with
  ones on the diagonal.
- **Determinants, (3.6).** All three determinants are `+-1`, so
  `A_v = 1` at every place.
- **Heights and degrees of the coefficients, (3.2).** Every coefficient
  is 0 or 1, so `H*(L) = 1` and `[Q(L) : Q] = 1`; hence `H* = 1` and
  `D = 1`.
- **Number of distinct forms, (3.3).** The union over the three places
  is `X_0, ..., X_(s-1)` and the sum: `s + 1` forms, so `R = s + 1`.
- **Exponents, (3.4) and (3.5).** The `d_(k,v)` of (G3) are at most 0
  and sum to `-(s + 1/100)`, so `eps = 1/100`, within `0 < eps <= 1`.
  They are fixed for each type, as the theorem requires; Section 5
  reduces the variable exponents of the vectors to finitely many fixed
  systems.
- **The system, (3.7).** Each vector Z of the type satisfies
  `rho_(k,v)(Z) <= A_v H(Z)^(d_(k,v))` with `A_v = 1`, by (G3), with the
  sup norms `||x||_v = max_k |x_k|_v` of the theorem.
- **Height cutoff, (3.9).** The cutoff is
  `C_1 = max((H*)^(1/(3RD)), n^(n/eps))`, here `s^(100 s)`. Eligible
  scales give `H(Z) >= s^(100 s)` by (S6); the scales below are counted
  separately in Section 8.
- **Count, (3.10).** With natural logarithms the bound reads
  `10^9 2^(2n) n^14 eps^-3 log(3 eps^-1 R D) log(eps^-1 log 3RD)`; at
  these values it is `N_EF(s)` of Section 6. The conclusion is a union
  of proper subspaces defined over Q for the whole solution set of one
  fixed system; it bounds the number of subspaces, not the heights of
  the solutions.

## 13. What the proof uses, and what is not optimized

Integrality and positivity enter through (F3), through the positivity
of the tolls and banks, and through `h_0 >= 1`; the rapid growth of
the height enters through (C2), which makes the retained depth D
exceed the height `h_f` at which it starts. Without that growth the
saving of (S1) can be negative: on each of the 400 windows of the
evidence, which are windows of orbits of integers and not fast
crossings, with the retained runs chosen by the same rule, both
`D - h_f - b O` and the saving are negative. And two windows with
equal hops never give
the reverse-diagonal valuation of Section 7, so the separation of
scales is what makes the determinant nonzero there.

The constants are not tuned. The factor 16, the share `1/2` of the
runs that is chosen, the threshold `U/(4r)`, the grid `150 s`, the
value `eps = 1/100` and the constants 18/100, 34 and 100 of Sections 3
and 4 are one workable choice, and how far another choice lowers C was
not worked out. The grid matters: a grid of `300 s` in Section 5, which
leaves more room in (G3), gives
`(1/2) ln 16 (3 ln(60004 e) + ln 4) < 51.84` in place of C. No choice
of these constants changes the order `m / ln m`: the count of Section 8
is single exponential in r because of the factor `4^s` of `N_EF(s)` and
of the number of profiles, and both remain.

The evidence checks, in exact arithmetic: the rational constants of
Sections 2 to 5 and 7; (R1) on lists of depths; (F6), (F7), (P), the
saving in the form `sigma >= D - h_f - b O`, the even-step count of
(S2), (S5), the product (L2) and the three variation sums of (L3)
before division, on windows of orbits whose retained runs are chosen by
the rule of Section 2, with deep and shallow omitted runs between them;
the determinant and its valuation on families of windows with separated
hops; and (F3) and (F4) at every circuit start of the orbits of the odd
numbers below `2^16`. In ball arithmetic it checks the values of A',
A, C and `c_g`, the bound of Section 9 with its steps for
`2 <= r <= 400`, the numbers of (T1), and `psi(159) > 0 > psi(158)`.
It does not rerun Theorem 3.1. No orbit it follows crosses a factor 16
in bit height: the claim is an upper bound, and these checks test its
steps, not instances of it.
