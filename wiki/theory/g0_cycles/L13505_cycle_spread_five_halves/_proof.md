---
name: theory/g0_cycles/L13505_cycle_spread_five_halves/_proof
desc: |
  Proof that a nontrivial cycle has an odd point above five halves of its
  least element, and of the one-sided bound for n ln 2 - K ln 3: the cycle
  identities, two signed integrals and their denominators, three size
  bounds, the continued fraction of log2 3, the rotation of the ranks, a
  first count, the range of at most 2^8192 odd points by a finite tree,
  convexity of the normalized points, two bounds on equal pair sums, a
  second count, and what the proof does not give.
tags: []
sources: []
created: 2026-11-30T02:37:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13505_cycle_spread_five_halves/_proof

[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|..]]

***

Proof of [the claim](_index.md). Clause (b) is proved in sections 3 to 6
and uses nothing about cycles. Clause (a) is proved by contradiction in
sections 7 to 12, and uses clause (b). Section 13 says what the proof
does not give. The proof uses no claim of the corpus. It uses two
published results, stated where they enter (Lemma 4.1 and section 6),
and four finite computations, each marked **Certificate**, which the
[evidence](evidence/_index.md) reruns.

## 1. Conventions

On the positive integers, `T(x) = x/2` for even x and `T(x) = (3x + 1)/2`
for odd x. A **cycle** is a finite set of positive integers that T
permutes cyclically. For a cycle, z is its least element, K the number
of its odd elements, which are called its **odd points**, and n the
number of its elements.

`ln` is the natural logarithm, `log2` and `log3` are logarithms to base
2 and 3, and `alpha = log2 3`. For positive integers n and K put

    Lambda = n ln 2 - K ln 3.

**Clause (a).** A cycle other than `{1, 2}` has an odd point greater
than `5z/2`.

**Clause (b).** If n and K are positive integers with `Lambda > 0`, then
`Lambda > 2^(-53) K^(-25/6)`. Consequently a cycle other than `{1, 2}`
has `z < (2^53 / 3) K^(31/6)`.

## 2. The cycle identities

**Lemma 2.1.** Let a cycle other than `{1, 2}` be given.

- (i) z is odd, `z >= 3` and `K >= 2`.
- (ii) Let `x_0, ..., x_(K-1)` be the odd points in the order in which T
  meets them, with `x_K = x_0`, and `e_i = v2(3 x_i + 1)`. Then
  `2^(e_i) x_(i+1) = 3 x_i + 1` and `e_0 + ... + e_(K-1) = n`.
- (iii) With these n and K, Lambda is the sum of the `ln(1 + 1/(3 x_i))`,
  and `0 < Lambda < K / (3z)`.
- (iv) `alpha < n/K < 2`.

*Proof.* (i) `T(x) < x` for even x, so the least element is odd. `T(1) = 2`
and `T(2) = 1`, so a cycle that contains 1 is `{1, 2}`; hence `z >= 3`.
(ii) From an odd x, T gives `(3x + 1)/2` and then halves until the value
is odd; that takes `v2(3x + 1)` steps in all and ends at
`(3x + 1) / 2^(v2(3x + 1))`. The steps of one lap number n. (iii) The
product of the equations of (ii) is `2^n = product of (3 + 1/x_i)`. Take
logarithms, and use `0 < ln(1 + u) < u` with `x_i >= z`. (iv) Each factor
`3 + 1/x_i` lies strictly between 3 and 4, because `x_i >= 3`. Last, if
`K = 1` then (ii) reads `(2^n - 3) z = 1`, so `z = 1`. ∎

## 3. Two integrals: signs and denominators

For real or complex x other than 0 and 70 put

    v = x (70 - x),    s = (x - 35)^2 = 1225 - v,
    F = s (s - 25) (s - 49),    f = F / v^2,    R_m = f^m / v,

where m is a positive odd integer. As polynomials in x,

    s - 49 = x^2 - 70x + 1176 = (x - 28)(x - 42),
    s - 25 = x^2 - 70x + 1200 = (x - 30)(x - 40),
    s      = x^2 - 70x + 1225 = (x - 35)^2,

so F is a polynomial P of degree 6 and `R_m = P^m / (x (70 - x))^(2m+1)`.
Put

    J_1 = integral of R_m over [35, 40],
    J_2 = integral of R_m over [40, 42],
    theta_1 = ln(4/3),    theta_2 = ln(9/8).

**Lemma 3.1 (signs).** `J_1 > 0 > J_2`.

*Proof.* On `35 < x < 40`, `0 < s < 25`, so `F > 0`. On `40 < x < 42`,
`25 < s < 49`, so `F < 0`. On both, `v > 0`, and m is odd. ∎

**Lemma 3.2 (denominators).** Let r be the residue of `R_m` at `x = 0`,
let `d_h = lcm(1, ..., h)`, and put `C = 70 * 2^m * d_(2m)`. Then `C r`,
`C (J_1 - r theta_1)` and `C (J_2 - r theta_2)` are integers.

*Proof.* The divisor `(x (70 - x))^(2m+1)` has leading coefficient `-1`.
So division gives polynomials V and W with integer coefficients,
`P^m = V (x (70 - x))^(2m+1) + W`, where W has degree less than `4m + 2`
and V has degree `2m - 2`. `R_m` is unchanged by `x -> 70 - x`, so its
partial fractions are

    R_m = V + sum over 1 <= l <= 2m+1 of r_l (x^(-l) + (70 - x)^(-l)),

with `r_1 = r`.

*The coefficients.* `r_l` is the coefficient of `x^(2m+1-l)` in the
power series at 0 of `G(x) = P(x)^m (70 - x)^(-(2m+1))`. Put
`Delta = 840`. For c equal to 1176, 1200 or 1225,

    (Delta u)^2 - 70 Delta u + c = c (1 - (70 Delta / c) u + (Delta^2 / c) u^2),

and `70 Delta / c` and `Delta^2 / c` are integers. Also
`(70 - Delta u)^(-(2m+1)) = 70^(-(2m+1)) (1 - 12u)^(-(2m+1))`, a series
with integer coefficients times a constant. And
`1176 * 1200 * 1225 = (70 Delta)^2 / 2`. So

    G(Delta u) = (Delta^(2m) / (70 * 2^m)) * (a power series in u
                 with integer coefficients).

The coefficient of `u^(2m+1-l)` on the left is `r_l Delta^(2m+1-l)`.
Hence

    70 * 2^m * r_l / Delta^(l-1) is an integer, for 1 <= l <= 2m+1.   (3.1)

*The integrals.* Let B be 40 or 42 and integrate from 35 to B.

- V has integer coefficients and degree at most `2m - 2`. Its integral
  is a sum of terms `c_i (B^(i+1) - 35^(i+1)) / (i + 1)` with
  `i + 1 <= 2m - 1`, so `d_(2m)` times it is an integer.
- For `l >= 2`, the integral of `x^(-l) + (70 - x)^(-l)` is
  `((70 - B)^(1-l) - B^(1-l)) / (l - 1)`; the primitive vanishes at 35.
  By (3.1), `70 * 2^m r_l (70 - B)^(1-l)` is an integer times
  `(Delta / (70 - B))^(l-1)`, and likewise with B. The numbers 28, 30, 40
  and 42 divide 840, and `l - 1 <= 2m` divides `d_(2m)`.
- For `l = 1`, the integral of `1/x + 1/(70 - x)` is `ln(B / (70 - B))`,
  which is `ln(4/3)` at `B = 40` and `ln(3/2)` at `B = 42`.

So C times `(integral of R_m over [35, B]) - r ln(B / (70 - B))` is an
integer for both B. The case `B = 40` is the claim for `J_1`. The
difference of the two cases is the claim for `J_2`, because
`ln(3/2) - ln(4/3) = theta_2`. And `C r` is an integer by (3.1) with
`l = 1`. ∎

## 4. Three size bounds

**The published bound.** Write `theta(y)` for the sum of `ln p` over the
primes `p <= y`.
[[../library/dusart_2010_estimates_some_functions_over_primes_without_r_h/proposition_5_1|Dusart's Proposition 5.1 states that theta(x) - x < x/36260 for every x > 0]].
So `theta(y) < 1.000081 y` for every `y > 0`. The weaker constant
1.000081 is Schoenfeld's of 1976, which Dusart's paper quotes in the
proof of its Lemma 3.3; the proof below needs no more than that.

**Lemma 4.1 (least common multiples).** For every even `h >= 4000`,
`d_h <= (15/2)^(h/2)`. Hence `C <= 70 * 15^m` when `m >= 2000`.

*Proof.* **Certificate.** For every even h with `4000 <= h <= 2^18`,
the number of binary digits of `d_h` is at most `93 h / 64`. So
`d_h < 2^(93h/64)` there, and `2^(93/64) < (15/2)^(1/2)` because
`2^125 < 15^32`.

Let `h >= 2^18`. A prime power `p^j <= h` contributes `ln p` to
`ln d_h`, so `ln d_h` is the sum of `theta(h^(1/j))` over `j >= 1`, and
the terms with `h^(1/j) < 2` vanish. There are fewer than `log2 h`
terms with `j >= 3`, each at most `theta(h^(1/3))`. By the published
bound,

    ln d_h / h < 1.000081 (1 + h^(-1/2) + (log2 h) h^(-2/3)).

Both variable terms decrease for `h >= 2^18`, where they are `1/512`
and `18/4096`. So `ln d_h / h < 1.000081 (1 + 1/512 + 18/4096) <
1007/1000 < (1/2) ln(15/2)`.

Last, `C = 70 * 2^m d_(2m) <= 70 * 2^m (15/2)^m`. ∎

The threshold matters: the bound of the lemma fails at `h = 2866`.

**Lemma 4.2 (the residue).** `|r| < 8192^m / 45`.

*Proof.* r is the integral of `R_m / (2 pi i)` over the circle
`|x| = 25`. The six roots d of P are 28, 42, 30, 40, 35 and 35. On the
circle write `c = cos(arg x)`. Then `|x - d|^2 = 625 + d^2 - 50 d c`,
which is largest at `c = -1`. And

    |x - d|^2 / |70 - x|^2 = (625 + d^2 - 50 d c) / (5525 - 3500 c)

has derivative in c of the sign of
`3500 d^2 - 276250 d + 2187500 = 3500 (d - 70)(d - 125/14)`, which is
negative for each root. So this ratio is largest at `c = -1` too. Pair
two of the roots with the two factors `70 - x` of the denominator of f;
with `|x|^2 = 625` this gives

    |f(x)| <= f(-25) = 53 * 67 * 55 * 65 * 60^2 / (625 * 95^2)
            = 73122192 / 9025 < 8192

on the circle. There `|v| = 25 |70 - x| >= 25 * 45`. So
`|r| <= 25 * f(-25)^m / (25 * 45)`. ∎

**Lemma 4.3 (the integrals).**
`|J_1| + |J_2| <= (7/1176) 251^(-m)` and `J_1 > 253^(-m) / 12250`.

*Proof.* As a function of s, `f = s (s - 25)(s - 49) / (1225 - s)^2`.
**Certificate.** `|f| < 1/251` for `0 <= s <= 49`, and `f > 1/253` for
`10.24 <= s <= 10.89`. The evidence proves both in exact arithmetic on
cells of length `1/100` in s, with each factor replaced by its extreme
value on the cell.

For `35 <= x <= 42`, s runs over `[0, 49]` and `1176 <= v <= 1225`.
`R_m` keeps one sign on each of the two intervals, so
`|J_1| + |J_2|` is the integral of `|f|^m / v` over `[35, 42]`, which is
at most `7 * 251^(-m) / 1176`. For `38.2 <= x <= 38.3`, s lies in
`[10.24, 10.89]`; `R_m >= 0` on `[35, 40]`, so
`J_1 > (1/10) 253^(-m) / 1225`. ∎

## 5. The one-sided bound for large K

**Proposition 5.1.** Let n and K be positive integers with
`K >= 2^8192` and `alpha < n/K < 2`. Then `Lambda > 2^(-53) K^(-25/6)`.

*Proof.* Put `a = 2n - 3K` and `b = 2K - n`. Then `2a + 3b = n` and
`a + 2b = K`, and `theta_1 = 2 ln 2 - ln 3`, `theta_2 = 2 ln 3 - 3 ln 2`.
So

    Lambda = a theta_1 - b theta_2.

From `K < n < 2K`: `0 < b < K` and `a < K`. From `3^12 > 2^19`,
`alpha > 19/12`, so `a > (2 alpha - 3) K > K/6`.

Put `lambda = 251/15` and let m be the least positive odd integer with
`lambda^m >= K`. Since `251^2000 < 2^8192 * 15^2000`, `m > 2000`; and
`m - 2` is a positive odd integer, so `lambda^(m-2) < K`. Put

    delta = C (a J_1 - b J_2),    I = C r Lambda - delta.

By Lemma 3.1, `delta > 0`. By Lemmas 4.1 and 4.3,

    delta < C K (|J_1| + |J_2|) <= 70 * 15^m * K * (7/1176) 251^(-m)
          = (5/12) K lambda^(-m) <= 5/12.

And `I = -C (a (J_1 - r theta_1) - b (J_2 - r theta_2))` is an integer,
by Lemma 3.2.

*If I is not 0.* Then `|C r Lambda| = |I + delta| > 1/2`. By Lemmas 4.1
and 4.2,

    Lambda > 1 / (2 C |r|) > (45/140) (15 * 8192)^(-m)
           > (1/4) (15 * 8192)^(-m).

Now `(15 * 8192)^2 < 2^34`, and `(15 * 8192)^6 < lambda^25` gives
`(15 * 8192)^(m-2) < lambda^(25 (m-2) / 6) < K^(25/6)`. So
`Lambda > 2^(-36) K^(-25/6)`.

*If I is 0.* Then `C r Lambda = delta > 0`, so `r > 0`, and
`r Lambda = a J_1 - b J_2 > a J_1`. By Lemmas 4.2 and 4.3,

    Lambda > a J_1 / r > (K/6) (253^(-m) / 12250) (45 / 8192^m)
           > 2^(-11) K (8192 * 253)^(-m).

Now `(8192 * 253)^2 < 2^42`, and `(8192 * 253)^6 < lambda^31` gives
`(8192 * 253)^(m-2) < K^(31/6)`. So
`Lambda > 2^(-53) K^(1 - 31/6) = 2^(-53) K^(-25/6)`. ∎

The second case cannot be left out: nothing in the construction keeps
the integer I away from 0. It is the factor K in that case, from
`a > K/6`, that keeps the exponent at `25/6`.

## 6. The continued fraction, and clause (b)

alpha is irrational. Let `a_0, a_1, ...` be its partial quotients and
`p_i / q_i` its convergents, so `q_(i+1) = a_(i+1) q_i + q_(i-1)` with
`q_(-1) = 0`. Two published theorems of Khinchin's book are used:

- [[../library/khinchin_continued_fractions/theorem_13|Theorem 13: for all i >= 0, |alpha - p_i/q_i| > 1/(q_i (q_(i+1) + q_i))]];
- [[../library/khinchin_continued_fractions/theorem_19|Theorem 19, Legendre's criterion: an irreducible fraction a/b with |alpha - a/b| < 1/(2 b^2) is a convergent of alpha]].

**Lemma 6.1.** Let `Q >= 1` and `B >= 1` be such that `a_(i+1) <= B`
for every `i >= 0` with `q_i <= Q`. Then for all integers n and K with
`1 <= K <= Q`,

    |alpha - n/K| > 1 / ((B + 2) K^2).

*Proof.* Write `n/K = p/q` in lowest terms, so `q <= K`. If `p/q` is a
convergent `p_i / q_i`, then `q_i = q <= Q`, so
`q_(i+1) <= (B + 1) q_i`, and Theorem 13 gives
`|alpha - p/q| > 1/((B + 2) q^2)`. If it is not a convergent, Theorem 19
gives `|alpha - p/q| >= 1/(2 q^2) > 1/((B + 2) q^2)`. And `q <= K`. ∎

**Certificate.** Every partial quotient `a_(i+1)` with
`q_i <= 2^8192` is at most 8228, and every one with `q_i <= 2^48` is at
most 55. The evidence encloses alpha between two rationals whose
continued fractions agree through the first denominator above `2^8192`:
that is 4748 partial quotients, `a_0` included.

**Corollary 6.2.** For integers n and K: if `1 <= K <= 2^8192` then
`|alpha - n/K| > 1/(8230 K^2)`, and if `1 <= K <= 2^48` then
`|alpha - n/K| > 1/(57 K^2)`.

*Proof of clause (b).* Let `Lambda > 0`. If `n >= 2K`, then
`Lambda >= K ln(4/3) > 1/4`. Otherwise `alpha < n/K < 2`. If
`K >= 2^8192`, this is Proposition 5.1. If `K <= 2^8192`, then by
Corollary 6.2

    Lambda = K ln 2 (n/K - alpha) > ln 2 / (8230 K) > 2^(-53) K^(-25/6).

For a cycle other than `{1, 2}`, Lemma 2.1 (iii) gives
`K / (3z) > Lambda > 2^(-53) K^(-25/6)`. ∎

## 7. The rotation of the ranks

From here to the end of section 12, a cycle other than `{1, 2}` is
fixed **whose odd points are all at most `5z/2`**, and a contradiction
is derived. The notation is that of Lemma 2.1. Put `eta = Lambda / ln 2`
and `w = log2(5/4)`.

**Normalized points.** For an odd point x put `t = 2` if `x < 2z` and
`t = 1` otherwise, and `y = t x`. Then y is an integer in `[2z, 4z)`,
and x is the odd part of y, so distinct odd points have distinct y. List
them as `y_0 < y_1 < ... < y_(K-1)`. The **rank** of an odd point is
the index of its y, and `t_j` is the **toll** of the point of rank j.
The point z has `y_0 = 2z`. Extend the list by `y_(j+K) = 2 y_j` for
all `j >= 0`.

**Lemma 7.1 (rotation).** There is an integer s such that the successor
of the odd point of rank j has rank `(j + s) mod K`, and

    2 y_(j+s) = 3 y_j + t_j    (0 <= j < K).                       (7.1)

Moreover `s = n - K` and `gcd(s, K) = 1`.

*Proof.* Let x be an odd point with successor
`x' = (3x + 1) / 2^e`, and let `y, t` and `y', t'` belong to them. Put
`g = 3y + t = t (3x + 1)`. Then `g / y' = t 2^e / t'` is a power of 2.
From `2z <= y <= 4z - 1`: `6z < g < 12z`. With `2z <= y' < 4z` this
gives `3/2 < g / y' < 6`. So

    y' = g/2 if g < 8z,    y' = g/4 if g >= 8z.

Along the list, `g_j = 3 y_j + t_j` strictly increases, because
`y_(j+1) >= y_j + 1` and the tolls are 1 or 2. Let s be the number of j
with `g_j >= 8z`; they are the last s ranks. Their images `g_j / 4` lie
in `[2z, 3z)` and increase with j. The images `g_j / 2` of the other
ranks lie in `(3z, 4z)` and increase with j. So the image of rank j has
rank `j + s - K` when `j >= K - s` and rank `j + s` otherwise, and in
both cases `2 y_(j+s) = g_j` by the extension.

The successor map permutes the K odd points in one cycle, so
`j -> (j + s) mod K` is one cycle, and `gcd(s, K) = 1`. On an edge,
`2^e = (g / y') (t' / t)`. Around the cycle the factors `t' / t` cancel
and the factors `g / y'` multiply to `2^(K-s) 4^s`. So `n = K + s`. ∎

For a starting rank j and `i >= 0` write `q_i = floor((j + i s) / K)`
and `r_i = (j + i s) mod K`, so that the point after i steps has rank
`r_i` and `y_(j + i s) = 2^(q_i) y_(r_i)`. Multiplying (7.1) at rank
`r_i` by `2^(q_i)`:

    2 y_(j + (i+1) s) = 3 y_(j + i s) + 2^(q_i) t_(r_i).           (7.2)

**Lemma 7.2 (positions).** For `0 <= j < K`,
`|log2(y_j / (2z)) - j/K| <= eta`.

*Proof.* Start at rank 0 and let `x^(l)` be the odd point after l
steps. Since `2^(q_l) t_(r_l) / y_(l s) = 1 / x^(l)`, (7.2) reads
`2 y_((l+1) s) = 3 y_(l s) (1 + 1/(3 x^(l)))`. So for `0 <= i < K`,

    log2 y_(i s) = log2(2z) + i (alpha - 1) + S_i,

where `S_i` is the sum of `log2(1 + 1/(3 x^(l)))` over `l < i`. By
Lemma 2.1 (iii) the sum over a whole lap is eta, so `0 <= S_i <= eta`.
From `n = K + s` and `n = alpha K + eta`: `alpha - 1 = s/K - eta/K`.
With `j = (i s) mod K`,

    log2(y_j / (2z)) = i s / K - floor(i s / K) - i eta / K + S_i
                     = j/K + S_i - i eta / K,

and both `S_i` and `i eta / K` lie in `[0, eta]`. As i runs from 0 to
`K - 1`, j runs over all ranks. ∎

**Lemma 7.3 (the available ranks).** Let M be the number of j with
`y_j <= 5z/2`. Then `t_j = 2` for `j >= M`, and

    M / K <= w + eta + 1/K.

*Proof.* A point of toll 1 has `y = x`, which is at most `5z/2` by the
hypothesis of this section. So the ranks of toll 1 are among the first
M. `M >= 1`, and Lemma 7.2 at `j = M - 1` gives
`(M - 1)/K - eta <= log2(y_(M-1) / (2z)) <= w`. ∎

A rank below M is called **available**: it may have toll 1 or 2.

## 8. The first count

Fix a **clock** `k >= 1`. For a starting rank j put

    A_i = i + floor((j + i s) / K)    (0 <= i <= k),

and let `tau_i = t_(r_i)` be the toll met at time i.

**Lemma 8.1 (the endpoint).** With `y_end` the normalized point of rank
`r_k`,

    2^(A_k) y_end = 3^k y_j + sum over i < k of 3^(k-1-i) 2^(A_i) tau_i.

*Proof.* Multiply (7.2) by `2^i` and use induction on k:
`2^k y_(j + k s)` is `3^k y_j` plus the sum of
`3^(k-1-i) 2^(i + q_i) tau_i`. And `y_(j + k s) = 2^(q_k) y_end`. ∎

**Cells.** As j runs over the ranks, the floor `floor((j + i s) / K)`
changes at most once, for each `1 <= i <= k`. The test `r_i < M`, for each
`0 <= i < k`, holds on a cyclic interval of ranks and so changes at most
twice. So the ranks are cut into at most `3k + 1` intervals, the
**cells**, on each of which the k floors and the k tests are constant.
A time i whose test holds on a cell is an **available position** of the
cell. At the other times the toll is 2, by Lemma 7.3.

**Lemma 8.2 (averaging).** Let `beta >= 0` and `gamma >= 0` be reals
such that every cell, with N ranks and b available positions, has
`log2 N <= beta + gamma b`. Then

    log2 K <= log2(3k + 1) + beta + gamma k M / K.

*Proof.* Let the cells have `N_c` ranks and `b_c` available positions.
The logarithm is concave, so the sum of `(N_c / K) log2(K / N_c)` is at
most the logarithm of the number of cells. Hence

    log2 K = sum of (N_c / K) (log2(K / N_c) + log2 N_c)
          <= log2(3k + 1) + beta + gamma * sum of (N_c / K) b_c.

The sum of `N_c b_c` counts the pairs (j, i) with `r_i < M`. For each i
there are M such j, because `j -> r_i` is a bijection. ∎

**Lemma 8.3 (the first count).** Let `k_0 = ceil(log3(2z))` and
`rho = log3(5/4)`. Then:

- (i) `K <= (k_0 + 1) 2^(k_0)`;
- (ii) `K < 2^16 (k_0 + 1) z^rho`, and `K < 2^5 (k_0 + 1) z^rho` if
  `z >= 2^40`.

Here `rho < 13/64`, because `5^64 < 4^64 * 3^13`.

*Proof.* Take the clock `k = k_0`, so `3^k >= 2z`. By Lemma 8.1 the
numbers `A_1, ..., A_k` and the tolls `tau_0, ..., tau_(k-1)` determine
`y_end` modulo `3^k`, because `y_j` is an integer. `y_end` is an integer
in `[2z, 4z)`, an interval of length `2z <= 3^k`. So they determine
`y_end`, hence `r_k`, hence j.

(i) The k floors alone cut the ranks into at most `k + 1` intervals,
and there are `2^k` strings of tolls.

(ii) If `K <= k`, both bounds hold trivially. Let `K > k`. On a cell
with b available positions there are at most `2^b` strings of tolls, so
it has at most `2^b` ranks. By Lemma 8.2 with `beta = 0` and
`gamma = 1`, and Lemma 7.3,

    log2 K <= log2(3k + 1) + k w + k eta + k/K.

Here `2^(k w) = 3^(k rho) < (6z)^rho`, because `3^(k-1) < 2z`, and
`6^rho < 6^(21/100) < 2`. Next, by Lemma 2.1 (iii), by (i) and by
`3^k < 6z`,

    eta < K / (3 z ln 2) < 2 (k + 1) 2^k / (3^k ln 2)
        < 3 (k + 1) (2/3)^k.

The number `3 k (k + 1) (2/3)^k` is largest at `k = 4` and `k = 5`,
where it is below 12; so `k eta < 12`. If `z >= 2^40`, then
`3^k >= 2^41 > 3^25`, so `k >= 26` and `k eta < 1`. So
`K < 4 (k + 1) * 2 * 2^12 * 2 * z^rho`, and with `2^1` in place of
`2^12` when `z >= 2^40`. ∎

## 9. The range of at most 2^8192 odd points

**Proposition 9.1.** `K > 2^8192`.

*Proof.* Suppose `K <= 2^8192`, and write `h = log2 K`.

*Step 1.* By Lemma 2.1 (iii) and Corollary 6.2,
`K / (3z) > Lambda > ln 2 / (8230 K)`, so `z < 2^13 K^2`. Then
`2z < 2^(14 + 2h)`, so `k_0 + 1 < 16 + 2h`. Lemma 8.3 (ii), with
`rho < 21/100`, gives `K < 2^16 (16 + 2h) (2^13 K^2)^(21/100)`, hence

    2^(29 h / 50) < 2^19 (16 + 2h).

This is false at `h = 48` and from there on. So `K < 2^48`.

*Step 2.* By Corollary 6.2 again, `z < 57 K^2 / (3 ln 2) < 32 K^2`.
Suppose `z >= 2^40`. Then `2z < 2^(6 + 2h)`, so `k_0 + 1 < 8 + 2h`, and
Lemma 8.3 (ii) gives `K < 2^5 (8 + 2h) (32 K^2)^(21/100)`, hence

    2^(29 h / 50) < 2^7 (8 + 2h).

This is false at `h = 24` and from there on. So `K < 2^24`, and
`z < 32 * 2^48 = 2^53`. If `z < 2^40`, then `z < 2^53` as well.

*Step 3.* Consider any odd integer `z' >= 3` and the path
`x_0 = z'`, `x_(i+1) = (3 x_i + 1) / 2^(v2(3 x_i + 1))`. Say that it is
**confined for d steps** when `z' <= x_i <= 5z'/2` for `0 <= i <= d`.
Then each of its first d exponents is 1 or 2, because
`3 x_i + 1 <= 15 z'/2 + 1 < 8 z'` and `x_(i+1) >= z'`. For a word of d
exponents in `{1, 2}`, of sum E, the `z'` whose path has these
exponents and is confined for d steps are the integers of one residue
class modulo `2^(E+1)` in an interval, both of which are computed from
the word.

**Certificate.** No odd `z'` with `3 <= z' < 2^53` has a path confined
for 41 steps. The evidence walks the tree of words level by level, and
keeps a word when its set meets `[3, 2^53)`; no word of length 41 is
kept.

But the path of z runs around the cycle for ever, and by the hypothesis
of section 7 it is confined for every d. With `z < 2^53` this is a
contradiction. ∎

## 10. Convexity of the normalized points

By Proposition 9.1, `K > 2^8192`. Write `h = log2 K`, so `h > 8192`.

**Lemma 10.1 (the height).** `K^4 < z < 2^53 K^(31/6)`.

*Proof.* The upper bound is clause (b). Suppose `z <= K^4`. Then
`2z <= 2^(1 + 4h)`, so `k_0 + 1 < 3 + 4h`, and Lemma 8.3 (ii) with
`rho < 13/64` gives `K < 2^16 (3 + 4h) K^(13/16)`, that is
`2^(3h/16) < 2^16 (3 + 4h)`. This is false at `h = 8192` and from there
on. ∎

**Lemma 10.2 (convexity).** `y_(j+2) - 2 y_(j+1) + y_j > 0` for
`0 <= j <= K - 3`. So the gaps `y_(j+1) - y_j` strictly increase.

*Proof.* Put `g_j = 2z * 2^(j/K)`. By Lemma 7.2,
`y_j = g_j exp(eps_j)` with `|eps_j| <= eta ln 2 = Lambda`, and
`Lambda < K / (3z) < 1/2`. Since `exp(u) - 1 < 2u` for `0 < u <= 1/2`
and `g_j < 4z`,

    |y_j - g_j| < 8 z Lambda < 8K/3.

The second difference of the `g_j` is `g_j (2^(1/K) - 1)^2`, which is
at least `2z (ln 2 / K)^2 > z / (2 K^2)`. The second difference of the
errors is at most `4 * 8K/3` in absolute value. And
`z / (2 K^2) > K^2 / 2 > 32 K / 3`. ∎

## 11. Two bounds on equal pair sums

**Lemma 11.1 (convex lists).** Let `a_0 < a_1 < ... < a_(N-1)` be reals
whose gaps `a_(i+1) - a_i` strictly increase. Then the ordered
quadruples of indices with `a_(i_1) + a_(i_2) = a_(i_3) + a_(i_4)`
number at most `64 N^(5/2)`.

*Proof.* For a real u let `rep(u)` be the number of ordered pairs
`(i, j)` with `a_i + a_j = u`. The number of quadruples is the sum of
`rep(u)^2`.

Let `rep(u) >= t`, for a real `t >= 2`. List the pairs of u by
increasing i; then j strictly decreases. Two consecutive entries of
the list, `(i, j)` and `(i + d, j - e)` with `d, e >= 1`, form a
**step** of u; there are `rep(u) - 1` steps. Their d add up to less
than N, so fewer than `t/8` steps have `d > 8N/t`; likewise for e. So
at least `rep(u) - 1 - t/4 >= t/4` steps have `d <= 8N/t` and
`e <= 8N/t`. Call these **short**.

A short step satisfies `a_(i+d) - a_i = a_j - a_(j-e)`. For fixed e,
the difference `a_j - a_(j-e)` strictly increases with j, because the
gaps do. So `(i, d, e)` determines j, and then u. Hence the short steps
of all u together number at most `N (8N/t)^2`, and each u with
`rep(u) >= t` has at least `t/4` of them:

    #{u : rep(u) >= t} <= 256 N^3 / t^3    (t >= 2).

Also `#{u : rep(u) >= t} <= N^2 / t` for `t > 0`, because the `rep(u)`
add up to `N^2`. Now the sum of `rep(u)^2` is the integral over `t > 0`
of `2t #{u : rep(u) >= t}`. Use the second bound for `t <= 16 sqrt(N)`
and the first beyond: each part is at most `32 N^(5/2)`. ∎

**Lemma 11.2 (the cube).** Let `b >= 0` and let `V_1, ..., V_4` be
independent random vectors in `{0, 1}^b` with one common law. Then

    P(V_1 + V_2 = V_3 + V_4) >= (3/8)^b,

where the sums are taken in `Z^b`. Nothing is assumed about how the
coordinates of one vector depend on each other.

*Proof.* Read the vectors in the group `G = (Z/3)^b`. A sum of two
coordinates is 0, 1 or 2, so equality of the two sums in G is equality
in `Z^b`. Let nu be the common law, and for a character chi of G put
`nu^(chi) = sum of nu(u) chi(u)`. The law of `V_1 + V_2` has transform
`nu^(chi)^2`, so by orthogonality

    P(V_1 + V_2 = V_3 + V_4) = 3^(-b) sum over chi of |nu^(chi)|^4.

Each term is a convex function of nu, so the probability is a convex
function `Phi(nu)`. A **flip** replaces `u_i` by `1 - u_i` on a set of
coordinates. A flip of all four vectors does not change whether the two
sums are equal, so `Phi` takes the same value at nu and at each of its
`2^b` flipped copies. The average of those copies is the uniform law.
By convexity, `Phi(uniform) <= Phi(nu)`. Under the uniform law the
coordinates are independent, and for one coordinate the sum of two fair
bits is 0, 1, 2 with probabilities `1/4, 1/2, 1/4`; two such sums agree
with probability `1/16 + 1/4 + 1/16 = 3/8`. ∎

## 12. The second count, and the end of the proof

Take the clock `k = ceil(log3(4z))`, so `3^k >= 4z`, and its cells. Put

    c = (2/3) log2(8/3) = 2 - 2 alpha / 3,    sigma = c log3(5/4).

From `alpha > 19/12`: `c < 17/18`. So
`sigma < (17/18)(13/64) < 24/125`.

**Lemma 12.1.** A cell with N ranks and b available positions has
`log2 N <= 4 + c b`.

*Proof.* The floor `q_k` is constant on the cell, so the ending ranks
`r_k = j + k s - q_k K` are N consecutive integers. The endpoints of
the cell are therefore N consecutive terms of the list
`y_0, ..., y_(K-1)`, and their gaps strictly increase, by Lemma 10.2.

Draw four starting ranks from the cell, independently and uniformly.
Each has its string of tolls at the b available positions; at the other
positions its tolls are 2. The four strings are independent with one
common law on `{1, 2}^b`. By Lemma 11.2, with probability at least
`(3/8)^b` the first two strings have the same sum as the last two. Then
`tau_i^(1) + tau_i^(2) = tau_i^(3) + tau_i^(4)` at every time `i < k`.
The four ranks have the same `A_i`. So by Lemma 8.1,

    2^(A_k) (y_end^(1) + y_end^(2) - y_end^(3) - y_end^(4))
        = 3^k (y^(1) + y^(2) - y^(3) - y^(4)),

where the `y^(.)` are the four starting points, which are integers. So
the two sums of endpoints are congruent modulo `3^k`, because 2 is
invertible modulo `3^k`. Both are integers in `[4z, 8z)`, an interval
of length `4z <= 3^k`. So they are equal.

The map from starting rank to endpoint is injective, so the four
endpoints are independent and uniform on the N endpoints of the cell.
By Lemma 11.1 their two sums are equal with probability at most
`64 N^(5/2) / N^4`. Hence `(3/8)^b <= 64 N^(-3/2)`, that is
`log2 N <= 4 + (2/3) log2(8/3) b`. ∎

This step, like the first paragraph of the proof of Lemma 8.3, uses
that the cycle consists of integers: two sums of rationals with a
common denominator can be congruent modulo `3^k`, lie in the same
interval, and differ.

**Proposition 12.2 (the second count).** `K < 2^9 (k + 1) z^sigma`.

*Proof.* By Lemmas 12.1 and 8.2, with `3k + 1 <= 4 (k + 1)`,

    K <= 64 (k + 1) 2^(c k M / K),

and by Lemma 7.3, `k M / K <= k w + k eta + k/K`. By Lemma 10.1,
`log2 z < 53 + 31h/6`. From `3^(k-1) < 4z`:
`k + 1 < 2 + (2 + log2 z) / alpha < 4 + log2 z < 57 + 6h < K`. So
`k/K < 1`. And `eta < K / (3 z ln 2) < K/z`, so
`k eta < K^2 / z < 1`, by Lemma 10.1. Since `c < 1`,

    2^(c k M / K) < 4 * 2^(c k w) = 4 * 3^(k sigma) < 4 (12 z)^sigma,

and `12^sigma < 12^(24/125) < 2`. ∎

*End of the proof of clause (a).* By Proposition 12.2 and the bounds on
`k + 1` and z just used,

    K < 2^9 (57 + 6h) (2^53 K^(31/6))^(24/125)
      < 2^20 (57 + 6h) K^(124/125),

because `9 + 53 * 24/125 < 20`. That is `2^(h/125) < 2^20 (57 + 6h)`.
It is false at `h = 8192` and from there on. This contradiction shows
that no cycle other than `{1, 2}` has all its odd points at most
`5z/2`. ∎

## 13. What the proof does not give

These remarks are not part of the claim.

**No wider band.** For a band `[z, R z]` with `5/2 <= R < 4`, sections 7 and 8
go through with `log2(R/2)` in place of w, and the second count has the
exponent `c log3(R/2)`. The end of the proof needs that exponent times
`31/6` to be below 1, which holds only for R below about 2.5056. At
`R = 4` every rank is available and no saving is left.

**Both counts are needed.** The first count has the exponent
`log3(5/4)`, and `(31/6) log3(5/4) > 1`. So the first count and clause
(b) do not meet at width `5/2`; the first count serves to bring the
least element above `K^4`, which the convexity needs, and to close the
finite range.

**Integers are needed.** The rational cycle `23/5, 37/5, 29/5` lies in
one octave. A rational cycle of 17 odd points, of denominator 1015513,
has all its points below `5z/2`, a strictly convex normalized list and
ranks that rotate; two of its starting ranks lie in one cell with the
same tolls and have different endpoints. Lemma 8.3 and Lemma 12.1 fail
for it at the passage from a congruence to an equality.

**Other maps.** For `3x - 1` the odd points 5 and 7 form a cycle of
spread `7/5`; there Lambda is negative, and Lemma 2.1 (iii) fails.

**One side only.** Clause (b) bounds `n ln 2 - K ln 3` from below when
it is positive. The proof gives nothing when it is negative: the sign
of `a J_1 - b J_2` is used.

**No exclusion of cycles.** Clause (a) forces one odd point above
`5z/2`. It does not bound the largest odd point from above, and it does
not bound K.
