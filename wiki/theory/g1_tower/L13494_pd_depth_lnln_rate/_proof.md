---
name: theory/g1_tower/L13494_pd_depth_lnln_rate/_proof
desc: |
  Proof of the rate: the facts on present-dominated times proved in
  full (attained future maxima, pd anchors after every time, the exit
  rule 2G < 3d and the height ratio 16), windows of consecutive pd
  anchors at height scales up to exp(exp(2000k)), their count against
  L13493, the constant, a fallback with the 2002 count, three controls,
  and where the method stops.
tags: []
sources: []
created: 2026-11-29T09:40:00Z
updated: 2026-11-29T13:20:03Z
---

# theory/g1_tower/L13494_pd_depth_lnln_rate/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses
one claim,
[[theory/g1_tower/L13493_increasing_hop_window_count/_index|L13493, the window count]],
as its statement says, and through it Evertse and Ferretti's
Theorem 3.1. Everything it uses about present-dominated times is proved
in section 2.

## 1. Conventions

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. Fix a positive
integer `x_0` and write `x_t = T^t(x_0)` and `y_t = x_t + 1 >= 2`. Put

    a_t = v2(y_t)  (the depth),    h_t = log2 y_t,
    B_t = 3 a_t - 2t  (the score),    alpha = log2 3,    b = alpha - 1.

Since `3^5 < 2^8`, `alpha < 8/5` and `b < 3/5`. Here `log2` is the
base-2 logarithm and `ln`, `exp` are natural.

- A time t is **present-dominated (pd)** when `B_t >= B_s` for every
  `s >= t`. Equivalently `3 a_t >= 3 a_(t+j) - 2j` for every `j >= 0`:
  the maximum `D3(x_t) = max_(j>=0) (3 v2(T^j(x_t) + 1) - 2j)` of L527 is
  attained at `j = 0`.
- The orbit is **divergent** when `x_t` tends to infinity.
- **H1** holds when for every V there is `t_V` such that every pd time
  `t >= t_V` has `a_t > V`: the depths tend to infinity along pd times.
- An **anchor** is a time `c >= 0` with `x_c` odd and `c = 0` or
  `x_(c-1)` even; its exit is `e(c) = c + a_c`.

Two step facts:

- (F1) If `x_t` is odd then `y_(t+1) = 3 y_t / 2`; if it is even then
  `y_(t+1) = (y_t + 1)/2 <= y_t`. So `h_s <= h_t + b (s - t)` for
  `s >= t`. Also `a_t <= h_t`, as `2^(a_t)` divides `y_t`.
- (F2) If `x_t` is odd then `a_(t+1) = a_t - 1` and
  `B_(t+1) = B_t - 5`, by the first formula of (F1). If `x_t` is even
  then `a_t = 0` and `B_t = -2t`. Hence the run of odd values from an
  anchor c occupies the times `c, ..., e(c) - 1`, with
  `a_(c+j) = a_c - j`, and `x_(e(c))` is even.

## 2. Present-dominated times

**(P1) The future maximum is attained; pd times occur after every
time.** For every `t_0` and `s >= t_0`, by (F1),

    B_s <= 3 h_s - 2s <= 3 h_(t_0) - 2 t_0 - (2 - 3b)(s - t_0),

and `2 - 3b = 5 - 3 alpha > 0`. So `B_s` tends to minus infinity, only
finitely many `s >= t_0` have `B_s >= B_(t_0)`, and
`M_(t_0) = max_(s>=t_0) B_s` exists. The largest `s >= t_0` with
`B_s = M_(t_0)` is pd, since every later score is at most `M_(t_0)`.

**(P2) A pd time in a run makes its anchor pd.** Let c be an anchor and
`0 <= i < a_c` with `c + i` pd. By (F2), `B_s = B_c - 5(s - c) <= B_c`
for `c <= s <= c + i`, and `B_s <= B_(c+i) <= B_c` for `s >= c + i`. So
c is pd.

**(P3) Under H1, pd anchors occur after every time.** By H1 with
`V = 0` there is `t_1` such that every pd time `t >= t_1` has
`a_t >= 1`, that is, `x_t` odd. Given `t_0`, let `tau >= t_0` be a time
with `x_tau` even (by (F2) a run of odd values ends), and by (P1) let
`t >= max(tau, t_1)` be pd. Then `x_t` is odd, so `t > tau` and the
anchor c of the run containing t satisfies `tau < c <= t`. By (P2), c
is pd, and `c > t_0`.

**(P4) The exit rule.** Assume H1, with `t_1` as in (P3). Let `c >= t_1`
be a pd anchor, `e = e(c)`, and `c'` the next pd anchor after c, which
exists by (P3). Then

    2 (c' - e) < 3 a_(c').

*Proof.* `x_e` is even, so `a_e = 0` and, as `e > t_1`, e is not pd. By
(P1), `M_e > B_e`. Let `s*` be the least `s >= e` with `B_s = M_e`;
then `s* > e`.

- `x_(s*)` is odd: otherwise `B_(s*) = -2 s* < -2e = B_e`.
- `s*` is an anchor: `s* - 1 >= e`, and if `x_(s*-1)` were odd then
  `B_(s*-1) = B_(s*) + 5 > M_e` by (F2).
- `s*` is pd: every `s >= s*` has `B_s <= M_e = B_(s*)`.
- No pd anchor lies strictly between c and `s*`. The times
  `c + 1, ..., e` are not anchors, by (F2). A pd anchor rho with
  `e < rho < s*` would have `B_rho >= B_(s*) = M_e >= B_rho`, so
  `B_rho = M_e`, against the choice of `s*`.

So `c' = s*`, and `B_(c') = M_e > B_e` reads `3 a_(c') - 2c' > -2e`. ∎

Write `G = c' - e` and `d' = a_(c')`, so the rule reads `2G < 3d'`; it
holds even when other runs of odd values lie between e and `c'`.

**(P5) The height ratio.** In the setting of (P4), `h_(c') < 16 h_c`.

*Proof.* `c' - c = a_c + G`, so by (F1)
`h_(c') <= h_c + b (a_c + G)`. Here `a_c <= h_c` and
`G < (3/2) d' <= (3/2) h_(c')`, so
`(1 - 3b/2) h_(c') < (1 + b) h_c`. As `b < 3/5`, `1 - 3b/2 > 1/10` and
`1 + b < 8/5`, so `h_(c') < 16 h_c`. ∎

## 3. The hypothesis to be refuted

Let the orbit be divergent and suppose that

    liminf over pd times t of a_t ln ln h_t / h_t  >  10^7.

By (P1) the pd times are infinitely many, and since `h_t` tends to
infinity the quotient is defined from some time on. Put
`phi(u) = u / ln ln u` for `u > e`. On `[e^e, infinity)`, phi is
increasing, since `ln(phi)' = 1/u - 1/(u ln u ln ln u) > 0` there, and
it tends to infinity.

- There is `T_1` such that `h_t >= e^e` for all `t >= T_1` and
  `a_t > 10^7 phi(h_t)` for every pd time `t >= T_1`.
- H1 holds: given V, choose `W >= e^e` with `10^7 phi(W) > V`, and
  `t_V >= T_1` with `h_t >= W` for `t >= t_V`; every pd `t >= t_V` has
  `a_t > 10^7 phi(h_t) >= 10^7 phi(W) > V`.
- Let `t_1` be as in (P3), `T_2 = max(T_1, t_1)`, `c_*` the first pd
  anchor at or after `T_2`, and `U_* = max(e^e, h_(c_*) + 1)`.

These choices depend only on the orbit.

## 4. A window at a height scale

Fix an integer `k >= 1` and a real `U >= U_*`. The pd anchors `c >= c_*`
with `h_c < U` include `c_*` and are finitely many, as `h_t` tends to
infinity. Let `c^-` be the last of them, `c_0` the next pd anchor after
`c^-`, and `c_1 < ... < c_k` the next k pd anchors after `c_0`; this is
the window `W(U)`, with `x_0` as its positive integer. Then:

- every pd anchor after `c^-` has height at least U, by the choice of
  `c^-`;
- every consecutive pair among `c^-, c_0, ..., c_k` is as in (P4), as
  all lie at or after `T_2 >= t_1`, so `2 G_i < 3 d_(i+1)` in the
  notation of L13493;
- by (P5), `h_(c_0) < 16 h_(c^-) < 16 U` and
  `h_(c_j) < 16^(j+1) U` for `j <= k`;
- every `d_i = a_(c_i)` exceeds `10^7 phi(h_(c_i))`, as `c_i >= T_1`.

**(7) Hop bounds.** If moreover `U <= exp(exp(2000 k))`, every hop of
`W(U)` satisfies

    5000 U / k  <  K_i  <  (5/2) 16^(k+1) U.

*Proof.* Lower: `h_(c_(i+1)) >= U >= e^e`, phi is increasing there, and
`1 <= ln ln U <= 2000 k`, so

    K_i >= d_(i+1) > 10^7 phi(h_(c_(i+1))) >= 10^7 phi(U)
        >= 10^7 U / (2000 k) = 5000 U / k.

Upper: by the gap rule and (F1),

    K_i = G_i + d_(i+1) < (5/2) d_(i+1) <= (5/2) h_(c_(i+1))
        < (5/2) 16^(k+1) U.    ∎

**W(U) is admissible.** If also `U >= k^3`:

- the gap rule holds, as above;
- `N > k * 5000 U / k = 5000 U > 1600 U > 100 h_(c_0)`;
- `N > 5000 k^3 >= 1000 (k+1) log2(2k+2) = 1000 n log2(2n)`, because
  `2k + 2 <= 2^(k+1)` gives `(k+1) log2(2k+2) <= (k+1)^2 <= 4 k^2`.

## 5. The scales and the contradiction

The choices are made in this order. The orbit fixes `T_1`, `T_2`,
`c_*` and `U_*` (section 3). Then fix an integer `k >= ln U_*`; as
`U_* >= e^e`, `k >= 3`. Then put

    U_0 = max(U_*, k^3),    rho = k 16^(k+2),    U_j = U_0 rho^j,
    J = floor((e^(2000 k) - ln U_0) / ln rho).

The scales `U_0, ..., U_J` lie in `[U_0, exp(exp(2000 k))]`, so each
`W(U_j)` is an admissible window of k hops with the bounds (7). The
bound of L13493 does not depend on the orbit or on the scales, so this
order is sound.

**The hops increase.** For `j < J` every hop of `W(U_(j+1))` exceeds
`5000 U_(j+1) / k = 5000 * 16^(k+2) U_j`, which is more than
`(5/2) 16^(k+1) U_j`, a bound for every hop of `W(U_j)`. So for each
`i < k` the i-th hop length increases strictly along
`W(U_0), ..., W(U_J)`, and L13493 gives `J + 1 <= e^(1000 k)`.

**There are too many scales.** Using `ln k < k` and `ln 16 < 3`, and
`k >= ln U_*`,

    ln rho = ln k + (k+2) ln 16 < k + 3(k+2) <= 10 k,
    ln U_0 <= max(k, 3 ln k) <= 3k,

and `e^(1000 k) >= 1 + 1000 k > 13 k`. So

    e^(2000 k) - ln U_0 > 13 k e^(1000 k) - 3k
                        >= 10 k e^(1000 k) >= e^(1000 k) ln rho,

and `J + 1 > (e^(2000 k) - ln U_0) / ln rho > e^(1000 k)`. (In
particular `J >= 0`.) This contradicts `J + 1 <= e^(1000 k)`. So the
liminf is at most `10^7`. ∎

## 6. The constant

The constant `10^7` enters only through the lower bound of (7). Let
`c >= 3.2 * 10^6` replace it. The lower bound becomes
`K_i > c U / (2000 k)`, so `N > c U / 2000 >= 1600 U > 100 h_(c_0)`;
the scale comparison needs only `c 16^(k+2) / 2000 > (5/2) 16^(k+1)`,
that is `c > 312.5`; and `N > 1600 k^3 >= 1000 (k+1) log2(2k+2)` for
`k >= 2`, because `(k+1)^2 <= (9/4) k^2` there and `2250 <= 1600 k`.
Since `k >= 3`, the same proof gives the claim with any
`c >= 3.2 * 10^6` in place of `10^7`. The claim states `10^7`.

## 7. A fallback with the 2002 count

This section proves, conditional on Theorem 20.1 of Evertse and
Schlickewei (2002) as stated in the author preprint that the library
reads, in place of Evertse and Ferretti's Theorem 3.1, that every
divergent positive orbit has

    liminf over pd times t of a_t sqrt(ln ln h_t) / h_t  <=  1.5 * 10^5.

It is not part of the claim and does not use the 2013 theorem.

**7.1 The window count with the 2002 theorem.** Let `k >= 1` and
`n = k + 1`. Every sequence of admissible windows as in L13493's claim
has `M < exp(4 (k+30)^2)`.

*Proof.* Use the notation and sections 1 to 7 of
[the proof page of L13493](../L13493_increasing_hop_window_count/_proof.md),
with one change of height. For an admissible window with primitive
vector x put

    H_2 = (x_0^2 + ... + x_k^2)^(1/2),

the height of x when the infinite place carries the Euclidean norm and
each prime the maximum norm, which is 1 for a primitive vector. As all
`x_j` are positive, `H <= H_2 <= x_0 + ... + x_k <= z_0 + ... + z_k`,
so (H) there gives `N - log2 n <= log2 H <= log2 H_2 < 2N`. At the
infinite place use the ratio `x_j / H_2`; at 2 and 3 keep `r_(j,v)`;
and define `u'_(j,v)` by `ratio = H_2^(-u'_(j,v))`.

- Range: `1 <= x_j <= H_2` gives `0 <= u' <= 1` at inf. At 2 and 3 the
  coordinate ratios lie in `[1/H, 1]`, inside `[1/H_2, 1]`, and the sum
  form gives `u' = N / log2 H_2 <= N / log2 H <= 1000/999`.
- Product: the numerators are those of (M) and the denominators now
  multiply to `H_2^n`, so the product of the ratios is at most
  `2^(-N) m_0 A_0 ... A_(k-1) H_2^(-n)`; the margin of (M) exceeds
  `(3/100) N > (1/100) log2 H_2`, so the `u'` sum to more than
  `n + 1/100`.
- Variation: the differences `u'_(j+1,v) - u'_(j,v)` have the numerators
  of (V) and the denominator `log2 H_2 >= log2 H`, so each of the three
  sums is at most 12.
- Grid: section 7 there applies to `u'` word for word. There are fewer
  than `e^(48 n)` profiles, and for a profile tau with
  `s(tau) > n + 1/200` the exponents `f_(j,v)(tau)`, which are `<= 0`
  and sum to `-(n + 1/200)`, satisfy `ratio <= H_2(x)^(f_(j,v)(tau))`.

The theorem is
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/theorem_20_1|Theorem 20.1 of Evertse and Schlickewei, *A quantitative version of the Absolute Subspace Theorem*]],
J. reine angew. Math. 548 (2002), Section 20. The library reads it in
the author preprint, pages 90–91, displays (20.1)–(20.11), with the
norms and height of displays (3.1)–(3.2) on page 9. In the corpus's
words: let E be a number field, S a finite set of its places with
normalized absolute values extended to the algebraic numbers, `||x||_v`
the Euclidean norm raised to the power `[E_v : R] / [E : Q]` at infinite
places and the maximum norm at finite places, and `H(x)` the product of
these norms over all places. Let
`L_1, ..., L_r` be linear forms of rank n (20.1), each with some
coefficient equal to 1 (20.2); for each v in S let n of them form a
tuple of rank n (20.3), with `Delta_v = ||det||_v` (20.4),
`[E(L) : E] <= D` (20.5) and `H(L) <= H` for the coefficient vectors
(20.6). Let `0 < delta <= 1` and reals `e_iv` satisfy
`sum e_iv <= -n - delta` (20.7) and `sum over v of max_i e_iv <= n`
(20.8). Then the solutions in `Qbar^n` of

    max over sigma of ||L_i^(v)(sigma x)||_v / (Delta_v^(1/n) ||sigma x||_v)
        <= H(x)^(e_iv)    (20.10)

with `H(x) > max(H, n^(2n/delta))` (20.11) lie in at most
`2^(3(n+8)^2) delta^(-n-4) ln(4rD) ln ln(4rD)` (20.9) proper subspaces
defined over E. Each hypothesis was compared with that statement:

| Item | Value here |
| --- | --- |
| E, Galois maximum | `Q`; every sigma fixes the rational x |
| norms and height | Euclidean at inf, maximum at 2 and 3; `H(x) = H_2` for primitive x |
| (20.1), (20.2) | the family `X_0, ..., X_k, X_0 + ... + X_k`, of rank n, each with a coefficient 1; `r = n + 1` |
| (20.3), (20.4) | the tuples of section 5 there; `Delta_v = 1` |
| (20.5) | rational coefficients; `D = 1` |
| (20.6) | Euclidean coefficient heights 1 and `sqrt n`; `H = sqrt n` |
| (20.7) | `sum f = -(n + 1/200)`; `delta = 1/200` |
| (20.8) | all `f <= 0`, so the sum of maxima is at most `0 <= n` |
| (20.10) | `ratio <= H_2(x)^(f_(j,v)(tau))`, from the grid step |
| (20.11) | `log2 H_2 >= N - log2 n >= 1000 n log2(2n) - log2 n > 400 n log2 n`, so `H_2 > n^(400 n) = max(sqrt n, n^(2n/delta))` |

The library holds Theorem 20.1 at read status *claims checked* in the
author preprint, proof not verified; that page records that the
statement has not been compared with the journal edition. Its proof is
not verified here.

*The count.* With `r = n + 1`, `D = 1` and `delta = 1/200`, the count is
`C_2(n) = 2^(3(n+8)^2) 200^(n+4) ln(4(n+1)) ln ln(4(n+1))`, and
`C_2(n) <= e^(3(n+8)^2)`: `3 ln 2 < 2.1`, `ln 200 < 5.3`, and since
`4(n+1) >= 12 > e`, both `ln ln(4(n+1))` and `ln ln ln(4(n+1))` are at
most `ln(4(n+1)) < 4(n+4)`. So

    ln C_2(n) < 2.1 (n+8)^2 + 13.3 (n+4)
              <= 2.1 (n+8)^2 + 0.9 (n+8)^2 = 3 (n+8)^2,

as `(n+8)^2 - 16(n+4) = n^2 >= 0` and `13.3 <= 0.9 * 16`.

*Conclusion.* The vectors of all admissible windows lie in fewer than
`e^(48 n) C_2(n)` proper subspaces defined over `Q`, and section 9 of
L13493's proof page shows that n windows with increasing hops are
independent. As in its section 10,

    M < (n - 1) e^(48 n) C_2(n) <= exp(ln k + 48(k+1) + 3(k+9)^2)
      <= exp(4 (k+30)^2),

because `ln k + 48k + 48 <= 49k + 48 <= (k+30)^2` and
`3(k+9)^2 <= 3(k+30)^2`. ∎

**7.2 The rate.** Let the orbit be divergent and suppose that the
liminf over pd times t of `a_t sqrt(ln ln h_t) / h_t` exceeds `c_2`,
with `c_2 = 1.5 * 10^5`. Put `psi(u) = u / sqrt(ln ln u)`, increasing on
`[e^e, infinity)` since `ln(psi)' = 1/u - 1/(2u ln u ln ln u) > 0`
there, and tending to infinity. Sections 2 to 4 apply with phi replaced
by psi and `10^7` by `c_2`: H1 holds, and the thresholds and windows
are defined as before. As in section 5, fix an integer `k >= ln U_*`,
so `k >= 3`, and put `U_0 = max(U_*, k^3)` and `rho = k 16^(k+2)`.
Put `beta = 4 (k+30)^2` and let the scales `U_j = U_0 rho^j` run in
`[U_0, exp(exp(2 beta))]`. For such U, `ln ln U <= 8 (k+30)^2`, and
`sqrt(8) (k+30) <= 88 k` for `k >= 1`, so

- each hop satisfies `K_i > c_2 U / (88 k) > 1704 U / k`, hence
  `N > 1704 U > 1600 U > 100 h_(c_0)`;
- `N > 1704 k^3 >= 1000 (k+1) log2(2k+2)` for `k >= 2`, as in
  section 6;
- the upper bound `K_i < (5/2) 16^(k+1) U` is unchanged, and the ratio
  `rho = k 16^(k+2)` again makes the hops increase, since
  `1704 * 16^(k+2) > (5/2) 16^(k+1)`;
- with `J = floor((e^(2 beta) - ln U_0) / ln rho)`, the estimates
  `ln rho <= 10k`, `ln U_0 <= 3k` and `e^beta > 13k` give
  `J + 1 > e^beta`.

By 7.1 the J + 1 windows number fewer than `e^beta`, a contradiction.
So the liminf is at most `1.5 * 10^5`, and in particular finite,
conditional on Theorem 20.1. ∎

## 8. Controls

Each control shows where a hypothesis enters; none is used in the
proof.

- **5x+1.** For `x -> (5x+1)/2` (odd), `x/2` (even), the coordinate
  `y = 3x + 1` turns the steps into `5y/2` and `(y+1)/2`. A stretch's
  toll then obeys only `log2 A <= G + (log2 5 - 1) o <= (log2 5) G`, and
  with the same gap rule the toll budget is
  `sum log2 A_i < (3/5)(log2 5) N`, which exceeds N because
  `5^3 > 2^5`; the margin of (M) in L13493 is lost. The coefficient
  `1 - (3/2)(log2 5 - 1) = (5 - 3 log2 5)/2` of the height step (P5) is
  negative for the same reason. The independence of windows with
  increasing hops holds for that map as well, but alone it gives
  nothing.
- **3x-1.** For `x -> (3x-1)/2` (odd), `x/2` (even), the coordinate
  `y = x - 1` gives the steps `3y/2` and `(y-1)/2`. The stretch maps send
  0 to `-1/2`, so the tolls are negative and the window vector has
  coordinates of both signs; the bound `H <= z_0 + ... + z_k` of (H),
  which needs positive coordinates, is no longer available. Also
  `5 -> 7 -> 10 -> 5` is a cycle of this map: a statement about
  divergent orbits says nothing about it.
- **An affine map by residues modulo 9 violates the bound.** In
  `y = x + 1`, send y to `3y` if `3 | y` and `9` does not divide y, to
  `2y/3` if `9 | y`, and to y otherwise; on x these are `3x + 2`,
  `(2x - 1)/3` and x, affine on residue classes modulo 9 and positive on
  positive x. From `y_0 = 3`, by induction `y_(2j) = 3 * 2^j` and
  `y_(2j+1) = 9 * 2^j`, so `a_(2j) = a_(2j+1) = j`, and the scores are
  `B_(2j) = -j` and `B_(2j+1) = -j - 2`. Every even time is pd, since
  all later scores are at most `-j - 1`; no odd time is, since
  `B_(2j+2) = -j - 1 > B_(2j+1)`. At the pd times
  `h_(2j) = j + log2 3`, so `a/h` tends to 1 and
  `a ln ln h / h` tends to infinity on a divergent orbit. Its steps are
  not those of section 2 of L13493's proof page (the odd-run law and the
  stretch maps with their positive odd tolls), so the claim is not a
  consequence of the pd definition alone.

## 9. Where the method stops

Suppose only `a_c >= sqrt(h_c)` at late pd anchors. In a window at
scale U this guarantees hops of at least `sqrt U`, so only
`N >= k sqrt U`, and `N >= 100 h_(c_0) >= 100 U` then needs
`U <= k^2 / 10^4`. For the hops to increase from a scale U to a larger
scale U', a smallest new hop, guaranteed only to exceed `sqrt U'`, must
exceed a largest old hop, which can be as large as
`(5/2) 16^(k+1) U`; that needs `U' > (25/4) 16^(2k+2) U^2`, far above
`k^2 / 10^4`. So not even two scales fit, and the argument gives
nothing. More generally the scales must reach `ln ln U` of order k to
supply `e^(O(k))` windows, while `N >= 100 h_(c_0)` asks for hops of at
least about `100 U / k`. This heuristic, which is not a proved limit,
suggests that the method needs depths of order at least `h / ln ln h`,
and that smaller depths need a different supply of windows or a
different way to pay for their starting heights.

Finite checks of sections 2 and 4 to 8 are in `evidence/main.py`;
the claim page lists them. They accompany this proof and do not replace
it.
