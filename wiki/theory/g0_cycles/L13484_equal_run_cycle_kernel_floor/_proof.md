---
name: theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof
desc: |
  Proof of the kernel floor: the 2-adic seed identity for a circuit
  start, the integer attached to a kernel vector, its size and its
  valuation, the no-carry step, the rigidity of the periodic series, and
  a pigeonhole bound for a short kernel vector.
tags: []
sources: []
created: 2026-11-29T07:02:49Z
updated: 2026-11-29T08:16:58Z
---

# theory/g0_cycles/L13484_equal_run_cycle_kernel_floor/_proof

***

This is the author-recorded proof of [the claim](_index.md). It uses no
other claim and no published result. `v2` is the 2-adic valuation with
`v2(2) = 1`, and `Q_2` is the field of 2-adic numbers.

## 1. Conventions and the circuit recurrence

`T(x) = x/2` for even x and `T(x) = (3x+1)/2` for odd x. Fix `k >= 2`,

    lam = floor(k log2 3),    l = lam - k,    eps = k log2 3 - lam,

so `0 < eps < 1`, `3^k = 2^(lam + eps)`, `l >= 1`, and put
`c = 3^k - 2^k`, an odd positive integer.

An odd `x = 2^t a - 1` with a odd and `t >= 1` has
`T^s(x) = 3^s 2^(t-s) a - 1` for `0 <= s <= t`, odd for `s < t` and even
for `s = t`. So a circuit start `x_i`, which begins exactly k odd steps,
is `x_i = 2^k a_i - 1` with `a_i` odd, and after those steps the value
is `3^k a_i - 1`. Number the circuit starts of one least period
`x_0, ..., x_(m-1)` from the chosen `x_0`, indices modulo m, and let the
gap after `x_i` have `l + zeta_i` even steps. Then
`2^(l + zeta_i) x_(i+1) = 3^k a_i - 1`, and since
`3^k a_i = 3^k (x_i + 1) / 2^k` and `k + l = lam`:

    (R)    2^(lam + zeta_i) x_(i+1) = 3^k x_i + c.

The least element of the cycle is a circuit start: it is odd, since
`T(x) = x/2 < x` for even x, and its predecessor is even, since
`T(y) > y` for odd y. So claim (ii) follows from claim (i) applied with
`x_0 = x_min`.

Put `z_j = zeta_0 + ... + zeta_(j-1)`. The sequence `z_j` is
nondecreasing, `z_(j+1) - z_j` is 0 or 1, and `z_(j+m) = z_j + m1`.

## 2. The seed identity

Put `Y_0 = 2^lam / 3^k` and `F(Y) = sum_{j>=0} 2^(z_j) Y^j`, a power
series with integer coefficients.

Rewrite (R) as `x_i = -c / 3^k + 2^(zeta_i) Y_0 x_(i+1)`. By induction
on N,

    x_0 = -(c / 3^k) sum_{j<N} 2^(z_j) Y_0^j + 2^(z_N) Y_0^N x_N.

In `Q_2`, `v2(Y_0) = lam >= 3`, the `x_N` take finitely many integer
values, and so the last term tends to 0 and the series converges:

    (S)    x_0 = -(c / 3^k) F(Y_0)    in Q_2.

## 3. The integer attached to a kernel vector

Let `r >= 1` and let `q` be in `Lam_r`. Write `Q(Y) = sum_{i=0}^{2r} q_i
Y^i`. The coefficient of `Y^n` in the product `Q F` is

    sum_{i=0}^{min(n, 2r)} q_i 2^(z_(n-i)).

By the definition of `Lam_r` it vanishes for `n = 2r+1, ..., 3r`. Let
`P(Y) = sum_{n=0}^{2r} p_n Y^n` be the part of `Q F` of degree at most
`2r`; it has integer coefficients. Then

    Q F - P = Y^(3r+1) G(Y),    G(Y) = sum_{n>=0} g_n Y^n,
    g_n = sum_{i=0}^{2r} q_i 2^(z_(3r+1+n-i)).

Since `i <= 2r`, every exponent `z_(3r+1+n-i)` is at least `z_(n+r+1)`.
So `g_n = 2^(z_(n+r+1)) gamma_n(q)` with `gamma_n(q)` the integer of the
statement. Each exponent `z_(3r+1+n-i) - z_(n+r+1)` counts long gaps
among at most `2r` consecutive circuits, so it is at most `2r`, and

    (G)    |gamma_n(q)| <= |q|_1 2^(2r),    Gamma(q) <= |q|_1 4^r.

Define

    I_0 = 3^(2rk) (3^k x_0 Q(Y_0) + c P(Y_0)).

*It is an integer.* Q and P have degree at most `2r` and integer
coefficients, and `Y_0 = 2^lam / 3^k`, so `3^(2rk) Q(Y_0)` and
`3^(2rk) P(Y_0)` are integers.

*Its 2-adic form.* By (S), in `Q_2`,
`3^k x_0 Q(Y_0) = -c Q(Y_0) F(Y_0) = -c (P(Y_0) + Y_0^(3r+1) G(Y_0))`.
So

    (V)    I_0 = -c 3^(2rk) Y_0^(3r+1) G(Y_0)    in Q_2.

## 4. Size

`Y_0 = 2^(-eps)` lies strictly between 0 and 1 as a real number. So
`|Q(Y_0)| <= |q|_1`. For `n <= 2r`,
`|p_n| = |sum_{i<=n} q_i 2^(z_(n-i))| <= |q|_1 2^(z_(2r))`, so
`|P(Y_0)| <= (2r+1) |q|_1 2^(z_(2r))`. With `0 < c < 3^k` and
`q != 0`:

    (A)    |I_0| < 3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))).

## 5. Valuation and the no-carry step

The n-th term of `G(Y_0)` is `2^(z_(n+r+1)) gamma_n(q) Y_0^n`. When
`gamma_n(q) != 0` its valuation is

    lam n + z_(n+r+1) + v2(gamma_n(q)) >= lam n + z_(n+r+1) >= z_(r+1).

*Valuation floor.* Every term has valuation at least `z_(r+1)`. By (V),
with c and 3 odd: if `I_0 != 0` then

    (F)    v2(I_0) >= lam (3r+1) + z_(r+1).

*No carry.* Suppose `Gamma(q) < 2^lam` and some `gamma_n(q)` is not
zero. Let n be the first such index. Then `v2(gamma_n(q)) <= lam - 1`,
so the n-th term has valuation at most
`lam n + z_(n+r+1) + lam - 1`. Every later term, of index `n' > n`, has
valuation at least `lam n' + z_(n'+r+1) >= lam (n+1) + z_(n+r+1)`,
which is strictly larger. A convergent 2-adic sum whose first nonzero
term has strictly the least valuation is not zero. So:

    (N)    if Gamma(q) < 2^lam and G(Y_0) = 0, then gamma_n(q) = 0
           for every n >= 0.

## 6. Rigidity

Suppose `q != 0` and `gamma_n(q) = 0` for every n. Then `G = 0`, so
`Q F = P` as power series, with `Q != 0` of degree at most `2r`.

*F is rational with a known denominator.* From `z_(j+m) = z_j + m1`,
`F(Y) = A(Y) + 2^(m1) Y^m F(Y)` with
`A(Y) = sum_{j<m} 2^(z_j) Y^j`. So

    F = A / (1 - 2^(m1) Y^m).

Write `F = U / D` in lowest terms over the rationals, with D dividing
`1 - 2^(m1) Y^m`. F has infinitely many nonzero coefficients, so it is
not a polynomial and `deg D >= 1`.

*Every irreducible factor of the denominator is long.* A root of
`1 - 2^(m1) Y^m` in an algebraic closure of `Q_2` satisfies
`Y^m = 2^(-m1)`, so its valuation is `-m1 / m`. Let E be a monic
irreducible factor of `1 - 2^(m1) Y^m` over `Q_2`, of degree d. Its
roots are conjugate over `Q_2`, so they all have valuation `-m1 / m`,
and their product is, up to sign, the constant term of E, an element of
`Q_2`. So `d m1 / m` is an integer, and `m / gcd(m, m1)` divides d.
(For `m1 = 0` this says only `d >= 1`, in agreement with the reading
`gcd(m, 0) = m`.) D is a product of such factors, and `deg D >= 1`, so

    deg D >= m / gcd(m, m1).

*Conclusion.* From `Q U = P D` and `gcd(U, D) = 1`, D divides Q. So
`m / gcd(m, m1) <= deg D <= deg Q <= 2r`:

    (Rg)   if q != 0 and gamma_n(q) = 0 for every n, then
           2r >= m / gcd(m, m1).

## 7. Proof of claim (i)

Let `q` in `Lam_r` be nonzero with `Gamma(q) < 2^lam`, and let
`2r < m / gcd(m, m1)`. By (Rg) some `gamma_n(q)` is not zero. By (N),
`G(Y_0) != 0`. By (V), `I_0 != 0`. A nonzero integer is at least the
power of two that divides it, so by (F) and (A):

    2^(lam (3r+1) + z_(r+1)) <= |I_0|
        < 3^((2r+1)k) |q|_1 (x_0 + (2r+1) 2^(z_(2r))).   ∎

## 8. A short kernel vector

**Lemma (pigeonhole).** Let `0 < R < N` and let a system of R linear
equations in N unknowns have integer coefficients of absolute value at
most `B >= 1`. Then it has an integer solution, not zero, with every
coordinate of absolute value at most `(N B)^(R / (N - R))`.

*Proof.* Let H be the integer part of `(N B)^(R / (N - R))`, so
`(H + 1)^(N - R) > (N B)^R`. There are `(H + 1)^N` integer vectors with
coordinates in `[0, H]`. Each equation maps such a vector to an integer
in an interval of length at most `N B H`, which holds at most
`N B H + 1` integers. So the system takes at most `(N B H + 1)^R`
values on them, and

    (H + 1)^N = (H + 1)^(N - R) (H + 1)^R > (N B)^R (H + 1)^R
              >= (N B H + 1)^R.

Two distinct vectors have the same value. Their difference is a
solution, not zero, with coordinates in `[-H, H]`. ∎

**Application.** The equation of `Lam_r` with index n, for
`2r+1 <= n <= 3r`, has coefficients `2^(z_(n-i))`, `0 <= i <= 2r`.
Divide it by `2^(z_(n-2r))`. The coefficients become
`2^(z_(n-i) - z_(n-2r))`, integers between 1 and `2^(2r)`. This is a
system of `R = r` equations in `N = 2r+1` unknowns with `B = 4^r`, and
`R / (N - R) = r / (r+1) < 1`. The lemma gives a nonzero `q` in `Lam_r`
with every `|q_i| < (2r+1) 4^r`, so

    (K)    |q|_1 < (2r+1)^2 4^r,    Gamma(q) < (2r+1)^2 16^r    by (G).

## 9. Proof of claim (ii)

Let `(2r+1)^2 16^r <= 2^lam` and `2r < m / gcd(m, m1)`. Take the `q` of
(K). Then `Gamma(q) < 2^lam`, and claim (i) holds for it with
`x_0 = x_min`. Take logarithms, using `3^k = 2^(lam + eps)`,
`z_(r+1) >= 0`, `z_(2r) <= 2r` and (K):

    log2(x_min + (2r+1) 4^r)
        > lam (3r+1) + z_(r+1) - (2r+1)(lam + eps) - log2 |q|_1
        > lam r - (2r+1) eps - 2 log2(2r+1) - 2r
        = (lam - 2 - 2 eps) r - eps - 2 log2(2r+1).   ∎

*Size.* `(2r+1)^2 16^r <= 2^lam` holds when
`4r + 2 log2(2r+1) <= lam`, so for r up to `lam/4 - O(log lam)`, and
then the right side is `lam^2 / 4 - O(lam log lam)`. Claim (ii) also
requires `2r < m / gcd(m, m1)`, so its right side is below
`lam m / (2 gcd(m, m1))`, and only cycles with `m / gcd(m, m1) > 2r`
for such r reach this size.

## 10. Where the argument stops, and what it uses

*The condition `Gamma(q) < 2^lam`.* Let `q` be in `Lam_r` with no
condition on `Gamma(q)`. By (V), `I_0 = 0` exactly when `G(Y_0) = 0`.
Put `t_0 = 0` and

    t_(N+1) = (3^k t_N + gamma_N(q)) / 2^(lam + zeta_(N+r+1)).

By induction, for `N >= 1`,
`3^(k(N-1)) sum_{n<N} g_n Y_0^n = 2^(lam N + z_(N+r+1)) t_N`. The left
side is an integer and the terms of index at least N have valuation at
least `lam N + z_(N+r+1)`. So `G(Y_0) = 0` forces every `t_N` to be an
integer, and conversely an integral sequence `t_N` makes the partial
sums tend to 0 in `Q_2`. When `Gamma(q) < 2^lam` the only integral
sequence is `t = 0` with every `gamma_N(q) = 0`. For larger `Gamma(q)`
the proof would have to exclude an integer orbit of the maps
`t -> (3^k t + gamma) / 2^(lam + zeta)` along the cycle's own gap word,
with bounded digits `gamma`. Nothing here does that, and the claim does
not assert it.

*What is used.* Integrality enters once: `x_0` is an integer, so `I_0`
is an integer, and a nonzero integer is at least the power of two
dividing it. Periodicity enters once, in the rigidity step. The sign of
the cycle is used in the size bound and in the step of Section 1 that
makes the least element a circuit start.

*The maps `3x + d`.* For `x -> (3x + d)/2` on odd x, with d odd and
positive, the same steps give
`2^(lam + zeta_i) x_(i+1) = 3^k x_i + d c` for the circuit starts
`x_i = 2^k a_i - d`, the seed identity `x_0 = -(d c / 3^k) F(Y_0)`, the
integer `I_0 = 3^(2rk) (3^k x_0 Q(Y_0) + d c P(Y_0))`, the same
valuation floor and no-carry step, and claim (i) in the form

    3^((2r+1)k) |q|_1 (x_0 + d (2r+1) 2^(z_(2r)))
        > 2^(lam (3r+1) + z_(r+1)).

Integer cycles of these maps with the same circuit structure exist. On
sampled cycles of them the evidence checks the seed identity in its
closed rational form, the integrality of `I_0` and of the `gamma_n`,
the bounds (G) and (A), the valuation floor (F), the no-carry step (N)
and the rigidity step (Rg), and that some kernel vector found by
lattice reduction meets the bound of Section 8. It does not check the
2-adic convergence of Section 2, the step of Section 1 that makes the
least element a circuit start, or the pigeonhole lemma itself. It also
checks this form of claims (i) and (ii), but on the cycles checked the
term with the factor d alone makes each inequality hold, so those two
checks cannot detect an error in the steps they rest on.
