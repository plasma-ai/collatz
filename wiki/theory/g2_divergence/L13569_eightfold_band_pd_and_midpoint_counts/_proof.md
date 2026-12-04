---
name: theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_proof
desc: |
  Proof of the claim on bands of width eight: the envelope and its
  telescope, the inequality of clause (a), labels and the least residue,
  the potential of a stretch, clean blocks and phases, the count of lists
  of advances, the recursion on a block with its finite certificate, the
  share of pd values of depth one, the two counts of midpoints, the
  values that agree, the rational control, and what the proof does not
  give.
tags: []
sources: []
created: 2026-12-04T03:49:33Z
updated: 2026-12-04T03:49:33Z
---

# theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_proof

[[theory/g2_divergence/L13569_eightfold_band_pd_and_midpoint_counts/_index|..]]

***

Proof of [the claim](_index.md). Clause (a) is section 2. Clause (b1)
is section 8, from sections 3 to 7. Clauses (c1) and (c2) are sections
9 and 10, clause (b2) is section 11 and clause (c3) is section 12.
Section 13 says what the proof does not give. The proof uses one claim
of the corpus,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328, the measure |log2 3 - p/q| > 1/(360 q^(14.3)) for all integers p and q >= 1]],
in sections 9 to 12, and three exact finite computations, stated in
sections 6 and 12. Everything else is proved here. The method of
sections 3 to 5 is that of
[[theory/g2_divergence/L13504_wide_band_endpoint_count/_index|L13504, the endpoint count in bands of width five and eight]];
its steps are proved again here, because the clock and the hypotheses
differ.

## 1. Conventions, and the envelope

`log2` and `log3` are logarithms to base 2 and 3, `alpha = log2 3`, and
`H2(x) = -x log2 x - (1 - x) log2(1 - x)`. T is the shortcut map:
`T(x) = x/2` for even x and `(3x + 1)/2` for odd x. For an orbit
`x_t = T^t(x_0)` write `d_t = d(x_t)` and `G_t = G(x_t)`, where

    d(x) = v2(x + 1),    G(x) = max over j >= 0 of (3 d(T^j(x)) - 2j).

x is **pd** when `G(x) = 3 d(x)`, and a time t is pd when `x_t` is. For
odd z put `e(z) = v2(3z + 1)` and `O(z) = (3z + 1) / 2^(e(z))`. Then
`O(z) = T^(e(z))(z)`, and the values `T^j(z)` with `0 < j < e(z)` are
even. So the odd values of an orbit of T, in order, are an orbit of O.

**Lemma 1.1 (runs).** If x is even, `d(x) = 0`. If x is odd,
`T(x) + 1 = (3/2)(x + 1)`, so `d(T(x)) = d(x) - 1`. Hence for odd z:
`e(z) = 1` exactly when `d(z) >= 2`, and then `O(z) = (3z + 1)/2 > 3z/2`
and `d(O(z)) = d(z) - 1`; and `e(z) >= 2` exactly when `d(z) = 1`.

*Proof.* `x + 1` is odd for even x. For odd x,
`T(x) + 1 = (3x + 3)/2`. `T(z)` is odd exactly when `d(T(z)) >= 1`,
that is `d(z) >= 2`, and `T(z)` is odd exactly when `e(z) = 1`. ∎

**Lemma 1.2 (the envelope).** (i) The maximum that defines `G(x)` is
attained, and `0 <= 3 d(x) <= G(x) <= 3 log2(x + 1)`. (ii)
`G_t = max(3 d_t, G_(t+1) - 2)`. (iii) The increment
`G_t + 2 - G_(t+1)` is 0 when t is not pd; it lies in `[0, 5]` when t is
pd and `x_t` is odd; and it lies in `[0, 2]` when t is pd and `x_t` is
even.

*Proof.* (i) `T(x) + 1 <= (3/2)(x + 1)` for every x, so
`x_(t+j) + 1 <= (3/2)^j (x_t + 1)`. Since `2^(d)` divides `x + 1`,
`d(x) <= log2(x + 1)`. So

    3 d_(t+j) - 2j <= 3 log2(x_t + 1) - (5 - 3 alpha) j,

and `5 - 3 alpha > 0` because `3^3 < 2^5`. The terms tend to minus
infinity, so the maximum is attained; it is at most `3 log2(x_t + 1)`
and at least its term at `j = 0`. (ii) The terms with `j >= 1` are the
terms of `G_(t+1)`, each lowered by 2. (iii) By (ii) the increment is
at least 0, and it is 0 when `G_t > 3 d_t`. If t is pd and `x_t` is
odd, `G_(t+1) >= 3 d_(t+1) = 3 d_t - 3`, so the increment is at most 5.
If t is pd and `x_t` is even, `G_t = 0` and the increment is
`2 - G_(t+1) <= 2`. ∎

**Lemma 1.3 (between two odd values).** Let z be odd, `z' = O(z)` and
`e = e(z)`. Then `d(z) = d(z') + 1` if `e = 1`, `d(z) = 1` if `e >= 2`,
and

    G(z) = max(3 d(z), G(z') - 2e).

*Proof.* The depths are Lemma 1.1. In `G(z)` the terms with `0 < j < e`
belong to even values, of depth 0, so they are negative. The terms with
`j >= e` are the terms of `G(z')`, each lowered by `2e`. ∎

**H1.** An orbit of T satisfies H1 when for every integer V there is a
time after which every pd time t has `d_t > V`.

## 2. Clause (a)

A **band system below X** is a finite list of reals
`1 <= L_1 < ... < L_J` with `L_(j+1) >= 16 L_j` and `8 L_J <= X`. Its
**bands** are the intervals `[L_j, 8 L_j)`, which are pairwise
disjoint, and U is their union. Every value in U is below X. A
**stretch** is a list of N consecutive values `z_1, ..., z_N` of an
orbit of O, and `D_0` is the number of them outside U.

**Lemma 2.1 (rising steps).** If z and `O(z)` are in U and
`O(z) > z`, they are in one band. If they are in U and in different
bands, `O(z)` is in a lower band.

*Proof.* Let z be in the band `[L_j, 8 L_j)`. Then
`O(z) <= (3z + 1)/2 <= 2z < 16 L_j <= L_(j+1)`. So `O(z)` is in no
band above the band of z. ∎

**Clause (a).** For every orbit of O, every band system below X and
every stretch,

    2N <= 35 D_0 + 3 log2(X + 1) + 5K + 27,

where K is the number of values of the stretch that are pd with
`d <= 6`.

*Proof.* The values of the stretch are the odd values `x_t` of an orbit
of T at N successive odd times. If no value is in U, then `D_0 = N` and
the inequality holds. Otherwise let u and v be the times of the first
and the last value in U. Let `D_out` be the number of values of the
stretch before u or after v, and `D_in` the number of values outside U
between u and v; so `D_0 = D_out + D_in`. Let the times `u <= t < v`
hold `n_1` odd values, of which `n_pd` are at pd times, and `n_0` even
values. Then `n_1 = N - D_out - 1`.

*The telescope.* Sum the increments of Lemma 1.2 (iii) over
`u <= t < v`. The sum is `2 (n_1 + n_0) + G_u - G_v`, and it is at most
`5 n_pd + 2 n_0`. So

    5 n_pd >= 2 n_1 + G_u - G_v >= 2 n_1 + 3 - 3 log2(X + 1).

Here `G_u >= 3 d_u >= 3`, because `x_u` is odd, and
`G_v <= 3 log2(x_v + 1) <= 3 log2(X + 1)`, because `x_v` is in U and so
is below X.

*Few deep values.* Let `x_t` be odd with `d_t >= 7` and `u <= t < v`.
By Lemma 1.1 the next six odd values each exceed `3/2` times the one
before. So these seven consecutive values of the orbit of O rise by a
factor above `(3/2)^6 > 8`. If the seventh is at a time at most v and
all seven are in U, Lemma 2.1 puts them in one band, whose ends differ
by a factor 8: a contradiction. So either one of the seven is one of
the `D_in` values, or the seventh is at a time after v. A value outside
U is among the seven for at most seven starts. The seventh is after v
for at most five starts before v. So at most `7 D_in + 5` odd values at
times in `[u, v)` have depth at least 7.

*Combination.* The values at pd times in `[u, v)` with depth at most 6
number at least `n_pd - 7 D_in - 5`, and they are among the K values
of the statement. So

    5K >= 5 n_pd - 35 D_in - 25
       >= 2 (N - D_out - 1) + 3 - 3 log2(X + 1) - 35 D_in - 25,

and `2N <= 35 D_in + 2 D_out + 3 log2(X + 1) + 5K + 24`. This is
stronger than the statement, which keeps the constant 27. ∎

**The orbit with H1.** Let the orbit of T through the stretch satisfy
H1, and let `K_0` be the number of times t with `x_t` odd, pd and
`d_t <= 6`. By H1 with `V = 6` it is finite. The K values of the
stretch are at distinct such times, so `K <= K_0`. If `D_0 <= N/20`,
then `35 D_0 <= 7N/4`, so `N/4 <= 3 log2(X + 1) + 5 K_0 + 27` and

    N <= 12 log2(X + 1) + 20 K_0 + 108.

## 3. Labels, the identity and the least residue

Fix a band system and a **path** `z_0, ..., z_k`, that is
`z_(i+1) = O(z_i)`, with `e_i = e(z_i)`. The **label** of a value z in
the band `[L, 8L)` is `b = floor(log2(z / L))`, which is 0, 1 or 2; the
label of a value outside U is 0. Put

    t_i = 2^(2 - b_i),    v_i = t_i z_i,
    a_i = e_i - b_i + b_(i+1),
    A_i = a_0 + ... + a_(i-1),    S_i = e_0 + ... + e_(i-1).

`t_i` is the **toll** and `a_i` the **advance**. Each `a_i` is at least
`-1`, and `A_i = S_i - b_0 + b_i`. For `k >= 2` put `D = 2^(A_k)`, an
integer because `A_k >= S_k - 2 >= k - 2`, and let the **chart** be

    C = sum over i < k of 3^(k-1-i) 2^(A_i + 2 - b_i)
      = 2^(2 - b_0) * sum over i < k of 3^(k-1-i) 2^(S_i).

Since `0 = S_0 < S_1 < ...`, the chart is a positive integer with
`v2(C) = 2 - b_0`. It depends only on the advances and the labels.

**Lemma 3.1.** (i) `2^(a_i) v_(i+1) = 3 v_i + t_i` for `0 <= i < k`.
(ii) `D v_k = 3^k v_0 + C`. (iii) If `v_k < 3^k`, then `v_k` is the
only integer in `[1, 3^k]` congruent to `D^(-1) C` modulo `3^k`. So the
advances and the labels `b_0, ..., b_k` determine `z_k = v_k / t_k`.

*Proof.* (i) `2^(a_i) v_(i+1)` is
`2^(e_i - b_i + b_(i+1)) 2^(2 - b_(i+1)) z_(i+1) = t_i 2^(e_i) z_(i+1)`,
which is `t_i (3 z_i + 1)`.
(ii) By induction on j,
`2^(A_j) v_j = 3^j v_0 + sum over i < j of 3^(j-1-i) 2^(A_i) t_i`: the
step multiplies by `2^(a_j)` and uses (i). At `j = k` the sum is C.
(iii) Reduce (ii) modulo `3^k`; `v_0` is an integer and D is prime to
3. ∎

## 4. The potential of a stretch

Fix a band system below X and a stretch with a value in U. Let W be
the part of the stretch from its first value in U to its last, and
`D_in` the number of values of W outside U. A step of a path is
**clean** when its two values are in one common band, and **bad**
otherwise. For a positive integer z put `p(z) = log2 L_j` when z is in
the band j and `p(z) = log2 z` when z is outside U. Then
`0 <= log2 z - p(z) < 3`. The **variation** of p along a path is the
sum of `|p(z_(i+1)) - p(z_i)|` over its steps.

**Lemma 4.1.** (i) The variation of p along W is at most
`16 D_in + log2 X`. (ii) W has at most `4 D_in + log2 X` bad steps.
(iii) If the variation of p along a part of W is at most V, any two
values z and `z'` of that part have `|log2 z - log2 z'| <= V + 3`.

*Proof.* Take a step from z to `z' = O(z)`. If both are in one band, p
does not change. If both are in U and in different bands, `z'` is in a
lower band by Lemma 2.1, and p falls by at least `log2 16 = 4`. So if p
rises, one of the two values is outside U, and the rise is at most 4,
because `p(z') <= log2 z' <= log2 z + 1 <= p(z) + 4`. At most `2 D_in`
steps of W have a value outside U. So the rises add up to at most
`8 D_in`. The first value of W is in U and below X, and
`p >= log2 L_1 >= 0` at the last. So the falls add up to at most
`8 D_in + log2 X`. This is (i). A bad step has a value outside U, or
is a fall of at least 4. So the bad steps number at most
`2 D_in + (8 D_in + log2 X)/4`. This is (ii). For (iii),
`|p(z) - p(z')| <= V`. ∎

## 5. Clean blocks, phases and lists of advances

**Phases.** For a real `phi` and an integer `m >= 1`, the **phase
list** of length m of `phi` is the list of the numbers

    a_i(phi) = floor(phi + (i+1) alpha) - floor(phi + i alpha),
    0 <= i < m.

Each is 1 or 2, and two consecutive ones add up to at least
`floor(2 alpha) = 3`. The list depends on `phi` modulo 1. The **cuts**
of length m are the points `-i alpha` modulo 1, for `0 <= i <= m`. They
are pairwise distinct, because `alpha` is irrational. They cut the
circle into `m + 1` arcs, the **cells**, each taken with its left end.
The function `floor(phi + i alpha)` of `phi` jumps only at the cut of
index i, and at the cut it has the value that follows. So the phase
list is constant on each cell, and there are at most `m + 1` phase
lists of length m. The sites `120 j, ..., 120 j + 119` of the phase
list of `phi` carry the phase list of length 120 of `phi + 120 j alpha`.
Let `gamma_m > 0` be the least distance modulo 1 between two cuts of
length m, and fix a real `Z_m >= m` with
`m / (3 Z_m ln 2) < gamma_m`.

**Lemma 5.1 (a clean block).** Let `y_0, ..., y_m` be a path whose m
steps are clean and whose values are at least `Z_m`. Then its advances
form a phase list of length m.

*Proof.* Consecutive clean steps share a value and the bands are
disjoint, so the values lie in one band `[L, 8L)`. Put
`phi_0 = log2(y_0 / L)` and
`c_i = sum over j < i of log2(1 + 1/(3 y_j))`, so that
`0 = c_0 <= c_1 <= ... <= c_m <= m / (3 Z_m ln 2) < gamma_m`. The
products of the ratios `y_(j+1) / y_j = 3 (1 + 1/(3 y_j)) / 2^(e_j)`
give `log2(y_i / L) = phi_0 + i alpha + c_i - S_i`. So
`b_i = floor(phi_0 + c_i + i alpha) - S_i`, and

    a_i = floor(phi_0 + c_(i+1) + (i+1) alpha) - floor(phi_0 + c_i + i alpha).

The arc of the phases `phi_0 + c`, `0 <= c <= c_m`, is shorter than
`gamma_m`, so it holds at most one cut other than its left end. If it
holds none, `floor(phi_0 + c_i + i alpha) = floor(phi_0 + i alpha)` for
every i, and the advances are the phase list of `phi_0`. Otherwise let
the cut be `phi_0 + c'`, of index s. For `i != s` the function
`floor(phi + i alpha)` is constant on the arc. For `i = s` its value at
`phi_0 + c_s` is its value at `phi_0` if `c_s < c'` and its value at
the cut if `c_s >= c'`. So the advances are the phase list of `phi_0`
in the first case and of `phi_0 + c'` in the second. ∎

**Lemma 5.2 (few lists of advances).** Fix an integer `m' >= 1` and a
real `eps` with `0 < eps <= 1/2` and `m' eps <= 2`. For `n >= 1/eps`,
consider the paths of length n, for all band systems, with every value
at least `Z_(m')`, with at most `eps n` bad steps, and with
`sum over i < n of (a_i + 1) <= 4n`. Once the set of their bad steps is
given, their lists of advances number at most

    (m' + 1)^(n/m') * 2^(n (4 + 2 m' eps) H2(2 m' eps / (4 + 2 m' eps))),

and the sets of bad steps number at most `2^(H2(eps) n)`. So the lists
number at most `2^(rho_1 n)`, where

    rho_1(m', eps) = H2(eps) + log2(m' + 1)/m' +
                     (4 + 2 m' eps) H2(2 m' eps / (4 + 2 m' eps)).

`rho_1` tends to 0 when `m'` tends to infinity and `m' eps` tends to 0.

*Proof.* A set of at most `eps n` of n positions is one of at most
`2^(H2(eps) n)` sets, because `eps <= 1/2`. Cut the positions into
consecutive **blocks** of `m'` positions, with fewer than `m'` left
over. A block is **marked** when it holds a bad step. On an unmarked
block the advances form one of at most `m' + 1` phase lists, by Lemma
5.1. The other positions number at most `l = m' eps n + m'`, which is at
most `2 m' eps n`. There the numbers `a_i + 1` are nonnegative integers
with sum at most 4n, so they form one of at most `binom(4n + l, l)`
lists. Now `binom(M, l) <= 2^(M H2(l/M))`, and
`(4n + l) H2(l/(4n + l))` increases with l, because its derivative in
l is `log2((4n + l)/l)`. ∎

## 6. The recursion on a block, and the certificate

A **triple** is `(b, d, g)` with b in `{0, 1, 2}`, `1 <= d <= 6` and
`3d <= g <= 18`; there are 153 triples. Let `a_0, ..., a_(m-1)` be a
phase list. A list of triples `tau_0, ..., tau_m` is **consistent**
with it when, for every `i < m`, with `tau_i = (b, d, g)` and
`tau_(i+1) = (b', d', g')`,

    e = a_i + b - b' >= 1,
    d = d' + 1 if e = 1,    d = 1 if e >= 2,
    g = max(3d, g' - 2e).

The **weight** of step i is `1/16` when `(d, g) = (1, 3)` and 1
otherwise. The **weighted count** of the phase list is the sum, over
the consistent lists, of the products of the weights of the m steps.
Every last triple is allowed.

**Certificate (a finite computation).** On each of the 121 cells of
length 120 the weighted count is below `2^67`.

The [evidence](evidence/_index.md) computes the count in exact
integers, with the weights 1 and 16, on every cell: the largest of
these integers is below `2^547`, and `16^120 = 2^480`. The largest
weighted count is `2^66.2378...`. The program also compares the
recursion with an enumeration from the definitions of d and G on every
cell of every length up to 8.

**Lemma 6.1.** Let a path with labels have 120 consecutive clean
steps, from `z_p` to `z_(p+120)`, with every value at least `Z_120` and
with `G(z_i) <= 18` for `p <= i <= p + 120`. Then the triples
`(b_i, d(z_i), G(z_i))` form a list consistent with the advances of
these steps, which form a phase list. A step of this list has weight
`1/16` exactly when it leaves a value that is pd of depth one.

*Proof.* The advances form a phase list by Lemma 5.1. `d(z_i) >= 1`
because `z_i` is odd, and `3 d(z_i) <= G(z_i) <= 18`. The exponent
`a_i + b_i - b_(i+1)` is `e_i`, by the definition of the advance, and
the other two rules are Lemma 1.3. A value is pd of depth one exactly
when `d = 1` and `G = 3`. ∎

## 7. High scores are rare

**Lemma 7.1.** In the setting of section 4, at most
`18 D_in + 3 log2(X + 1) + 14` values z of W have `G(z) > 18`.

*Proof.* Let u and v be the times of the first and last value of W. It
is enough to bound the times t in `[u, v]` with `G_t > 18`. The time v
counts for one. Let `t < v`. The terms of `G_t` at times
`t + j >= v` are at most `G_v - 2 (v - t)`, and
`G_v <= 3 log2(X + 1)`; so such a term exceeds 18 for at most
`(3/2) log2(X + 1)` times t. A term above 18 at a time `s = t + j < v`
has `d_s >= 7`. Call these times s, in `[u, v)`, **deep**; by the
proof of clause (a) there are at most `7 D_in + 5` of them. Group them
into maximal runs of consecutive times. In a run from `s_0` to `s_1`,
of k times, the depths are `l, l - 1, ..., l - k + 1` with
`l = d_(s_0)`, by Lemma 1.1. A time t in the run counts for at most k.
For `t < s_0` and s in the run,
`3 d_s - 2 (s - t) <= 3l - 2 (s_0 - t)`, which exceeds 18 for fewer
than `(3l - 18)/2` times t. If `d_(s_1) = 7`, then `l = k + 6` and
`(3l - 18)/2 = 3k/2`. Otherwise the next time is deep too, so it is v,
and `l = k + d_v <= k + log2(X + 1)`; this happens for at most one run.
Adding up, the times t number at most

    1 + (3/2) log2(X + 1) + (5/2)(7 D_in + 5) + (3/2) log2(X + 1). ∎

## 8. Clause (b1)

Put `lambda_0 = (alpha/2 - 67/120)/4`, so that
`(67/120 + 4 lambda_0)/alpha = 1/2`. The evidence encloses
`lambda_0 = 0.05853697...`.

**Clause (b1).** For every `c > 0` and every `lambda < lambda_0` there
are `delta > 0` and `X_0` such that, for every real `X >= X_0`, every
band system below X and every stretch of `N >= c sqrt(X)` pairwise
distinct values with `D_0 <= delta N`, more than `lambda N` values of
the stretch are pd of depth one.

*Proof.* It is enough to treat `0 < lambda < lambda_0`.

*Parameters.* Put `lambda' = (lambda + lambda_0)/2` and
`sigma = 4 (lambda_0 - lambda')/alpha`, so that
`(67/120 + 4 lambda')/alpha = 1/2 - sigma`. Put
`rho = sigma alpha / 2`. Choose a multiple `m'` of 120 and a real
`eps` in `(0, 1/2]` with `m' eps <= 2` and

    rho_1(m', eps) + 2 H2(eps) + (2 m' eps + 240 eps) log2 3 <= rho/2,

with `rho_1` as in Lemma 5.2; this is possible by the last sentence of
that lemma. Put `C_3 = 128 + 40/eps`,
`kappa_0 = 1 - lambda/lambda'` and `delta = kappa_0 / (2 (1 + C_3))`.
The threshold `X_0` is fixed by the finitely many inequalities below
that are said to hold for large X; they involve only c, `lambda` and
the chosen parameters.

*Windows.* Take X, a band system below X and a stretch as in the
statement. Put `n = ceil(log3(8X))`, so `8X <= 3^n < 24X`. Let W and
`D_in <= D_0` be as in section 4, and number the values of W as
`y_0, ..., y_q`. For an index i with `n <= i <= q` and `y_i` in U, the
**window** of i is the path `y_(i-n), ..., y_i`. Its **sources** are
`y_(i-n), ..., y_(i-1)`. A step of W lies in at most n windows and a
value in at most `n + 1`. Call the window **kept** when
`y_i >= X^(1/4)`, the variation of p along it is at most `n/8`, it has
at most `eps n` bad steps, and at most `eps n` of its values have
`G > 18`.

*Few windows are not kept.* The values are distinct, so fewer than
`X^(1/4)` of them are below `X^(1/4)`. By Lemma 4.1 the variations of
the windows add up to at most `n (16 D_in + log2 X)`, so fewer than
`8 (16 D_in + log2 X)` windows have variation above `n/8`. Their
numbers of bad steps add up to at most `n (4 D_in + log2 X)`, so at
most `(4 D_in + log2 X)/eps` windows have more than `eps n` bad steps.
By Lemma 7.1 at most `2 (18 D_in + 3 log2(X + 1) + 14)/eps` windows
have more than `eps n` values with `G > 18`. So the windows that are
not kept number at most

    X^(1/4) + C_3 (D_0 + log2(X + 1) + 1).

*A kept window.* By Lemma 4.1 (iii) every value of a kept window is at
least `y_i 2^(-n/8 - 3) >= X^(1/4) 2^(-n/8 - 3)`. Since
`2^n < (24X)^(1/alpha)` and `1/(8 alpha) < 1/4`, this exceeds
`Z_(m')` and `Z_120` for large X. The product of the ratios
`y_(j+1)/y_j = (3 + 1/y_j)/2^(e_j)` along the window gives
`2^(S_n) <= 2^(n/8 + 3) 4^n`. With `A_n <= S_n + 2`, the sum of the
numbers `a_j + 1` is `A_n + n <= 4n` for large X. So the window is one
of the paths of Lemma 5.2. Finally `v_n = 2^(2 - b) y_i`, with b the
label of `y_i`, is at most `4 y_i < 4X < 3^n`. So Lemma 3.1 (iii)
applies: the advances and the labels of the window determine `y_i`.

*Records.* Cut the positions of a kept window into blocks of `m'`
positions and a remainder, and mark the blocks that hold a bad step,
as in Lemma 5.2. Cut each unmarked block into its `m'/120`
**sub-blocks** of 120 positions. A sub-block is **spoiled** when one
of its 121 values has `G > 18`, and **good** otherwise. A value lies
in at most two sub-blocks, so at most `2 eps n` sub-blocks are
spoiled. The **record** of the window is: its set of bad steps; its
set of values with `G > 18`; its advances; its labels at the values
that are not the left end of a position of a good sub-block; and, on
each good sub-block, the list of the triples `(b, d, G)` of its 121
values. The record gives the advances and all the labels, so it
determines `y_i`.

*The number of records with few sources of depth one.* Consider the
kept windows with at most `lambda' n` sources that are pd of depth
one. There are at most `2^(H2(eps) n)` sets of bad steps and at most
`2^(H2(eps)(n + 1))` sets of values with `G > 18`. Given the set of
bad steps, the lists of advances number at most `2^((rho_1 - H2(eps)) n)`,
by Lemma 5.2. The labels outside the good sub-blocks are at most
`2 m' eps n + 240 eps n + 1` in number, with 3 choices each. On each
good sub-block the triples form a list consistent with its advances,
by Lemma 6.1, and those advances are a phase list of length 120. The
steps of weight `1/16` in the good sub-blocks leave sources that are
pd of depth one, so they number at most `lambda' n`, and the product
of the weights over the good sub-blocks is at least `16^(-lambda' n)`.
For given advances and a given set of good sub-blocks, the products of
the weights of all choices of one consistent list for each good
sub-block add up to the product of the weighted counts, which is below
`2^(67 n/120)` by the certificate. So the choices with product at
least `16^(-lambda' n)` number at most `2^((67/120 + 4 lambda') n)`.
Altogether, for large X the records number at most

    3 * 2^((67/120 + 4 lambda' + rho/2) n + H2(eps))
        <= 2^((67/120 + 4 lambda' + rho) n)
        <  (24X)^(1/2 - sigma/2).

*The count.* Distinct indices i have distinct values `y_i`, hence
distinct records. So fewer than `(24X)^(1/2 - sigma/2)` kept windows
have at most `lambda' n` sources that are pd of depth one. Call the
other kept windows **rich**. The indices of W that have no rich window
are: fewer than n at the start, those with `y_i` outside U, those
whose window is not kept, and those whose window is kept and not rich.
With the `D_0 - D_in` values of the stretch outside W, the values of
the stretch that do not end a rich window number at most

    D_0 + n + X^(1/4) + C_3 (D_0 + log2(X + 1) + 1) +
        (24X)^(1/2 - sigma/2).

With `D_0 <= delta N` the terms in `D_0` are at most `kappa_0 N / 2`.
The other terms are at most `kappa_0 c sqrt(X) / 2 <= kappa_0 N / 2`
for large X. So at least `(1 - kappa_0) N = (lambda/lambda') N` values
end a rich window. Let H be the number of values of the stretch that
are pd of depth one. Each is a source of at most n windows, and each
rich window has more than `lambda' n` such sources. So
`H n > (lambda/lambda') N lambda' n`, that is `H > lambda N`. ∎

## 9. Clause (c1)

**Setting.** Let `n >= 2` and `P = 3^n`. A **list** is a sequence of n
integers `a_0, ..., a_(n-1)`, each at least `-1`, with partial sums
`A_j`. **Labels** for a list are `b_0, ..., b_n` in `{0, 1, 2}` with
`e_i = a_i + b_i - b_(i+1) >= 1` for every i. With labels,
`S_i = e_0 + ... + e_(i-1)`, `A_i = S_i - b_0 + b_i`, `D = 2^(A_n)` is
an integer, and the **chart** is the positive integer C of section 3,
with n in place of k. Take a **past** list `a^-` and a **future** list
`a^+`, and let E be the largest `|A_j - j alpha|` over both lists and
`0 <= j <= n`. An integer w with `1 <= w <= P` **passes** when there
are labels on both lists, a **witness**, with

    b^-_n = b^+_0,    v2(w) = 2 - b^-_n,
    D_- w = C^- (mod P),    P w + C^+ = 0 (mod D_+).

`D_-` and `D_+` depend on the lists only. Every term of a chart is at
most `3^(n-1-i) * 4 * 2^(i alpha + E)`, so both charts are at most
`C_0 = (4/3) n P 2^E`.

**Lemma 9.1 (powers of 2 and 3).** For integers h and `n >= 1`,
`|2^h - 3^n| > 3^n / (1040 n^(13.3))`. If `2^h > 3^n`, then
`2^h - 3^n > 3^n / (520 n^(13.3))`.

*Proof.* By L328 with `q = n` and `p = h`,
`|h - n alpha| > 1/(360 n^(13.3))`. Put
`Lambda = (h - n alpha) ln 2`, so that `2^h / 3^n = e^Lambda` and
`|Lambda| > ln 2 / (360 n^(13.3))`. If `Lambda > 0`, then
`e^Lambda - 1 >= Lambda`, and `ln 2 / 360 > 1/520`. In general
`|e^Lambda - 1| >= min(1, |Lambda|)/2`: for `-1 <= Lambda < 0`,
`1 - e^Lambda >= |Lambda| - Lambda^2/2 >= |Lambda|/2`, and for
`Lambda < -1`, `1 - e^Lambda > 1 - 1/e > 1/2`. And
`ln 2 / 720 > 1/1040`. The evidence checks the two numerical
comparisons. ∎

**Clause (c1).** Let r and s be powers of 2, each at least 1, and d an
integer. Put `M = min(D_-, D_+)`, `K = s D_- - r P` and
`J = |K| + s C_0 / P`. Then `K != 0`, and the integers w that pass with
a witness having `r C^+ - s C^- = d` number at most

    (1 + 2J/M) (1 + s C_0 / |K|).

Moreover `|K| > r P / (1040 n^(13.3))`. So for every `eta > 0` there
are `eps > 0` and `n_0` such that this number is at most `P^eta`
whenever `n >= n_0`, `E <= eps n` and `log2(r s) <= eps n`, for every
d.

*Proof.* `s D_- / r` is a power of 2, possibly with a negative
exponent, and P is an odd integer above 1; so `K != 0`. Let w pass,
with a witness as in the statement. Put `y = (D_- w - C^-)/P`, an
integer, and `x = s y - r w`. Then

    K w = s (P y + C^-) - r P w = P x + s C^-,
    P x = s (D_- w - C^-) - r P w = r C^+ - s C^- = d  (mod M),

the second because M divides `D_-` and `D_+`, and
`P w = -C^+` modulo `D_+`. From the first line, `1 <= w <= P` and
`0 < C^- <= C_0`, we get `|x| <= J`. P is invertible modulo M, so x
lies in one class modulo M, which leaves at most `1 + 2J/M` values.
For each x the first line puts w in a real interval of length
`s C_0 / |K|`, which holds at most `1 + s C_0 / |K|` integers. This is
the bound.

Write `s D_- / r = 2^h`. Then `|K| = r |2^h - 3^n|`, and Lemma 9.1
gives the lower bound. Now let `E <= eps n` and
`log2(r s) <= eps n`. Then `D_- <= P 2^E` and `M >= P 2^(-E)`, so
`|K| <= max(r, s) P 2^E` and
`2J/M <= 2^(3 eps n + 1) (1 + (4/3) n)`. And
`s C_0 / |K| <= (s/r) (4/3) n 2^E * 1040 n^(13.3)`. So the bound is at
most `2^(5 eps n)` times a power of n, which is at most
`P^eta = 2^(eta alpha n)` for `eps = eta alpha / 6` and large n. ∎

## 10. Clause (c2)

Put `gamma = (H2(1/10) + 3/10)/alpha`. The evidence encloses
`gamma = 0.48518220...`, and `gamma < 1/2` is the integer inequality
`8 * 10^10 < 3^5 * 9^9`.

**Clause (c2).** For every `eta > 0` there are `eps > 0` and `n_0`
such that, for `n >= n_0` and `E <= eps n`, at most `P^(gamma + eta)`
integers w pass with a witness for which some integer k has
`S^+_i - S^-_i = k` for all but at most `n/10` indices `0 <= i < n`.

*Proof.* Take such a w, witness and k. At least one index i has
`S^+_i - S^-_i = k`, and `|S_i - i alpha| <= E + 2` on each list, so
`|k| <= 2E + 4`. Put `k' = k + b^-_0 - b^+_0`, and let r and s be the
powers of 2 with `s/r = 2^(k')` and `min(r, s) = 1`. Then
`log2(r s) = |k'| <= 2E + 6`. Put

    h_i = r 2^(A^+_i + 2 - b^+_i) - s 2^(A^-_i + 2 - b^-_i)
        = r 2^(S^+_i + 2 - b^+_0) - s 2^(S^-_i + 2 - b^-_0).

Then `r C^+ - s C^- = sum over i < n of 3^(n-1-i) h_i`, and `h_i = 0`
exactly when `S^+_i - S^-_i = k`. So at most `n/10` of the `h_i` are
not 0.

*The number of differences.* Fix r and s. At each index the two labels
`b^+_i` and `b^-_i` give at most nine values of `h_i`. For `0 < t < 1`,
the sum of `t^j` over the sequences `(h_i)`, with j the number of
nonzero terms, is at most `(1 + 8t)^n`: an index has the value 0 and
at most eight others, or at most nine values none of which is 0, and
`9t <= 1 + 8t`. So the sequences with at most `n/10` nonzero terms
number at most `t^(-n/10) (1 + 8t)^n`, which at `t = 1/72` is
`2^((H2(1/10) + 3/10) n)`. They give at most that many values of
`d = r C^+ - s C^-`.

*The count.* There are at most `4E + 13` pairs (r, s). For each pair
and each d, clause (c1) bounds the w. Let `eps'` and `n_0'` be those
of clause (c1) for `eta/2`, and let `E <= eps n` with
`3 eps <= eps'`; then `log2(r s) <= eps' n` for large n. So the w
number at most

    (4E + 13) 2^((H2(1/10) + 3/10) n) P^(eta/2) <= P^(gamma + eta)

for large n. ∎

## 11. Clause (b2)

For a value `z_i` of an orbit `z_0, z_1, ...` of O, let Y be the power
of 2 with `Y <= z_i < 2Y` and `n = ceil(log3(8Y))`, the **clock** of
`z_i`. When `i >= n`, put `S^-_l = e_(i-n) + ... + e_(i-n+l-1)` and
`S^+_l = e_i + ... + e_(i+l-1)` for `0 <= l < n`. The value `z_i`
**agrees** when some integer k has `S^+_l - S^-_l = k` for all but at
most `n/10` of these l; otherwise it **disagrees at every offset**.

**Clause (b2), first part.** For every `c > 0` and every `kappa > 0`
there are `delta > 0` and `X_0` such that, for every real `X >= X_0`,
every band system below X and every stretch of `N >= c sqrt(X)`
pairwise distinct values with `D_0 <= delta N`, at most `kappa N`
values `z_i` of the stretch with `i >= n` agree.

*Proof.* *Parameters.* Put `sigma' = (1/2 - gamma)/2`. Let `eps_c` and
`n_c` be the `eps` and `n_0` of clause (c2) for `eta = sigma'/2`. Put
`rho = sigma' alpha / 4`, and choose `m'` and `eps` as in Lemma 5.2
with `rho_1(m', eps) <= rho`. Put `eps_1 = min(1/8, eps_c / 2)`.

*Windows.* Take X, a band system and a stretch as in the statement,
and let W, `D_in` and `y_0, ..., y_q` be as in section 8. Put
`n_max = ceil(log3(8X))`. Consider the indices i with
`n_max <= i <= q - n_max`, `y_i` in U and `y_i >= X^(1/4)`. Let n be
the clock of `y_i`. Then `n <= n_max`, and `n >= (1/4) log3 X`, so
`n_max <= 5n` for large X. The **window** of i is the path
`y_(i-n), ..., y_(i+n)`; it lies in W. Call it **kept** when the
variation of p along it is at most `eps_1 n` and it has at most
`eps n` bad steps. A step of W lies in at most `2 n_max` windows. As
in section 8, by Lemma 4.1 the windows that are not kept number at
most `C_4 (D_0 + log2 X)`, with `C_4 = 160/eps_1 + 40/eps`.

*A kept window gives a passing integer.* Let the window of i be kept.
Its **past** is the path `y_(i-n), ..., y_i` and its **future** the
path `y_i, ..., y_(i+n)`, with their advances `a^-` and `a^+` and
their labels. As in section 8, for large X every value of the window
is at least `Z_(m')` and at least n, and both paths are among the
paths of Lemma 5.2. The labels are labels for the lists in the sense
of section 9, with `e_j` the halving exponents of the orbit. Let b be
the label of `y_i` and `w = 2^(2 - b) y_i`. Then `v2(w) = 2 - b`,
`b^-_n = b^+_0 = b`, and `1 <= w <= 4 y_i < 8Y <= P`. By Lemma 3.1
(ii) for the past, `D_- w = P v + C^-` with v an integer; and for the
future, `D_+ v' = P w + C^+` with `v'` an integer. So w passes, with
the labels of the window as witness. On each of the two paths
`A_j - j alpha = log2(y/y') + c + (b_j - b_0)`, where y is the first
value, `y'` the value at j, and `0 <= c <= n/(3n ln 2) < 1`. By Lemma
4.1 (iii), `E <= eps_1 n + 6`, which is at most `eps_c n` for large X.
If `y_i` agrees, the witness has `S^+_l - S^-_l = k` for all but at
most `n/10` indices, since its sums `S^-_l` and `S^+_l` are those of
the definition.

*The count.* Fix a power of 2, Y, and so n and `P = 3^n < 24Y`. The
kept windows of the values in `[Y, 2Y)` have at most
`2^(2 rho n)` pairs of lists, by Lemma 5.2. For each pair, clause (c2)
bounds the integers w of the agreeing values by `P^(gamma + sigma'/2)`,
and distinct values `y_i` give distinct w, because `y_i` is the odd
part of w. So the agreeing values with a kept window in `[Y, 2Y)`
number at most

    2^(2 rho n) P^(gamma + sigma'/2) <= (24Y)^(1/2 - sigma').

The sum over the powers of 2 up to X is at most
`4 (24X)^(1/2 - sigma')`. The other values of the stretch are the
`D_0` values outside U, at most `2 n_max` values at the two ends of W,
fewer than `X^(1/4)` small values, and those whose window is not kept.
So the agreeing values number at most

    D_0 + 2 n_max + X^(1/4) + C_4 (D_0 + log2 X) + 4 (24X)^(1/2 - sigma').

With `delta = kappa / (2 (1 + C_4))` and large X this is at most
`kappa N`. ∎

**Clause (b2), second part.** For every `c > 0` there are
`delta > 0` and `X_0` such that every stretch as above has at least
`N/20` values that lie in U, are pd of depth one and disagree at every
offset.

*Proof.* `lambda_0 > 1/20` is the integer inequality `3^60 > 2^91`.
Put `lambda = (1/20 + lambda_0)/2` and
`kappa = (lambda - 1/20)/4`. Take `delta` at most kappa and at most
the two numbers that clause (b1) gives for `lambda` and the first part
gives for kappa, and `X_0` at least theirs. Then more than
`lambda N` values are pd of depth one. Remove those outside U, at most
`kappa N`; those that agree, at most `kappa N`; and those with
`i < n`, at most `n_max <= kappa N` for large X. More than `N/20`
remain. ∎

**The equivalence.** Let R be the statement: no orbit of O that tends
to infinity has, for some `c > 0`, a sequence of reals
`X -> infinity`, band systems below X and stretches with
`N >= c sqrt(X)` and `D_0 = o(N)`. Let R' be the same statement for
the sequences in which, in addition, at least `N/20` values of each
stretch lie in U, are pd of depth one and disagree at every offset. R
implies R'. Conversely, the values of an orbit that tends to infinity
are distinct, so by the second part every sequence as in R is, from
some X on, a sequence as in R'. So R and R' are equivalent.

## 12. Clause (c3)

A list of labels `b_0, ..., b_120` on a phase list of length 120 is a
**bridge** when it is a list of labels in the sense of section 9 and
`b_0 = b_120 = 1`.

**Certificate (a finite computation).** On each of the 121 cells of
length 120 the phase list has more than `2^133` bridges.

The [evidence](evidence/_index.md) counts the bridges on every cell in
exact integers; the least number is
12527248470280220602622019860835545288547.

**Certificate (a finite computation).** For `6 <= n <= 64`,
`2^(ceil(n alpha)) - 3^n >= 8n/3`. Also
`(3 * 3^65)^10 >= 4160^10 * 65^143` and `66^143 < 3^10 * 65^143`.

**Clause (c3).** Let `n >= 6` and `P = 3^n`. There is a real `phi` in
`[0, 1)` whose phase list `a_0, ..., a_(n-1)` has
`D = 2^(A_n) > P`. For it, at least `2^(133 n/120 - 136)` distinct
rationals `w = C/(D - P)`, with C the chart of labels with
`b_0 = b_n = 2`, have the following properties: `1 <= w <= P`; the
numerator of w is odd and its denominator is prime to 6; and
`D w - C = P w`.

*Proof.* *The phase.* For `phi` in `[0, 1)`,
`A_n = floor(phi + n alpha)`, which is `ceil(n alpha)` when
`phi >= 1 - {n alpha}`. Take such a `phi`. Then `P < D < 2P`.

*The labels.* Put `b_0 = 2` and `b_1 = 1`. On the positions 1 to
`120 Q`, with `Q = floor((n - 3)/120)`, put Q bridges one after
another; position `1 + 120 j` starts the phase list of
`phi + (1 + 120 j) alpha`. Put the label 1 from there to the value
`n - 2`. If `a_(n-2) = 2`, put `b_(n-1) = b_n = 2`; otherwise
`a_(n-1) = 2`, and put `b_(n-1) = 1`, `b_n = 2`. Every exponent
`a_i + b_i - b_(i+1)` is at least 1. By the first certificate there
are more than `2^(133 Q)` such lists of labels, and
`133 Q >= 133 n/120 - 136`.

*Distinct charts.* With `b_0 = 2` the chart is
`sum over i < n of 3^(n-1-i) 2^(S_i)`, with `0 = S_0 < S_1 < ...`. The
2-adic valuation of `C - 3^(n-1)` is `S_1`; removing that term gives
`S_2`, and so on. So C gives the `S_i`, hence the exponents and the
labels. Distinct lists of labels give distinct C and distinct w.

*The properties.* `D w - C = P w` holds by the definition of w. C is
odd because `v2(C) = 2 - b_0 = 0`, and `D - P` is prime to 2 and to 3.
For a phase list `i alpha - 1 < A_i < i alpha + 1`, so each term of C
is between `P/6` and `(8/3) P`. Hence `C >= n P/6`, and with
`D - P < P` this gives `w > n/6 >= 1`. Also `C <= (8/3) n P`, so
`w <= P` as soon as `D - P >= 8n/3`. For `n <= 64` this is the second
certificate. For `n >= 65`, Lemma 9.1 gives
`D - P > P/(520 n^(13.3))`, and `P/(520 n^(13.3)) >= 8n/3` is the
inequality `(3P)^10 >= 4160^10 n^143`. It holds at `n = 65` by the
certificate. From n to `n + 1` its left side is multiplied by `3^10`
and its right side by at most `(66/65)^143 < 3^10`. ∎

**What the control shows.** Use the list of the clause as past and as
future, with the same labels on both. Then `C^+ = C^-`, the sums
`S^+_i` and `S^-_i` are equal for every i, and `v2(w) = 0 = 2 - b_n`.
The two identities `D w - C = P w` and `P w + C = D w` are the two
congruences of section 9, read in the ring of the rationals with
denominator prime to 3 and in the ring of those with odd denominator.
So if rational w were allowed, at least `2^(133 n/120 - 136)` values of
w would pass at the one difference `C^+ - C^- = 0`, and with
`S^+_i - S^-_i = 0` for every i. That is `P^(0.69928... - o(1))`,
above the bounds of clauses (c1) and (c2). In the proof of clause (c1)
all these w have `x = 0` and lie in the one real interval there; the
proof counts the integers of that interval.

## 13. What the proof does not give

These remarks are not part of the claim.

**No threshold.** The numbers `delta`, `X_0`, `eps` and `n_0` of
clauses (b1), (b2), (c1) and (c2) are not computed. They come from
choices of parameters and from "for large X" or "for large n" steps
that could be made explicit; the proof does not do so.

**Clause (a) excludes nothing without H1.** Without H1 the number K
can be of the order of N. Clause (a) then says that a stretch with few
values outside U has at least about `2N/5` values that are pd of depth
at most 6.

**Nothing about a witness without H1.** Clauses (b1) and (b2) say
what a stretch of about `sqrt(X)` distinct values almost wholly in the
bands must contain. They do not exclude it. The count that would
exclude it, a bound below `sqrt(P)` for the passing integers whose
witness disagrees at every offset, is not proved here.

**Where integers are used.** Clause (c1) counts the integers in a
real interval; clause (c3) shows that the count fails for rationals.
Lemma 3.1 (iii) uses that `v_0` is an integer.

**Where the published input enters.** L328 enters through Lemma 9.1
only: in the lower bound for `|K|` of clause (c1), which clauses (c2)
and (b2) inherit, and in clause (c3) for `n >= 65`. The bound
`(1 + 2J/M)(1 + s C_0/|K|)` of clause (c1) does not use it. Clauses
(a) and (b1) do not use it.

**What the evidence checks.** [The evidence](evidence/main.py)
computes the three certificates, encloses the constants, and tests the
identities and clause (a) on orbits that reach 1. No divergent orbit
is known, so no finite computation tests clauses (b1) and (b2), and
clauses (c1) and (c2) are asymptotic.
