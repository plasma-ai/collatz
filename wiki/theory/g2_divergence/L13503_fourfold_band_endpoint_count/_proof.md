---
name: theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof
desc: |
  Proof of the endpoint count in fourfold bands: the labels and the affine
  identity, the least residue, the advances of a clean block and their
  schedules, records and their number, the label strings of a piece, the
  small endpoints, a separation lemma from the finite-place Subspace
  theorem in two variables, the four pieces and their numerators, the
  fourth moment, the target bins, the exponents and the order of choices,
  the sampling clause, the cycle clause, and what the proof does not give.
tags: []
sources: []
created: 2026-11-29T23:41:52Z
updated: 2026-11-30T01:34:45Z
---

# theory/g2_divergence/L13503_fourfold_band_endpoint_count/_proof

[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|..]]

***

Proof of [the claim](_index.md). Clause (a) is sections 1 to 9, clause (b)
is section 10 and clause (c) is section 11. Section 12 says what the
proof does not give. The proof uses one published theorem, stated in
section 7, and no claim of the corpus.

## 1. Conventions

All logarithms written `log2` and `log3` are to base 2 and 3. Put

    alpha = log2 3,    d = 2 - alpha,    h = 1 - d^2,
    g = (1 - 2d) log2 6 + d log2 15,    tau = (7/10) alpha - 1.

Then `d = log2(4/3)`, and `h = (1 - 2d) + d alpha`. Numerically
`alpha = 1.58496...`, `d = 0.41503...`, `h = 0.82774...`,
`g = 2.06075...` and `tau = 0.10947...`.

**The odd map.** For an odd positive integer z put `e(z) = v2(3z + 1)`,
which is at least 1, and `O(z) = (3z + 1) / 2^(e(z))`, an odd positive
integer. Since `e(z) >= 1`,

    O(z) <= (3z + 1)/2 <= 2z.                                    (1.1)

A **path** of length n is a sequence `z_0, ..., z_n` of odd positive
integers with `z_(i+1) = O(z_i)`; write `e_i = e(z_i)`. Its **edge** i,
for `0 <= i < n`, is the step from `z_i` to `z_(i+1)`.

**Bands.** Let `X >= 2` be real. A **band system below X** is a finite
list of reals `L_1 < ... < L_J` with

    L_1 >= 1,    L_(j+1) >= 8 L_j,    4 L_J <= X.

Its **bands** are the intervals `[L_j, 4 L_j)`, which are pairwise
disjoint, and U is their union. An edge of a path is **clean** when its
two ends lie in one common band, and **exceptional** otherwise.

**The clock and the counted set.** Put

    k = ceil((7/10) log2 X),    q = 3^k,    H = q / X.

So `X^tau <= H <= 3 X^tau`. For `eps > 0` let `E(X, U, eps)` be the set
of the endpoints `z_k` of the paths of length k with `z_0` and `z_k` in U
and with at most `eps k` exceptional edges. Such paths are called
**admissible**. Their intermediate values may lie outside U and may
exceed X.

**Clause (a).** There are a real `eps_0` with `0 < eps_0 <= 10^-4` and a
real `X_0` such that `#E(X, U, eps_0) <= X^0.499` for every real
`X >= X_0` and every band system below X.

Throughout, "for large X" means for every X above a threshold that
depends on nothing but the integer m and the real `eps` fixed in
section 9. No threshold depends on the band system or on a path.

## 2. Labels and the affine identity

Fix X, a band system and a path of length k.

**Labels.** If `z_i` lies in the band `[L, 4L)`, put `b_i = 0` when
`z_i < 2L` and `b_i = 1` when `z_i >= 2L`. If `z_i` is outside U, put
`b_i = 0`. Put

    t_i = 2 - b_i,    v_i = t_i z_i,
    a_i = e_i - b_i + b_(i+1)   (0 <= i < k),
    A_i = a_0 + ... + a_(i-1),    S_i = e_0 + ... + e_(i-1).

The **toll** `t_i` is 1 or 2. If `z_i` is in the band `[L, 4L)` then
`2L <= v_i < 4L`. Every `a_i` is at least 0, because `e_i >= 1` and
`b_i <= 1`. Also

    A_i = S_i + b_i - b_0.                                        (2.1)

**Lemma 2.1 (the identity).** For `0 <= i < k`,
`2^(a_i) v_(i+1) = 3 v_i + t_i`. Hence for `0 <= j <= k`,

    2^(A_k - A_j) v_k = 3^(k-j) v_j +
        sum_{i=j}^{k-1} 3^(k-1-i) 2^(A_i - A_j) t_i.              (2.2)

*Proof.* `2^(a_i) v_(i+1) = 2^(e_i - b_i + b_(i+1)) (2 - b_(i+1)) z_(i+1)`.
Since `2^b (2 - b) = 2` for b in `{0, 1}`, this is
`2^(1 - b_i) 2^(e_i) z_(i+1) = t_i (3 z_i + 1) = 3 v_i + t_i`. Here
`2^(1 - b_i) = t_i`. The identity holds on every edge, clean or not.
(2.2) follows by induction on k - j. ∎

**Lemma 2.2 (the least residue).** Let `0 <= j < k` and `n = k - j`. If
`v_k < 3^n`, then `v_k` is the least nonnegative residue modulo `3^n` of

    2^(-(A_k - A_j)) sum_{i=j}^{k-1} 3^(k-1-i) 2^(A_i - A_j) t_i,

where the negative power of 2 is the inverse modulo `3^n`. So the
advances `a_j, ..., a_(k-1)` and the tolls `t_j, ..., t_(k-1)` determine
`v_k`, and with the last label `b_k` they determine `z_k = v_k / t_k`.

*Proof.* Reduce (2.2) modulo `3^n`; the term `3^n v_j` vanishes because
`v_j` is an integer. ∎

For an admissible path, `z_k < X`, so `v_k < 2X`, and `2X < q` for large
X because `q >= X^(1 + tau)`. So Lemma 2.2 applies with `j = 0`.

**Lemma 2.3 (the budget of the advances).** For an admissible path,
`A_k <= log2 X + 2k + 1 <= (24/7) k + 1`.

*Proof.* The product of the ratios `z_(i+1) / z_i = (3 + 1/z_i) / 2^(e_i)`
gives `2^(S_k) = (z_0 / z_k) * product of (3 + 1/z_i) <= X 4^k`, since
`z_0 < X` and `z_k >= 1`. By (2.1), `A_k <= S_k + 1`. Last,
`log2 X <= (10/7) k`. ∎

## 3. The advances of clean edges

**Lemma 3.1.** Let edge i be clean, with both ends in the band
`[L, 4L)`, and put `w = log2(z_i / L)` and
`delta_i = log2(1 + 1/(3 z_i))`. Then

    a_i = floor(w + alpha + delta_i) - floor(w),

and `a_i` is 1 or 2. If `a_i = 1`, the labels `(b_i, b_(i+1))` are not
`(0, 1)`. If edges i and i+1 are both clean, `a_i + a_(i+1) >= 3`, so
they are not both of advance 1.

*Proof.* `0 <= w < 2` and `b_i = floor(w)`. Also
`log2(z_(i+1) / L) = w + alpha + delta_i - e_i`, which lies in `[0, 2)`
with integer part `b_(i+1)`. So
`b_(i+1) = floor(w + alpha + delta_i) - e_i`, and the formula for `a_i`
follows from `a_i = e_i - b_i + b_(i+1)`. Now `0 < delta_i <= log2(4/3) = d`,
so `1 < alpha + delta_i <= 2`, and the difference of the two integer
parts is 1 or 2. If `a_i = 1` then `e_i = 1 + b_i - b_(i+1)`, and
`e_i >= 1` gives `b_i >= b_(i+1)`.

If edges i and i+1 are clean, they share the vertex `z_(i+1)` and the
bands are disjoint, so all three values lie in one band. The same
computation over two steps gives
`a_i + a_(i+1) = floor(w + 2 alpha + delta_i + delta_(i+1)) - floor(w)`,
which is at least 3 because `2 alpha > 3`. ∎

For a positive integer j let `||j alpha||` be the distance from
`j alpha` to the nearest integer. It is positive, because `2^p = 3^j`
has no solution in positive integers. For an integer `m >= 1` put

    gamma_m = min over 1 <= j <= m of ||j alpha||,

and fix a real `Z_m >= 1` with `m / (3 Z_m ln 2) < gamma_m`.

**Lemma 3.2 (schedules of a clean block).** Let `m >= 1`. There is a
set `Sch_m` of at most `(m + 1)^2` sequences in `{1, 2}^m`, depending
only on m, with these properties. Let edges `i_0, ..., i_0 + m - 1` of
a path be clean and let the `m + 1` values at their ends be at least
`Z_m`. Then `(a_(i_0), ..., a_(i_0 + m - 1))` lies in `Sch_m`. Every
sequence of `Sch_m` that arises this way has more than `d m - 2`
entries equal to 1.

*Proof.* Consecutive clean edges share a vertex and the bands are
disjoint, so the `m + 1` values `y_0, ..., y_m` lie in one band
`[L, 4L)`. Put `u = log2(y_0 / L)` and
`c_i = sum_{j < i} log2(1 + 1/(3 y_j))`, so that
`0 <= c_i <= i / (3 Z_m ln 2) < gamma_m` and `c_0 = 0`. As in Lemma 3.1,
the advance of the i-th of these edges is `f_(i+1) - f_i` with

    f_i = floor(u + i alpha + c_i)    (0 <= i <= m).

Put `g_i = floor(u + i alpha)`. Then `f_i - g_i` is 0 or 1, and it is 1
only if the fractional part of `u + i alpha` lies in `[1 - c_m, 1)`. If
that held for two indices `i < i'`, then
`||(i' - i) alpha|| <= c_m < gamma_m`, against the choice of `gamma_m`.
So at most one index is raised, and it is not 0. The sequence
`(g_i - g_0)` equals `(floor(u' + i alpha))`, where `u'` is the
fractional part of u, and it depends only on the arc that contains `u'`
among the at most `m + 1` arcs into which the fractional parts of
`-i alpha`, for `0 <= i <= m`, cut `[0, 1)`. So `(f_i - f_0)` takes at
most `(m + 1)(m + 1)` values, whatever the band and the path.

The advances are 1 or 2 and their sum is `f_m - f_0`, which is less than
`m alpha + c_m + 1`. So the number of entries 1 is
`2m - (f_m - f_0) > d m - c_m - 1 > d m - 2`. ∎

## 4. Records

Fix an integer `m >= 8`, the real `Z = Z_m`, and a real `eps` with
`0 < eps <= 10^-4`. Fix X and a band system.

A **range** is an interval of edge positions `[j, k)`, and it comes cut
into at most six consecutive intervals, its **pieces**. Each piece is
cut into consecutive **blocks** of m positions, with fewer than m
positions left at its end. The cuts depend only on k and on quantities
fixed with X; they do not depend on the path.

Let a path be admissible with every value at least Z. A block is
**marked** when one of its m edges is exceptional. The **record** of
the path on the range is the set of its marked blocks together with the
advances `a_i` at every position i of the range.

A record determines a set `Pi` of positions: i is in `Pi` when i and
`i + 1` lie in one unmarked block and `a_i = 1`.

**Lemma 4.1.** Let a path have the record with set `Pi`.

- (i) The pairs `{i, i + 1}`, for i in `Pi`, are disjoint, and each lies
  in one piece.
- (ii) For i in `Pi`, the tolls `(t_i, t_(i+1))` are not `(2, 1)`.
- (iii) Each piece I contains at least `d |I| - Delta` positions of
  `Pi`, where `Delta = (3/m + d m eps) k + d m`.

*Proof.* (i) and (ii) are Lemma 3.1 on the edges of an unmarked block,
which are clean; labels `(0, 1)` are tolls `(2, 1)`. For (iii), an
unmarked block has more than `d m - 2` advances equal to 1 by Lemma 3.2,
and at most one of them is at its last position, so the block has at
least `d m - 3` positions of `Pi`. Here `d m - 3 > 0`. The piece has at
least `|I| / m - 1` blocks, and at most `eps k` of them are marked,
since the path has at most `eps k` exceptional edges. So I holds at
least

    (|I| / m - 1 - eps k) (d m - 3)
        >= d |I| - 3 |I| / m - d m (1 + eps k)

positions of `Pi`, and `|I| <= k`. ∎

**Lemma 4.2 (the number of records).** The number of records on a
given range, over all admissible paths with every value at least Z, is
at most `2^((rho + o(1)) k)` as X grows, where

    rho = rho(m, eps) = 2 log2(m + 1) / m + H2(eps) +
          (24/7 + m eps) H2(m eps / (24/7 + m eps))

and `H2(x) = -x log2 x - (1 - x) log2(1 - x)`. The term `o(1)` depends
on m and `eps` only.

*Proof.* There are at most `k / m` blocks. At most `eps k` are marked,
so the marked set is one of at most `sum_{j <= eps k} binom(k, j)` sets,
which is at most `2^(H2(eps) k)`. On each unmarked block the advances
form a sequence of `Sch_m`: at most `(m + 1)^(2 k / m)` choices in all.
The other positions of the range are those of the marked blocks and of
the at most six remainders, at most `l = m eps k + 6 m` positions, and
which positions they are is fixed by the marked set. The advances there
are nonnegative integers whose sum is at most `A_k`, hence at most
`T = (24/7) k + 1` by Lemma 2.3. With T and l rounded down to integers,
there are at most `binom(T + l, l)` such lists, and
`binom(a + b, b) <= 2^((a + b) H2(b / (a + b)))`.
Dividing the logarithm of the product by k and letting k grow gives
`rho`. ∎

**The values below Z.** If some value of a path is below Z, let `z_i`
be the first such value. The endpoint is `O` applied `k - i` times to
`z_i`. So the endpoints of all such paths number at most `(k + 1) Z`.

## 5. The label strings of a piece

Fix a record on a range. A **string** on a piece I is a choice of a
toll in `{1, 2}` at each position of I. It is **allowed** when its
tolls at i and `i + 1` are not `(2, 1)` for every i of `Pi` in I. By
Lemma 4.1 the allowed strings on I form a product: three states,
`(2, 2)`, `(1, 2)` and `(1, 1)`, on each pair, and two at every other
position. With `p_I` the number of positions of `Pi` in I, their number
is

    3^(p_I) 2^(|I| - 2 p_I) = 2^(|I|) (3/4)^(p_I)
        <= 2^(|I| - d (d |I| - Delta)) = 2^(h |I| + d Delta),      (5.1)

since `log2(4/3) = d` and `h = 1 - d^2`. The tolls of every path with
this record form an allowed string on each piece.

## 6. The small endpoints

Put `Y_0 = X^(19/20)` and `n = ceil(log3(4 Y_0))`. For large X,
`n < k`, because `19 / (20 alpha) < 7/10`.

**Lemma 6.1.** The endpoints `z_k <= Y_0` of the admissible paths with
every value at least Z number at most
`2 * 2^((rho + o(1)) k) * 2^(h n + d Delta)`.

*Proof.* Take the range `[k - n, k)` as a single piece. Then
`v_k <= 2 z_k <= 2 Y_0 < 3^n`. By Lemma 2.2 with `j = k - n`, the
endpoint is determined by the record, the tolls on the range and `b_k`.
The tolls form an allowed string. Count records by Lemma 4.2 and strings
by (5.1). ∎

## 7. A separation lemma from the Subspace theorem

**The published theorem.**
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem, as the library holds it from Corvaja and Zannier's paper of 2005]],
states the following. Let S be a finite set of places of the rationals
that contains the infinite one, and for each v in S let
`L_(1,v), ..., L_(r,v)` be linearly independent linear forms in r
variables with rational coefficients. For every `delta > 0`, the
nonzero integer vectors x with

    product over v in S and 1 <= i <= r of |L_(i,v)(x)|_v
        <= ||x||^(-delta)

lie in finitely many proper rational subspaces. Here `|p|_p = 1/p`, the
norm is the largest absolute value of a coordinate, and x need not be
primitive. It is used below with `r = 2` and `S = {infinity, 2, 3}`
only; a proper rational subspace of the plane is then the origin or a
line through it.

**Lemma 7.1 (separation).** Let `C > 0` and `c > 0`, and assume the
theorem above. There is `X_1 = X_1(C, c)` such that the following holds
for every real `X >= X_1`. Let P be a power of 3 and D a power of 2,
both greater than 1, with `P D <= X^C`; let `M >= 1` be real; and let w
be an integer with

    |w| <= X^(-c) min(P, D, M),    ||D' w / P|| <= 4 / M,          (7.1)

where `D'` is an inverse of D modulo P and `||.||` is the distance to
the nearest integer. Then `w = 0`.

*Proof.* Suppose `w` is not 0. Let u be the integer with
`u = D' w (mod P)` and `|u| <= P/2`. Then `|u| / P = ||D' w / P||`, so
`|u| <= 4 P / M`. Since `D u = w (mod P)`, there is an integer v with
`D u - P v = w`. Put `x = D u` and `y = P v`, so `x - y = w`.

`u` is not 0: otherwise P divides w, and `0 < |w| < P`. `v` is not 0:
otherwise D divides w, and `0 < |w| < D`. So x and y are nonzero.

Take the forms `x` and `x - y` at infinity, and `x` and `y` at 2 and at
3. Each pair is independent. D divides x and P divides y, so
`|x|_2 <= 1/D`, `|y|_3 <= 1/P`, and the other two finite absolute values
are at most 1. The product of the six values is at most

    |D u| |w| / (D P) = |u| |w| / P <= 4 |w| / M <= 4 X^(-c).

Also `|x| <= D P / 2` and `|y| <= |x| + |w| <= D P`, so the norm of
`(x, y)` is at most `X^C`. Put `delta = c / (2C)`. For `X^(c/2) >= 4`
the product is at most `X^(-c/2)`, which is at most the norm to the
power `-delta`. So `(x, y)` satisfies the inequality of the theorem for
this fixed system of forms and this `delta`.

The theorem gives finitely many lines through the origin, depending only
on C and c, that contain every such vector. `(x, y)` is on none of the
two axes. On a line `y = lambda x` we have
`|1 - lambda| = |w| / |x| <= |w| / D <= X^(-c)`. If `lambda = 1` then
`w = 0`. Among the finitely many lines, those with `lambda` different
from 1 have `|1 - lambda|` bounded below by a positive constant, so
they are excluded once X exceeds a bound that depends on the lines
only. ∎

The list of lines is not computable from the statement of the theorem,
so `X_1` is not effective.

## 8. The large endpoints

Fix a real Y with `Y_0 <= Y <= X`. This section bounds the number of
endpoints in `[Y, 2Y)` of the admissible paths with every value at
least Z.

**The pieces.** Put

    M = ceil(q / Y),    r = floor((19/20) log3 H),
    s_1 = floor(k / 4),    s_(l+1) = s_l + r   (1 <= l <= 4).

As X grows, `r / k` tends to `(19/20) tau / ((7/10) alpha)`, which lies
between 0.0937 and 0.0938. So for large X, `r >= 1` and `s_5 < 2k/3`.
Take the range `[0, k)` with the six pieces

    [0, s_1),  I_1 = [s_1, s_2),  ...,  I_4 = [s_4, s_5),  [s_5, k).

**The contribution of a piece.** Fix a record. For a piece `I = [s, t)`
and a string `lambda` on I put

    P = 3^t,    D = 2^(A_k - A_s),
    C(lambda) = sum_{i=s}^{t-1} 3^(t-1-i) 2^(A_i - A_s) lambda_i,

and let `x_I(lambda)` in `[0, 1)` be the least nonnegative residue of
`D' C(lambda)` modulo P, divided by P, with `D'` an inverse of D modulo
P. The numbers P and D depend on the record and the piece only. The
part of the sum of Lemma 2.2 (with `j = 0`) from the positions of I is
`3^(k-t) 2^(-(A_k - A_s)) C(lambda)` modulo q, and for an integer c the
residue of `3^(k-t) c` modulo `3^k`, divided by `3^k`, is the residue of
c modulo `3^t`, divided by `3^t`. So, for a path with this record and
with toll strings `lambda_0, ..., lambda_5` on the six pieces,

    v_k / q = x_0 + x_1 + x_2 + x_3 + x_4 + x_5   (mod 1),         (8.1)

where `x_l` stands for `x_I(lambda_l)` on the l-th piece.

**Lemma 8.1 (the rise).** On a path, let a stretch from `z_i` to
`z_(i')` contain j exceptional edges. Then
`z_(i') <= 4 * 8^j * z_i`.

*Proof.* The stretch consists of the j exceptional edges and of at most
`j + 1` maximal runs of clean edges. A run stays in one band, so its
last value is less than 4 times its first. An exceptional edge at most
doubles the value, by (1.1). ∎

**Lemma 8.2 (the numerators).** Let the record be that of an admissible
path with every value at least Z and with endpoint in `[Y, 2Y)`. For
large X, the following hold for each of the pieces `I_1, ..., I_4`,
with its P and D.

- (i) `0 < C(lambda) <= 128 r 3^(r-1) (X / Y) 8^(2 eps k)` for every
  string `lambda` on the piece, allowed or not.
- (ii) If `w = C(lambda_1) + C(lambda_2) - C(lambda_3) - C(lambda_4)`
  for four strings on the piece, then `|w| <= X^(-0.003) min(P, D, M)`.
- (iii) `P D <= X^4`.

*Proof.* Let `z_0, ..., z_k` be such a path, with labels `b_i` and with
`b <= eps k` exceptional edges. By Lemma 8.1 applied from `z_i` to `z_k`
and from `z_0` to `z_i`,

    Y / (4 * 8^b) <= z_i <= 4 * 8^b X    (0 <= i <= k).

Since `eps <= 10^-4`, `8^b <= 2 X^0.00021`, so every `z_i` exceeds
`X^0.9` for large X, and the product of `1 + 1/(3 z_j)` over all
`j < k` is at most 2. For `s <= i <= k`, the product of the ratios
`z_(j+1) / z_j` gives `2^(S_i - S_s) = 3^(i-s) (z_s / z_i)` times the
product of `1 + 1/(3 z_j)` over `s <= j < i`, and by (2.1)

    2^(A_i - A_s) = 2^(b_i - b_s) 2^(S_i - S_s)
        <= 2 * 3^(i-s) * 16 * 8^(2b) (X / Y) * 2
        = 64 * 3^(i-s) (X / Y) 8^(2b).                             (8.2)

The left side is fixed by the record. So (8.2) holds for every string,
and summing over the r positions with tolls at most 2 gives (i).

For (ii): `|w|` is at most twice the bound of (i). With `M >= q / Y`,

    |w| / M <= 256 r 3^(r-1) 8^(2 eps k) X / q
        <= (256/3) r H^(-1/20) 8^(2 eps k),

because `3^r <= H^(19/20)`. Now `H >= X^tau`, `8^(2 eps k) <= 2 X^0.00042`
and `r <= k`, and `tau / 20 - 0.00042 > 0.004`. So
`|w| <= X^(-0.004) M` for large X. Next, `M <= q / Y + 1`, and
`q / Y <= 3 X^((7/10) alpha - 19/20)`, whose exponent is below 0.16; so
`M <= X^0.16` and `|w| <= X^0.156`. Each of the four pieces has
`t > s >= floor(k/4)`, so `P >= 3^(k/4 - 1)`, which exceeds `X^0.2`
because `(7/40) alpha > 0.2`. By (2.1), `A_k - A_s >= k - s - 1`, and
`s < 2k/3`, so `D >= 2^(k/3 - 1)`, which exceeds `X^0.2` because
`7/30 > 0.2`. Hence `|w| <= X^0.156 <= X^(-0.003) min(P, D)`.

For (iii): `P <= q` and `D <= 2^(A_k) <= 2 X 4^k` by Lemma 2.3, so
`P D <= 2 X 12^k`, and `1 + (7/10) log2 12 < 4`. ∎

**The bins and the energy.** Fix a record as in Lemma 8.2. M is an
integer. For `l = 1, ..., 4` and a residue j modulo M let `F_l(j)` be
the number of allowed strings `lambda` on `I_l` with
`floor(M x_l(lambda)) = j`. Let `En(F_l)` be the number of quadruples of
allowed strings on `I_l` whose bins satisfy
`j_1 + j_2 = j_3 + j_4 (mod M)`.

**Lemma 8.3 (the fourth moment).** Assume the theorem of section 7. For
large X, `En(F_l) <= 6^(r - 2 p_l) 15^(p_l)`, where `p_l` is the number
of positions of `Pi` in `I_l`. Hence
`En(F_l) <= 2^(g r + log2(12/5) Delta)`.

*Proof.* Take such a quadruple and let w be as in Lemma 8.2 (ii). Each
`M x - j` lies in `[0, 1)`, so `M (x_1 + x_2 - x_3 - x_4)` differs from
a multiple of M by less than 2, and `x_1 + x_2 - x_3 - x_4` is
`D' w / P` modulo 1. So `||D' w / P|| <= 4 / M`. By Lemma 8.2 the
hypotheses of Lemma 7.1 hold with `(C, c) = (4, 0.003)`, and so `w = 0`
for `X >= X_1(4, 0.003)`:

    C(lambda_1) + C(lambda_2) = C(lambda_3) + C(lambda_4).         (8.3)

Write `sigma_i` for the sum of the tolls of `lambda_1` and `lambda_2` at
position i, and `sigma'_i` for those of `lambda_3` and `lambda_4`. Both
lie in `{2, 3, 4}`, and (8.3) reads

    sum_{i=s}^{t-1} 3^(t-1-i) 2^(A_i - A_s) (sigma_i - sigma'_i) = 0.

Modulo 3 only the term `i = t - 1` remains, with a coefficient prime to
3, so `sigma_(t-1) = sigma'_(t-1) (mod 3)`; the two differ by at most
2, so they are equal. Remove that term, divide by 3 and repeat. So
`sigma_i = sigma'_i` at every position.

It remains to count the quadruples of allowed strings with equal toll
sums at every position. The allowed strings are a product, so the count
is a product over the pairs and the other positions. At a single
position, the four tolls in `{1, 2}` with `t_1 + t_2 = t_3 + t_4`
number 6: the sums 2, 3, 4 arise in 1, 2, 1 ways, and
`1 + 4 + 1 = 6`. On a pair, the states are `(2, 2)`, `(1, 2)`, `(1, 1)`.
Their six unordered sums `(4, 4)`, `(3, 4)`, `(3, 3)`, `(2, 4)`,
`(2, 3)`, `(2, 2)` are distinct; three arise in one ordered way and
three in two, so the quadruples number `3 + 3 * 4 = 15`. This gives
`6^(r - 2p) 15^p = 6^r (5/12)^p`. By Lemma 4.1 (iii),
`p >= d r - Delta`, and `6^r (5/12)^(d r - Delta)` equals
`2^(g r + log2(12/5) Delta)` because `g = log2 6 - d log2(12/5)`. ∎

**Lemma 8.4.** For nonnegative functions `F_1, ..., F_4` on the
residues modulo M and every residue j, the number
`(F_1 * F_2 * F_3 * F_4)(j)`, the sum of
`F_1(j_1) F_2(j_2) F_3(j_3) F_4(j_4)` over `j_1 + j_2 + j_3 + j_4 = j`,
is at most the product of the `En(F_l)^(1/4)`, where `En(F)` is the sum
of `F(j_1) F(j_2) F(j_3) F(j_4)` over `j_1 + j_2 = j_3 + j_4`.

*Proof.* With the Fourier transform
`F^(x) = sum_j F(j) exp(-2 pi i x j / M)`, the convolution at j is
`(1/M) sum_x F_1^(x) F_2^(x) F_3^(x) F_4^(x) exp(2 pi i x j / M)`. Its
absolute value is at most `(1/M) sum_x` of the product of the
`|F_l^(x)|`, and Hölder's inequality with four exponents 4 bounds this
by the product of the `((1/M) sum_x |F_l^(x)|^4)^(1/4)`. By
orthogonality `(1/M) sum_x |F^(x)|^4 = En(F)`. ∎

**Lemma 8.5 (the count).** Assume the theorem of section 7. For large
X, the endpoints in `[Y, 2Y)` of the admissible paths with every value
at least Z number at most

    18 * 2^((rho + o(1)) k) *
        2^(h (k - 4r) + g r + (2d + log2(12/5)) Delta).

*Proof.* Fix a record of such a path, the last label `b_k`, and allowed
strings `lambda_0` and `lambda_5` on the two outer pieces. A path with
these data and endpoint in `[Y, 2Y)` has `0 < v_k < 4Y`, so by (8.1)
the sum `x_1 + x_2 + x_3 + x_4` lies, modulo 1, in a fixed open arc of
length `4Y / q`. Multiply by M: with `j_l = floor(M x_l)`, the sum
`j_1 + j_2 + j_3 + j_4` lies, modulo M, in the image of a fixed open
real interval of length `4 M Y / q + 4`. Since `M <= q / Y + 1` and
`Y <= X < q / 4`, this length is less than 9, so the interval contains
at most 9 integers. By Lemma 8.4 and Lemma 8.3, the allowed quadruples
`(lambda_1, ..., lambda_4)` with such a bin sum number at most
`9 * 2^(g r + log2(12/5) Delta)`.

By Lemma 2.2 each choice of the record, of `b_k` and of the six strings
gives at most one endpoint. The outer strings number at most
`2^(h (k - 4r) + 2 d Delta)` by (5.1), `b_k` has two values, and the
records are counted by Lemma 4.2. ∎

## 9. The exponents and the order of choices

Put `kappa(m, eps) = 3/m + d m eps`, so that `Delta = kappa k + d m`.
The two limiting exponents are

    eta_s = 19 h / (20 alpha) = 0.49613...,
    eta_l = (7/10) h - (19/20) (tau / alpha) (4h - g) = 0.49738... .

Call a pair `(m, eps)`, with `m >= 8` an integer and `0 < eps <= 10^-4`,
**admissible** when

    eta_s + (7/10) (rho + d kappa) < 0.499,
    eta_l + (7/10) (rho + (2d + log2(12/5)) kappa) < 0.499.        (9.1)

Admissible pairs exist. As `eps` tends to 0 with m fixed, `rho` tends
to `2 log2(m + 1) / m` and `kappa` to `3/m`, and both tend to 0 as m
grows; and `eta_s` and `eta_l` are below 0.499.

*Proof of clause (a).* Fix an admissible pair `(m, eps)` and put
`eps_0 = eps` and `Z = Z_m`. Let X be large and take a band system below
X. The set `E(X, U, eps_0)` is covered by three sets.

- The endpoints of paths with a value below Z: at most `(k + 1) Z`.
- The endpoints at most `Y_0`: by Lemma 6.1, at most
  `2^(h n + (rho + d kappa) k + o(k))`. Here `n / log2 X` tends to
  `19 / (20 alpha)` and `k / log2 X` to `7/10`, so this is
  `X^(eta_s + (7/10)(rho + d kappa) + o(1))`.
- The endpoints above `Y_0`: they lie in the intervals `[Y, 2Y)` with
  `Y = 2^i Y_0`, `i >= 0` and `Y < X`, of which there are at most
  `log2 X`. By Lemma 8.5 each holds at most
  `2^(h k - (4h - g) r + (rho + (2d + log2(12/5)) kappa) k + o(k))`
  endpoints. Here `r / log2 X` tends to `(19/20) tau / alpha`, so the
  total is `X^(eta_l + (7/10)(rho + (2d + log2(12/5)) kappa) + o(1))`.

By (9.1) each of the three is at most `X^0.499 / 3` for large X. The
thresholds depend on m and `eps` only, through the lemmas above and
through `X_1(4, 0.003)`. ∎

The order of the choices is: m, then `eps`, then `Z_m`, then `X_0`.

**The size of the tolerance.** The pair `(m, eps) = (40000, 10^-9)` is
admissible, and `(40000, 2.5 * 10^-9)` is not; the evidence evaluates
(9.1) for both in ball arithmetic. So clause (a) holds with
`eps_0 = 10^-9`. No attempt is made here to find the largest admissible
value. Clause (b) then tolerates a fraction `eps_0 / 16` of values
outside the bands, which is below `10^-10`.

## 10. Clause (b): an orbit with distinct values

Let `(z_i)` be an orbit of O with pairwise distinct values. Let
`X >= X_0`, take a band system below X with J bands, and let W be a set
of N consecutive indices of which at most `eps_0 N / 16` have their
value outside U. Let `D_0` be the number of those indices.

**The exceptional edges.** For a real z let the **rank** of z be the
number of j with `L_j <= z`. An edge with both ends in U and in
different bands lowers the rank: by (1.1) the value at most doubles,
and `2 z < 8 L_j <= L_(j+1)` for z in `[L_j, 4 L_j)`, so the edge
cannot pass to a higher
band. For the same reason the rank rises by at most 1 on any edge. An
edge can raise the rank only if one of its ends is outside U, and at
most `2 D_0` edges inside W have such an end. So inside W the rank
rises by at most `2 D_0` in all; it then falls by at most `2 D_0 + J`
in all, since it lies between 0 and J. Each exceptional edge inside W
either has an end outside U or lowers the rank by at least 1. So W
contains at most `4 D_0 + J` exceptional edges.

**The windows.** If `N <= k` there is nothing to prove. Otherwise, for
each of the `N - k` indices i of W with `i - k` in W, consider the path
`z_(i-k), ..., z_i`. It is admissible for `eps_0` unless one of its two
ends is outside U, which happens for at most `2 D_0` values of i, or it
has more than `eps_0 k` exceptional edges. Each exceptional edge lies in
at most k of these paths, so the second case happens for at most
`(4 D_0 + J) / eps_0` values of i. Since `D_0 <= eps_0 N / 16`, at
least

    N - k - N/8 - N/4 - J / eps_0 >= N/2 - k - J / eps_0

of the paths are admissible. Their endpoints are distinct and lie in
`E(X, U, eps_0)`. By clause (a),

    N <= 2 X^0.499 + 2k + 2 J / eps_0.

Here `J <= 1 + (1/3) log2(X / 4)`, since `L_J >= 8^(J-1)` and
`4 L_J <= X`. This is clause (b). ∎

## 11. Clause (c): cycles in one fourfold band

Let C be a cycle of O, that is a finite set of odd positive integers
that O permutes cyclically, with K elements, all in `[z, 4z)` for a
real `z >= X_0 / 4`. Put `X = 4z` and take the band system with the one
band `[z, 4z)`. For each y in C, the path of length k that ends at y,
obtained by going k steps backward around the cycle, has all its values
in the band. It has no exceptional edge. So C is contained in
`E(X, U, eps_0)`, and `K <= (4z)^0.499` by clause (a).

Let n be the sum of `e(x)` over x in C; it is the number of points of
the corresponding cycle of the shortcut map. The product of
`O(x) / x = (3 + 1/x) / 2^(e(x))` over C is 1, so

    n - K alpha = sum over x in C of log2(1 + 1/(3x)),

which is positive and at most `K / (3 z ln 2)`. Hence

    K (n - K alpha) <= K^2 / (3 z ln 2)
        <= (4^0.998 / (3 ln 2)) z^(-0.002) < 2 z^(-0.002).

This is clause (c). ∎

## 12. What the proof does not give

These remarks are not part of the claim.

**Nothing at an explicit size.** `X_0` comes from `X_1(4, 0.003)` in
Lemma 7.1 and is not effective. The step from equal bin sums to (8.3)
is false at an explicit size: at `X = 2^48`, in the band `[2^46, 2^48)`,
three true paths give two pairs of strings in the piece `[8, 11)` whose
bin sums agree while their integer sums are 84 and 83, and the energy
of the bins of that piece, over all 8 of its strings, is 420, above the
bound `6^3 = 216` that Lemma 8.3 gives there: a piece of 3 positions
holds no block, so `p = 0`. The evidence reproduces the three paths and
the two sums. Its energy control pairs position 8 with position 9, as
an unmarked block would, and finds a bin energy of 156 against
`6^(r-2p) 15^p = 90` for the 6 strings that this pairing allows. So the result cannot be
combined with a finite verification bound.

**The clock.** The proof is for the clock `k = ceil((7/10) log2 X)`.
With the clock `kappa log2 X` in its place, the same arrangement gives
the exponent `kappa h - (19/20)(kappa - 1/alpha)(4h - g)`, which is
below `1/2` only for `kappa` above about 0.6927, and the four pieces
end before `2k/3`, as Lemma 8.2 needs, only for `kappa` below about
0.709. Nothing is claimed at another clock. At the shorter clock
`floor(log3(X/4))` the single band `[X/4, X)` at `X = 2^16` has 352
clean endpoints, more than `X^0.499`.

**The width of the bands.** A band `[L, 4L)` has two octaves, so the
tolls are 1 and 2, and the sums 2, 3, 4 of two tolls are distinct
modulo 3. That is what Lemma 8.3 uses to pass from (8.3) to equality at
each position. With three octaves the tolls would be 1, 2 and 4, and
the sums 2 and 5 agree modulo 3. Nothing is claimed for wider bands.

**The gap between bands.** Clause (a) uses only that the bands are
disjoint. The factor 8 between consecutive lower edges is used in
clause (b), where it keeps one step from passing to a higher band.

**Seeds that are not integers.** Lemma 2.2 uses that `v_j` is an
integer. For a rational start whose denominator is a power of 3 the
conclusion of clause (a) is false. Every odd integer y of a band
`[L, 4L)` then ends clean paths of every length: the predecessor
`(2^e y - 1) / 3`, with `e = 1` when `2y - 1 >= 3L` and `e = 2`
otherwise, lies in the band again, and the step can be repeated. With
`L = X/4` that gives of the order of X endpoints.

**The map 3x - 1.** For this map the tolls change sign and the
corrections `delta_i` are negative. The count of clause (a) appears to
go through in the same form; that is not checked in detail here. It
would be consistent with the known cycles of that map: clause (b) needs
distinct values, and clause (c) speaks of large z only.

**The map 5x + 1.** In outline, the analogous count for this map is
easier and needs no Subspace theorem. The identity of Lemma 2.1 becomes
`2^(a_i) v_(i+1) = 5 v_i + t_i`, the advances of clean edges are 2 or
3, and no pair of labels is forbidden. The last `ceil(log5(4X))` edges
alone determine the endpoint as a least residue modulo a power of 5, as
in section 6, and there are at most 2 tolls at each of them. That gives
at most `X^(log5 2 + o(1))` endpoints, about `X^0.431`, at any clock k
of order `log X` with `k >= ceil(log5(4X))`, for paths with no
exceptional edge. So a count below `X^(1/2)` is not special to the map
`3x + 1`; what is special here is that for `3x + 1` it needs the
longer clock and the fourth moment.

**Other moments.** With the sixth or a higher even moment in place of
the fourth, the sums of three or more tolls are not distinct modulo 3,
and the passage to equality at each position fails.
