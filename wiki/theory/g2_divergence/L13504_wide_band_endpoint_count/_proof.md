---
name: theory/g2_divergence/L13504_wide_band_endpoint_count/_proof
desc: |
  Proof of the endpoint count in bands of width five and eight: three
  labels and the affine identity, clean edges, phases and their records,
  words, charts and carries, the finite certificate at block length 120,
  the records of a path and their number, a separation lemma from the
  finite-place Subspace theorem in two variables, the four pieces and
  their sizes, the energy of a piece through blocks, the count and its
  exponent, the sampling clause, the cycle clause, and what the proof
  does not give.
tags: []
sources: []
created: 2026-11-30T02:06:34Z
updated: 2026-11-30T04:06:03Z
---

# theory/g2_divergence/L13504_wide_band_endpoint_count/_proof

[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|..]]

***

Proof of [the claim](_index.md). Clause (a) is sections 1 to 9, clause (b)
is section 10 and clause (c) is section 11. Section 12 says what the
proof does not give. The proof uses one published theorem, stated in
section 6, one finite computation, stated in section 4, and no claim of
the corpus. Its method is that of
[[theory/g2_divergence/L13503_fourfold_band_endpoint_count/_index|L13503, the count in bands of width four]];
every step is proved again here, because the labels, the clock and the
hypotheses differ.

## 1. Conventions

All logarithms written `log2` and `log3` are to base 2 and 3, and
`alpha = log2 3`. The width R is 5 or 8. Put

    g_5 = 285/120,    g_8 = 354/120,    d_R = g_R / (3 alpha),

so that `d_5 = 285 / (360 alpha) = 0.49948...` and
`d_8 = 354 / (360 alpha) = 0.62041...`.

**The odd map.** For an odd positive integer z put `e(z) = v2(3z + 1)`,
which is at least 1, and `O(z) = (3z + 1) / 2^(e(z))`. Then

    O(z) <= (3z + 1)/2 <= 2z.                                    (1.1)

A **path** of length n is a sequence `z_0, ..., z_n` of odd positive
integers with `z_(i+1) = O(z_i)`; write `e_i = e(z_i)`. Its **edge** i is
the step from `z_i` to `z_(i+1)`.

**Bands.** A **band system of width R** is a finite list of reals
`L_1 < ... < L_J` with `L_1 >= 1` and `L_(j+1) >= 2 R L_j`. Its
**bands** are the intervals `[L_j, R L_j)`; they are pairwise disjoint,
and consecutive bands are at least a factor 2 apart. U is their union.
The system is **below X** when `R L_J <= X`. An edge of a path is
**clean** when its two ends lie in one common band, and **bad**
otherwise.

**Clause (a).** For each R and every `eta > 0` there are reals
`rho > 0`, `eps > 0` and `Y_0` such that the following holds for every
real `Y >= Y_0` and every band system of width R. Put
`k = ceil((4/3) log3 Y)`. Call a path of length k **admissible** when
every one of its values lies in `[Y^(1-rho), Y^(1+rho)]` and at most
`eps k` of its edges are bad. Then the endpoints `z_k` in `[Y, 2Y)` of
the admissible paths number at most `Y^(d_R + eta)`.

The ends of an admissible path need not lie in U, and the band system
need not lie below anything.

Throughout, "for large Y" means for every Y above a threshold that
depends on nothing but R and the parameters fixed in section 9. No
threshold depends on the band system or on a path.

## 2. Three labels and the affine identity

Fix a band system of width R and a path of length k.

**Labels.** If `z_i` lies in the band `[L, R L)`, put
`b_i = floor(log2(z_i / L))`, which is 0, 1 or 2 because `R <= 8`. If
`z_i` is outside U, put `b_i = 0`. Put

    t_i = 2^(2 - b_i),    v_i = t_i z_i,
    a_i = e_i - b_i + b_(i+1)   (0 <= i < k),
    A_i = a_0 + ... + a_(i-1),    S_i = e_0 + ... + e_(i-1).

The **toll** `t_i` is 4, 2 or 1. If `z_i` is in the band `[L, R L)`
then `4L <= v_i < 8L`. Each `a_i` is at least `-1`, and for
`0 <= j <= i <= k`

    A_i - A_j = S_i - S_j + b_i - b_j >= i - j - 2.               (2.1)

In particular `2^(A_i - A_j + 2)` is a positive integer.

**Lemma 2.1 (the identity).** For `0 <= i < k`,
`2^(a_i) v_(i+1) = 3 v_i + t_i`, an identity of rationals. Hence for
`0 <= j <= k`,

    2^(A_k - A_j + 2) v_k = 4 * 3^(k-j) v_j +
        sum_{i=j}^{k-1} 3^(k-1-i) 2^(A_i - A_j + 2) t_i,          (2.2)

an identity of integers.

*Proof.* `2^(a_i) v_(i+1) = 2^(e_i - b_i + b_(i+1)) 2^(2 - b_(i+1)) z_(i+1)
= 2^(2 - b_i) 2^(e_i) z_(i+1) = t_i (3 z_i + 1) = 3 v_i + t_i`. The
identity holds on every edge, clean or bad. Induction on `k - j` gives
(2.2) divided by 4, and (2.1) makes each term of (2.2) an integer. ∎

**Lemma 2.2 (the least residue).** If `v_k < 3^k`, then `v_k` is the
least nonnegative residue modulo `3^k` of

    (2^(A_k + 2))^(-1) sum_{i=0}^{k-1} 3^(k-1-i) 2^(A_i + 2) t_i,

where the inverse is taken modulo `3^k`. So the advances and the tolls
`t_0, ..., t_(k-1)` determine `v_k`, and with the last label `b_k` they
determine `z_k = v_k / t_k`.

*Proof.* Reduce (2.2) with `j = 0` modulo `3^k`; the term `4 * 3^k v_0`
vanishes because `v_0` is an integer. ∎

If `z_k < 2Y` then `v_k <= 4 z_k < 8Y`, and `8Y < 3^k` for large Y,
because `3^k >= Y^(4/3)`. So Lemma 2.2 applies to every path counted in
clause (a).

**Lemma 2.3 (the budget of the advances).** Let `rho <= 1/4`, and let
the path have `z_0 <= Y^(1+rho)` and `z_k >= Y^(1-rho)`, with
`k = ceil((4/3) log3 Y)`. For large Y the nonnegative integers
`a_i + 1`, `0 <= i < k`, have sum at most `4k`.

*Proof.* The product of the ratios `z_(i+1) / z_i = (3 + 1/z_i) / 2^(e_i)`
gives `2^(S_k) = (z_0 / z_k) * product of (3 + 1/z_i) <= Y^(2 rho) 4^k`.
By (2.1), `A_k <= S_k + 2`. And `log2 Y = alpha log3 Y <= (3 alpha / 4) k`.
So the sum, `A_k + k`, is at most `(3 alpha / 2) rho k + 3k + 2`, which
is at most `4k` for `k >= 5`. ∎

## 3. Clean edges, phases and records

**Lemma 3.1 (a clean edge).** Let edge i be clean, with both ends in the
band `[L, R L)`. Put `w = log2(z_i / L)` and
`delta_i = log2(1 + 1/(3 z_i))`. Then:

- (i) `a_i = floor(w + alpha + delta_i) - floor(w)`, and `a_i` is 1 or
  2;
- (ii) `b_(i+1) < b_i + a_i`;
- (iii) if `b_i = 2`, the fractional part of w is less than
  `log2(R/4)`.

*Proof.* `b_i = floor(w)`, and `log2(z_(i+1) / L) = w + alpha + delta_i -
e_i` has integer part `b_(i+1)`. So
`b_(i+1) = floor(w + alpha + delta_i) - e_i`, and (i) follows from
`a_i = e_i - b_i + b_(i+1)`, with `1 < alpha + delta_i <= 2` since
`0 < delta_i <= log2(4/3) = 2 - alpha`. (ii) is `e_i >= 1`. For (iii),
`z_i < R L` reads `2^w < R`, and `w = 2 + (its fractional part)`. ∎

**Phases.** A **phase** is a real `phi`, taken modulo 1. Its **record of
length m** consists of the **advances**

    a_i(phi) = floor(phi + (i+1) alpha) - floor(phi + i alpha),

which are 1 or 2, and the **caps** `c_i(phi)`, for `0 <= i < m`: the cap
is 2 when the fractional part of `phi + i alpha` is less than
`log2(R/4)`, and 1 otherwise. For `R = 8` every cap is 2. With
`u = 2^phi` taken in `[1, 2)`, the floors are those of `log2(u 3^i)`,
and the cap is 2 exactly when `4 u 3^i < R 2^(f_i)`, with `f_i` that
floor.

The **cuts of length m** are the phases `-i alpha`, for `0 <= i <= m`,
and, when `R = 5`, also `log2(5/4) - i alpha`, for `0 <= i <= m`, all
modulo 1. They are pairwise distinct: a coincidence would give
`3^q = 2^p` with q not 0, or `5 * 3^q = 2^p`, for integers p and q, and
neither is possible. They cut the circle into `m + 1` arcs for
`R = 8` and `2(m + 1)` arcs for `R = 5`, the **cells**. Each test above
changes its value only at a cut, and at the cut it already has the value
of the arc that follows. So the record is constant on each cell, taken
with its left end and without its right end.

Let `gamma_m > 0` be the least distance modulo 1 between two distinct
cuts of length m, which depends on m and on R, and fix a real
`Z_m >= 1` with
`m / (3 Z_m ln 2) < gamma_m`.

**Lemma 3.2 (the record of a clean block).** Let edges
`i_0, ..., i_0 + m - 1` of a path be clean and let the `m + 1` values at
their ends be at least `Z_m`. They lie in one band `[L, R L)`. For
`0 <= i < m` let the **true cap** at site `i_0 + i` be 2 when the
fractional part of `log2(z_(i_0+i) / L)` is less than `log2(R/4)`, and 1
otherwise. Then there is a phase `phi` such that, for `0 <= i < m`, the
advance `a_(i_0+i)` is `a_i(phi)` and the true cap at site `i_0 + i` is
`c_i(phi)`. The labels satisfy `b_(i_0+i) <= c_i(phi)` and
`b_(i_0+i+1) < b_(i_0+i) + a_i(phi)`.

*Proof.* Consecutive clean edges share a vertex and the bands are
disjoint, so the values `y_0, ..., y_m` lie in one band. Put
`phi_0 = log2(y_0 / L)` and `c_i = sum_{j < i} log2(1 + 1/(3 y_j))`, so
`0 = c_0 <= c_1 <= ... <= c_m <= m / (3 Z_m ln 2) < gamma_m`. Then
`log2(y_i / L) = phi_0 + i alpha + c_i - (an integer)`. So the advances
of the block are the differences of the floors of `phi_0 + i alpha + c_i`
(Lemma 3.1 (i)), and the true cap at site i tests the fractional part of
the same number. Each test at time i is the test of the phase
`phi_0 + c_i` at time i.

The phases `phi_0 + c`, for `0 <= c <= c_m`, form an arc shorter than
`gamma_m`, so it contains at most one cut apart from `phi_0` itself. If
it contains none, every test equals the test of `phi_0`, and `phi =
phi_0` serves. Otherwise let the cut be `kappa`, a cut of one time s. A
test at a time other than s is the same at every phase of the arc. The
tests at time s are those of `phi_0 + c_s`, which lies on one side of
`kappa`: they equal those of `phi_0` if it lies before `kappa`, and
those of `kappa` if it lies at or after `kappa`. So `phi = phi_0` or
`phi = kappa` serves. The last sentence is Lemma 3.1 (ii) and (iii). ∎

Two consequences. First, the records of length m of all clean blocks at
values above `Z_m` are records of cells, so there are at most
`2(m + 1)` of them. Second, if m is a multiple of 120, the 120
consecutive sites `i_0 + 120 j, ..., i_0 + 120 j + 119` of such a block
carry the record of length 120 of the phase `phi + 120 j alpha`.

## 4. Words, charts, carries and the finite certificate

Fix the record of length m of a phase, with advances `a_0, ..., a_(m-1)`,
caps `c_0, ..., c_(m-1)` and partial sums `A_0 = 0`,
`A_i = a_0 + ... + a_(i-1)`.

A **word** of the record is a choice of labels `b_0, ..., b_(m-1)` in
`{0, 1, 2}` with `b_i <= c_i` for every i and `b_(i+1) < b_i + a_i` for
`0 <= i < m - 1`. Its tolls are `t_i = 2^(2 - b_i)`, and its **chart**
is the positive integer

    C = sum_{i=0}^{m-1} 3^(m-1-i) 2^(A_i) t_i.

Let `E_3` be the number of ordered quadruples of words with

    C_1 + C_2 = C_3 + C_4   (mod 3^m),

and `E_0` the number with equality of integers.

**Lemma 4.1 (carries).** For four words put
`Delta_i = t_i^(1) + t_i^(2) - t_i^(3) - t_i^(4)`, and define rationals
by `H_m = 0` and

    H_i = (2^(a_i) H_(i+1) - Delta_i) / 3   (0 <= i < m).

Then `C_1 + C_2 - C_3 - C_4 = -3^m H_0`. The congruence above holds
exactly when every `H_i` is an integer, and equality of integers holds
exactly when in addition `H_0 = 0`. Always `|H_i| <= 4 (m - i)`.

*Proof.* Put `G_i = sum_{l=i}^{m-1} 3^(m-1-l) 2^(A_l - A_i) Delta_l`,
an integer, so that `G_0 = C_1 + C_2 - C_3 - C_4` and
`G_i = 3^(m-1-i) Delta_i + 2^(a_i) G_(i+1)`. By induction downward from
`i = m`, `H_i = -G_i / 3^(m-i)`. If every `H_i` is an integer, so is
`H_0`. Conversely let `3^m` divide `G_0`. Now
`G_0 = (a multiple of 3^(m-i)) + 2^(A_i) G_i`, since the terms with
`l < i` carry a factor `3^(m-1-l)` with `m - 1 - l >= m - i`. So
`3^(m-i)` divides `G_i`. For the bound: `A_l - A_i` is the difference of
two floors of numbers that differ by `(l - i) alpha`, so
`2^(A_l - A_i) < 2 * 3^(l-i)`, and `|Delta_l| <= 6`; hence
`|G_i| <= 12 (m - i) 3^(m-1-i)`. ∎

So `E_3` can be computed by a recurrence from site `m - 1` down to site
0 whose state is the labels of the four words at the current site and
the carry `H_i`, an integer of absolute value at most `4m`: the labels
at site i and `H_(i+1)` determine `H_i`, and a step is kept only when
`H_i` is an integer.

**Certificate (a finite computation).** At length `m = 120`, for every
phase,

    E_3 < 2^285 when R = 5,    E_3 < 2^354 when R = 8.

The [evidence](evidence/_index.md) computes `E_3` exactly, by the
recurrence of Lemma 4.1, on each of the 242 cells for `R = 5` and the
121 cells for `R = 8`; by section 3 this covers every phase. The largest
value for `R = 5` is about `0.947 * 2^285`. The proof uses the two
bounds in the form `E_3 < 2^(120 g_R)`.

**Lemma 4.2 (every residue).** For every record of length m and every
residue `tau` modulo `3^m`, the ordered quadruples of words with
`C_1 + C_2 - C_3 - C_4 = tau (mod 3^m)` number at most `E_3`.

*Proof.* Let `f(x)` be the number of ordered pairs of words with
`C_1 + C_2 = x (mod 3^m)`. The count is the sum over x of
`f(x) f(x - tau)`, which is at most the sum of `f(x)^2`, and that is
`E_3`. ∎

Equality of integers cannot replace the congruence in what follows,
because carries pass from one block of sites to the next. Already on two
sites with first advance 1 and both caps 2, a record that occurs only at
width 8: the words with labels `00`
and `22` have toll sums `(5, 5)`, the words `10` and `20` have toll sums
`(3, 8)`, and the two chart sums are equal, `3 * 5 + 2 * 5 = 3 * 3 +
2 * 8 = 25`.

## 5. The records of a path

Fix a multiple `m'` of 120, the real `Z = Z_(m')`, and reals `rho` and
`eps` with `0 < rho <= 1/4` and `0 < eps <= 1/2`. Fix Y, a band system
of width R, and `k = ceil((4/3) log3 Y)`. For large Y,
`Y^(1-rho) >= Z`, so every value of an admissible path is at least Z.

The edge positions `0, ..., k - 1` come cut into nine consecutive
intervals, the **pieces**, which section 7 names; they depend on Y only.
Each piece is cut into consecutive **blocks** of `m'` positions, with
fewer than `m'` positions left at its end.

For an admissible path, a block is **marked** when one of its edges is
bad. The **record** of the path is: the set of its marked blocks; the
advance `a_i` at every position i; and the true cap at every site of
every unmarked block.

**Lemma 5.1.** (i) On an unmarked block the advances and the true caps
form the record of length `m'` of a phase, and on each of its `m' / 120`
consecutive **sub-blocks** of 120 sites they form the record of length
120 of a phase. The labels of the path on a sub-block form a word of
that record.

(ii) The number of records of the admissible paths is at most
`2^((rho_1 + o(1)) k)` as Y grows, where

    rho_1 = rho_1(m', eps) = log2(2 (m' + 1)) / m' + H2(eps) +
            (4 + m' eps) H2(m' eps / (4 + m' eps))

and `H2(x) = -x log2 x - (1 - x) log2(1 - x)`. The term `o(1)` depends
on `m'` and `eps` only.

*Proof.* (i) is Lemma 3.2 and the two consequences after it. For (ii):
there are at most `k / m'` blocks, and at most `eps k` are marked, so
the marked set is one of at most `2^(H2(eps) k)` sets. On each unmarked
block the advances and the caps are one of at most `2(m' + 1)` records.
The other positions are those of the marked blocks and of the nine
remainders, at most `l = m' eps k + 9 m'` positions, and which they are
is fixed by the marked set. The numbers `a_i + 1` there are nonnegative
integers with sum at most `4k`, by Lemma 2.3. With l rounded down, there
are at most `binom(4k + l, l)` such lists, and
`binom(a + b, b) <= 2^((a + b) H2(b / (a + b)))`. ∎

## 6. A separation lemma from the Subspace theorem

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

**Lemma 6.1 (separation).** Let `C > 0` and `c > 0`, and assume the
theorem above. There is `Y_1 = Y_1(C, c)` such that the following holds
for every real `Y >= Y_1`. Let P be a power of 3 and D a power of 2,
both greater than 1, with `P D <= Y^C`; let `M >= 1` be real; and let w
be an integer with

    |w| <= Y^(-c) min(P, D, M),    ||D' w / P|| <= 4 / M,          (6.1)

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

    |D u| |w| / (D P) = |u| |w| / P <= 4 |w| / M <= 4 Y^(-c).

Also `|x| <= D P / 2` and `|y| <= |x| + |w| <= D P`, so the norm of
`(x, y)` is at most `Y^C`. Put `delta = c / (2C)`. For `Y^(c/2) >= 4`
the product is at most `Y^(-c/2)`, which is at most the norm to the
power `-delta`. So `(x, y)` satisfies the inequality of the theorem for
this fixed system of forms and this `delta`.

The theorem gives finitely many lines through the origin, depending only
on C and c, that contain every such vector. `(x, y)` is on none of the
two axes. On a line `y = lambda x` we have
`|1 - lambda| = |w| / |x| <= |w| / D <= Y^(-c)`. If `lambda = 1` then
`w = 0`. Among the finitely many lines, those with `lambda` different
from 1 have `|1 - lambda|` bounded below by a positive constant, so
they are excluded once Y exceeds a bound that depends on the lines
only. ∎

The list of lines is not computable from the statement of the theorem,
so `Y_1` is not effective.

## 7. The pieces and their sizes

Put `n = log3 Y`, a real, so that `k = ceil(4n/3)`, and

    q = 3^k,    M = ceil(q / Y).

Fix a real `theta` with `0 < theta <= 1/100` and put

    d = ceil(theta n),    r = floor(k/4) - 2d,
    s_j = floor(j k / 4) + d,    t_j = s_j + r    (j = 0, 1, 2, 3).

For large Y, `r >= 120`. The **inner pieces** are `I_j = [s_j, t_j)`.
They are disjoint, since `t_j <= floor((j+1) k / 4) - d`. The nine
pieces of section 5 are the four inner pieces and the five intervals
that they leave in `[0, k)`. The positions outside the inner pieces
number `k - 4r <= 8d + 3`.

**The contribution of a piece.** Fix a record. For a piece `[s, t)` and
a **string** `lambda` on it, that is a toll in `{4, 2, 1}` at each of
its positions, put

    P = 3^t,    D = 2^(A_k - A_s + 2),
    B(lambda) = sum_{i=s}^{t-1} 3^(t-1-i) 2^(A_i - A_s + 2) lambda_i,

and let `x(lambda)` in `[0, 1)` be the least nonnegative residue of
`D' B(lambda)` modulo P, divided by P. By (2.1), `B(lambda)` is a
positive integer and D is a power of 2 with exponent at least
`k - s >= 1`. The part of the sum of Lemma 2.2 from the positions of the
piece is `3^(k-t) 2^(A_s) B(lambda)`, which times the inverse of
`2^(A_k + 2)` is `3^(k-t) D' B(lambda)` modulo q. So for a path with
this record and with toll strings `lambda_0, ..., lambda_8` on the nine
pieces,

    v_k / q = x_0 + x_1 + ... + x_8   (mod 1).                     (7.1)

**Lemma 7.1 (sizes).** Let `rho <= theta / 20`, and let the record be
that of an admissible path with endpoint in `[Y, 2Y)`. For large Y the
following hold for each inner piece, with its P and D.

- (i) `0 < B(lambda) <= 128 r 3^(r-1) Y^(2 rho)` for every string
  `lambda` on the piece.
- (ii) If `w = B(lambda_1) + B(lambda_2) - B(lambda_3) - B(lambda_4)`
  for four strings on the piece, then
  `|w| <= Y^(-theta/2) min(P, D, M)`.
- (iii) `P D <= Y^4`.

*Proof.* Let `z_0, ..., z_k` be such a path, with labels `b_i`. For
`s <= i <= k`, the product of the ratios `z_(j+1) / z_j` and (2.1) give

    2^(A_i - A_s) = 2^(b_i - b_s) 3^(i-s) (z_s / z_i) *
                    product over s <= j < i of (1 + 1/(3 z_j)).

Here `b_i - b_s` lies between `-2` and 2, `z_s / z_i` between
`Y^(-2 rho)` and `Y^(2 rho)`, and the product between 1 and 2 for large
Y, since every `z_j` is at least `Y^(3/4)`. So

    3^(i-s) Y^(-2 rho) / 4 <= 2^(A_i - A_s) <= 8 * 3^(i-s) Y^(2 rho). (7.2)

The middle is fixed by the record. So (7.2) holds for every string, and
summing over the r positions with tolls at most 4 gives (i).

For (ii): `|w|` is at most twice the bound of (i), that is
`256 r 3^(r-1) Y^(2 rho)`. Three comparisons:

- `M >= q / Y = 3^(k-n) >= 3^(n/3)`. And `r <= k/4 - 2d <
  n/3 + 1/4 - 2 theta n`, so `3^r < 3^(1/4) 3^(n/3) Y^(-2 theta)`. Hence
  `|w| / M <= 256 r Y^(2 rho - 2 theta)`.
- `t >= d + r`, so `P >= 3^r 3^d >= 3^r Y^theta`. Hence
  `|w| / P <= (256/3) r Y^(2 rho - theta)`.
- `k - s >= k - floor(3k/4) - d >= floor(k/4) - d = r + d`, so by (7.2)
  with `i = k`, `D = 4 * 2^(A_k - A_s) >= 3^(r+d) Y^(-2 rho)`. Hence
  `|w| / D <= (256/3) r Y^(4 rho - theta)`.

With `rho <= theta / 20` each exponent of Y is at most `-(4/5) theta`,
and `r <= k`, so each ratio is at most `Y^(-theta/2)` for large Y.

For (iii): `P <= q` and, by (7.2), `D <= 32 * 3^k Y^(2 rho)`. So
`P D <= 32 * 9^k Y^(2 rho) <= 288 Y^(8/3 + 2 rho)`, since
`9^k <= 9 * 9^(4n/3) = 9 Y^(8/3)`. ∎

## 8. The energy of a piece

Fix a record as in Lemma 7.1. A string on an inner piece is **allowed**
when, on each sub-block of an unmarked block of the piece, its tolls
are those of a word of the sub-block's record. At the other positions of
the piece, an allowed string may have any toll. By Lemma 5.1 (i) the
tolls of every path with this record form an allowed string on each
inner piece.

M is an integer. For `l = 0, ..., 3` and a residue j modulo M let
`F_l(j)` be the number of allowed strings `lambda` on `I_l` with
`floor(M x(lambda)) = j`. Let `En(F_l)` be the number of ordered
quadruples of allowed strings on `I_l` whose bins satisfy
`j_1 + j_2 = j_3 + j_4 (mod M)`.

**Lemma 8.1 (the energy).** Assume the theorem of section 6, and let
`rho <= theta / 20`. For large Y,

    En(F_l) <= 2^(g_R r) 81^(m' (eps k + 1)).

*Proof.* Take such a quadruple and let w be as in Lemma 7.1 (ii). Each
`M x - j` lies in `[0, 1)`, so `M (x_1 + x_2 - x_3 - x_4)` differs from
a multiple of M by less than 2, and `x_1 + x_2 - x_3 - x_4` is
`D' w / P` modulo 1. So `||D' w / P|| <= 4 / M`. By Lemma 7.1 the
hypotheses of Lemma 6.1 hold with `(C, c) = (4, theta/2)`, and so, for
`Y >= Y_1(4, theta/2)`,

    B(lambda_1) + B(lambda_2) = B(lambda_3) + B(lambda_4).         (8.1)

It remains to count the quadruples of allowed strings with (8.1). Cut
the piece `[s, t)` into **units**, from left to right: each sub-block of
an unmarked block is a unit, and each other position is a unit by
itself. For a unit `[u, v)` and a string `lambda` put

    C_unit(lambda) = sum_{i=u}^{v-1} 3^(v-1-i) 2^(A_i - A_u) lambda_i.

On a sub-block this is the chart of the word, an integer; on a single
position it is the toll. Then

    B(lambda) = sum over the units of
                3^(t-v) 2^(A_u - A_s + 2) C_unit(lambda),

and each power of 2 here is a positive integer, by (2.1). Write
`Delta C_unit` for the signed combination of the four strings. In (8.1),
the units to the left of `[u, v)` contribute multiples of `3^(t-u)`.
Let T be the contribution of the units to its right. Then (8.1) forces

    3^(t-v) 2^(A_u - A_s + 2) Delta C_unit + T = 0   (mod 3^(t-u)).

So `3^(t-v)` divides T, and `Delta C_unit` lies in one residue class
modulo `3^(v-u)`, fixed by the four strings on the units to the right,
because the power of 2 is prime to 3. By Lemma 4.2, the quadruples of
words of a sub-block with `Delta C` in a given class number at most the
`E_3` of its record, which is less than `2^(120 g_R)` by the
certificate. The quadruples of tolls at a single position number 81.
Choosing the four strings unit by unit from the right, the number of
quadruples with (8.1) is at most the product of these bounds. There are
at most `r / 120` sub-blocks, and at most `m' (eps k + 1)` other
positions: those of the marked blocks, at most `eps k` of them, and of
the remainder. ∎

## 9. The count and its exponent

**Lemma 9.1.** For nonnegative functions `F_0, ..., F_3` on the
residues modulo M and every residue j, the sum of
`F_0(j_0) F_1(j_1) F_2(j_2) F_3(j_3)` over `j_0 + j_1 + j_2 + j_3 = j`
is at most the product of the `En(F_l)^(1/4)`, where `En(F)` is the sum
of `F(j_1) F(j_2) F(j_3) F(j_4)` over `j_1 + j_2 = j_3 + j_4`.

*Proof.* With the Fourier transform
`F^(x) = sum_j F(j) exp(-2 pi i x j / M)`, the sum is
`(1/M) sum_x F_0^(x) F_1^(x) F_2^(x) F_3^(x) exp(2 pi i x j / M)`. Its
absolute value is at most `(1/M) sum_x` of the product of the
`|F_l^(x)|`, and Hölder's inequality with four exponents 4 bounds this
by the product of the `((1/M) sum_x |F_l^(x)|^4)^(1/4)`. By
orthogonality `(1/M) sum_x |F^(x)|^4 = En(F)`. ∎

**Lemma 9.2 (the count).** Assume the theorem of section 6, and let
`rho <= theta / 20`. For large Y, the endpoints in `[Y, 2Y)` of the
admissible paths number at most

    39 * 2^((rho_1 + o(1)) k) * 3^(k - 4r) *
        2^(g_R r) 81^(m' (eps k + 1)).

*Proof.* Fix a record of such a path, the last label `b_k`, and tolls at
the positions outside the inner pieces. A path with these data and
endpoint in `[Y, 2Y)` has `0 < v_k < 8Y`, so by (7.1) the sum of the
four `x(lambda_l)` on the inner pieces lies, modulo 1, in a fixed open
arc of length `8Y / q`. Multiply by M: with `j_l = floor(M x(lambda_l))`,
the sum of the four `j_l` lies, modulo M, in the image of a fixed open
real interval of length `8 M Y / q + 4`. Since `M <= q / Y + 1` and
`Y < q / 8`, this length is less than 13, so the interval contains at
most 13 integers. By Lemma 9.1 and Lemma 8.1, the allowed quadruples
`(lambda_0, ..., lambda_3)` with such a bin sum number at most
`13 * 2^(g_R r) 81^(m' (eps k + 1))`.

By Lemma 2.2 each choice of the record, of `b_k` and of all the tolls
gives at most one endpoint. The tolls outside the inner pieces number
at most `3^(k - 4r)`, `b_k` has three values, and the records are
counted by Lemma 5.1 (ii). ∎

*Proof of clause (a).* Let `eta > 0`. Choose, in this order:

- `theta = min(eta / 24, 1/100)` and `rho = theta / 20`;
- a multiple `m'` of 120 with `log2(2 (m' + 1)) / m' <= eta / 8`;
- `eps` in `(0, 1/2]` with
  `H2(eps) + (4 + m' eps) H2(m' eps / (4 + m' eps)) <= eta / 8` and
  `7 m' eps <= eta / 4`.

Then `rho_1 <= eta / 4`. As Y grows, `k / log2 Y` tends to
`4 / (3 alpha)`, `r / log2 Y` to `(1/3 - 2 theta) / alpha`, and
`(k - 4r) / log2 Y` to `8 theta / alpha`. So the logarithm to base 2 of
the bound of Lemma 9.2, divided by `log2 Y`, has upper limit at most

    d_R + theta (8 alpha - 2 g_R) / alpha +
          (4 / (3 alpha)) (rho_1 + log2(81) m' eps).

Here `(8 alpha - 2 g_R) / alpha < 6`, `4 / (3 alpha) < 1` and
`log2 81 < 7`. So the upper limit is at most
`d_R + 6 theta + rho_1 + 7 m' eps <= d_R + (3/4) eta`. Hence the count
is at most `Y^(d_R + eta)` for large Y. The thresholds depend on R and
on the chosen parameters only, through the lemmas above and through
`Y_1(4, theta/2)`. ∎

## 10. Clause (b): an orbit with distinct values

**Clause (b).** For each R, every real `sigma` with `d_R < sigma <= 1`
and every `c > 0` there are `delta > 0` and `X_0` such that the
following holds for every real `X >= X_0` and every band system of width
R below X. If `N >= c X^sigma` and `z_(i_0), ..., z_(i_0 + N - 1)` are
consecutive values of an orbit of O that are pairwise distinct, then
more than `delta N` of them lie outside U.

*Proof.* Put `eta = (sigma - d_R) / 2` and take `rho`, `eps` and `Y_0`
from clause (a) for this `eta`. Suppose that at most `delta N` of the
values lie outside U, where `delta` is fixed at the end. Let `D_0` be
their number. Drop the values before the first one in U and after the
last one in U; this drops at most `D_0` values, and the rest is a
stretch W whose two ends are in U.

**The potential.** For a positive integer z put `p(z) = log2 L_j` when z
is in the band j, and `p(z) = log2 z` when z is outside U. Then
`0 <= log2 z - p(z) <= 3`. Consider an edge from z to `z'`.

- If both are in U and in one band, p does not change.
- If both are in U and in different bands, the edge goes to a lower
  band, because `z' <= 2z < 2 R L_j <= L_(j+1)` by (1.1). Then p falls
  by at least `log2(2R)`, which is more than 1.
- If p rises, then one of the two is outside U, and the rise is at most
  4, since `p(z') <= log2 z' <= log2 z + 1 <= p(z) + 4`.

At most `2 D_0` edges of W have an end outside U. So along W the rises
of p add up to at most `8 D_0`. The first and last values of W are in U
and below X, so p is between 0 and `log2 X` there, and the total
variation V of p along W, the sum of its rises and falls, is at most
`16 D_0 + log2 X`. A bad edge of W either has an end outside U or makes
p fall by more than 1, and the falls add up to at most
`8 D_0 + log2 X`. So W has at most `10 D_0 + log2 X` bad edges.

**The windows.** Consider the indices t of W with `z_t` in U and
`z_t >= X^(sigma/2)`. The values are distinct, so fewer than
`X^(sigma/2)` indices of W have `z_t < X^(sigma/2)`. For such a t put

    Y_t = 2^(floor(log2 z_t)),    k_t = ceil((4/3) log3 Y_t),

so `Y_t <= z_t < 2 Y_t`, and consider the **window** of t, the path of
length `k_t` that ends at `z_t`. Put `k_max = ceil((4/3) log3 X)`; all
but the first `k_max` indices of W have their window inside W. For
large X every `Y_t` is at least `Y_0`, and
`k_t >= (2 sigma / 3) log3 X - 1`.

Each edge of W lies in at most `k_max` windows, since windows end at
different indices and have at most `k_max` edges. So the variations of
p along the windows add up to at most `k_max V`, and the numbers of bad
edges of the windows add up to at most `k_max (10 D_0 + log2 X)`. Call a
window **good** when its variation is at most `(rho / 2) log2 Y_t` and
it has at most `eps k_t` bad edges. The windows that are not good number
at most

    k_max (16 D_0 + log2 X) / ((rho/2) log2 Y_min) +
    k_max (10 D_0 + log2 X) / (eps k_min),

where `Y_min` and `k_min` are the least `Y_t` and `k_t`. Since
`log2 Y_min >= (sigma / 2) log2 X - 1` and `k_max / k_min` is bounded,
this is at most `K (D_0 + log2 X)` for a constant K that depends on
`sigma`, `rho` and `eps` only, for large X.

In a good window, every value `z_i` has `p(z_i)` within
`(rho / 2) log2 Y_t` of `p(z_t)`, so `log2 z_i` is within
`(rho / 2) log2 Y_t + 3` of `log2 z_t`, which lies in
`[log2 Y_t, log2 Y_t + 1)`. For large X this puts every value of the
window in `[Y_t^(1-rho), Y_t^(1+rho)]`. So the path of a good window is
admissible for `Y = Y_t`, and its endpoint `z_t` lies in `[Y_t, 2 Y_t)`.

**The count.** The good windows end at distinct values. By clause (a),
for each power of 2, Y, between `Y_0` and X, at most `Y^(d_R + eta)` of
these values lie in `[Y, 2Y)`. Summing the geometric series, the good
windows number at most `K' X^(d_R + eta)` for a constant `K'`. So

    N <= D_0 + X^(sigma/2) + k_max + K (D_0 + log2 X) +
         K' X^(d_R + eta).

Let `delta = 1 / (2 (K + 1))`. If `D_0 <= delta N`, then
`N / 2 <= X^(sigma/2) + k_max + K log2 X + K' X^(d_R + eta)`. Since
`N >= c X^sigma` and `d_R + eta < sigma`, this fails for large X. ∎

An orbit of O that tends to infinity has distinct values, so clause (b)
applies to it. For `R = 5` it applies with `sigma = 1/2`.

## 11. Clause (c): cycles in one band of width five

**Clause (c).** There is `z_0` such that, if O permutes cyclically a set
C of K odd positive integers that all lie in `[z, 5z)`, for a real
`z >= z_0`, then `K <= z^0.4998` and `K (n - K alpha) < z^(-0.0004)`,
where n is the sum of `e(x)` over C.

*Proof.* Take the band system of width 5 with the one band `[z, 5z)`,
and `eta = 1/4000`, with `rho`, `eps` and `Y_0` from clause (a). Let y
be in C and let Y be the power of 2 with `Y <= y < 2Y`; then
`z/2 < Y < 5z`. The path of length `ceil((4/3) log3 Y)` that ends at y,
obtained by going backward around the cycle, has all its values in the
band, hence in `[Y^(1-rho), Y^(1+rho)]` for large z, and it has no bad
edge. So it is admissible, and by clause (a) at most `Y^(d_5 + eta)`
values of C lie in `[Y, 2Y)`. At most four powers of 2 occur. So
`K <= 4 (5z)^(d_5 + eta)`, and `d_5 + eta < 0.4998`, so `K <= z^0.4998`
for large z.

The product of `O(x) / x = (3 + 1/x) / 2^(e(x))` over C is 1, so
`n - K alpha` is the sum over C of `log2(1 + 1/(3x))`, which is positive
and at most `K / (3 z ln 2)`. Hence
`K (n - K alpha) <= z^(2 * 0.4998 - 1) / (3 ln 2) < z^(-0.0004)`. ∎

## 12. What the proof does not give

These remarks are not part of the claim.

**Nothing at an explicit size.** Every threshold comes through
`Y_1(4, theta/2)` in Lemma 6.1, which is not effective, and the
tolerances `rho` and `eps` are very small. The same step, from equal bin
sums to (8.1), fails at computable sizes in the proof of L13503, and
nothing suggests that it does better here.

**The margin at width five is small.** `1/2 - d_5` is about 0.00051. It
comes from the certificate `E_3 < 2^285` at block length 120 and from
`2^285 < 3^180`. The largest `E_3` is about `0.947 * 2^285`, so this
block length gives no smaller power of 2.

**Width eight stops short of the square root.** `d_8` is about 0.6204.
For `R = 8` clause (b) excludes residence only for `sigma` above that.

**Other widths.** A band `[L, R' L)` with `R' <= 5` lies in `[L, 5L)`,
and a value outside the wider band is outside the narrower one. So
clause (b) for `R = 5`, with `5X` in place of X and `c 5^(-sigma)` in
place of c, covers every union of
such bands below X whose lower edges are a factor 10 apart. Likewise
`R = 8`, with `8X` in place of X and `c 8^(-sigma)` in place of c,
covers `R' <= 8` with a factor 16.

**The hypotheses differ from those of L13503.** There the clock is
`ceil(0.7 log2 X)` for all endpoints below X, and the intermediate
values are unrestricted. Here the clock follows the size Y of the
endpoint, about `0.841 log2 Y`, and clause (a) keeps every value within
`Y^(1 - rho)` and `Y^(1 + rho)`. Clause (b) removes that restriction for
an orbit, by the potential of section 10.

**Carries.** With two labels, as in L13503, equal sums of charts force
equal toll sums at each position. With three labels they do not: the
example at the end of section 4 has equal chart sums and different toll
sums. That is why the count here is a finite computation over carries,
where L13503 has the closed counts 6 and 15.

**Seeds that are not integers.** Lemma 2.2 uses that `v_0` is an
integer. As in L13503, for rational starts whose denominator is a power
of 3 the conclusion of clause (a) is false.
