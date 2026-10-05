---
name: theory/wall/foundations/L289_exact_mahler_data/_proof
desc: |
  Proof of L289 (exact Mahler data): (1) via the continuous
  extension of u^x and u = -1; (2) from (1) by the multiplication
  rule for x binom(x,k); (3) by summing the finite-difference
  formula into a rational generating function, then strong
  induction through Kummer's theorem for the valuation bound; (4)
  by exchanging the finite-difference sum with the Mahler series
  and reading the band off binom(C(j), m) = 0 for m > C(j).
tags: []
sources: []
created: 2026-07-23T21:30:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/foundations/L289_exact_mahler_data/_proof

[[theory/wall/foundations/L289_exact_mahler_data/_index|..]]

***

Notation as on the claim page: c_k(f) = (Delta^k f)(0) =
sum_{j<=k} (-1)^(k-j) binom(k,j) f(j) are the Mahler coefficients;
pi_1 = 1_{1+2Z_2}; C is the charter map on Z_2. Cited: Mahler's
theorem, Kummer's theorem.

**(1) Parity indicator.** For u in 1 + 2Z_2 the series u^x :=
sum_k binom(x,k) (u-1)^k converges uniformly on Z_2 (the k-th term
has 2-adic size <= |u-1|^k <= 2^(-k)) and defines the unique
continuous extension of the integer power function: for x a
nonnegative integer the sum is finite and equals u^x by the binomial
theorem, and Z>=0 is dense in Z_2. Take u = -1. On integers (-1)^x
is 1 for even x and -1 for odd x, so by density and continuity
(-1)^x = 1 on 2Z_2 and -1 on 1 + 2Z_2. Hence

    pi_1(x) = (1 - (-1)^x) / 2,

and reading coefficients off (-1)^x = sum_k (-2)^k binom(x,k):
c_0(pi_1) = 0 and c_k(pi_1) = -(-2)^k / 2 = (-1)^(k-1) 2^(k-1) for
k >= 1. The valuation is exact, v_2(c_k) = k - 1 on the nose, since
|c_k| is a pure power of 2: slope exactly 1. (Equivalently, directly
from the finite-difference formula: c_k(pi_1) = (-1)^k sum_{odd j
<= k} binom(k,j) (-1)^j = (-1)^(k-1) 2^(k-1), using sum_{odd j}
binom(k,j) = 2^(k-1).) QED (1).

**(2) The C-step.** Pointwise identity: on 2Z_2, pi_1 = 0 and the
display reads C(x) = x/2; on 1 + 2Z_2, pi_1 = 1 and x/2 + 5x/2 + 1 =
3x + 1. For the coefficients, use the multiplication rule

    x binom(x,k) = (k+1) binom(x,k+1) + k binom(x,k)

(rearranged from (k+1) binom(x,k+1) = (x-k) binom(x,k)). Write
pi_1 = sum_{m>=1} a_m binom(x,m) with a_m = (-1)^(m-1) 2^(m-1). By
the rule, the coefficient of binom(x,k) in x pi_1(x) is
k (a_{k-1} + a_k) (with a_0 = 0): for k = 1 it is 1 * a_1 = 1; for
k >= 2,

    a_{k-1} + a_k = (-1)^k 2^(k-2) + (-1)^(k-1) 2^(k-1)
                  = (-1)^(k-1) 2^(k-2),

so the coefficient is (-1)^(k-1) k 2^(k-2). Now C = x/2 +
(5/2) x pi_1 + pi_1 gives c_0(C) = 0,

    c_1(C) = 1/2 + (5/2) + 1 = 4,
    c_k(C) = (5/2)(-1)^(k-1) k 2^(k-2) + (-1)^(k-1) 2^(k-1)
           = (-1)^(k-1) 2^(k-3) (5k + 4)   (k >= 2).

The valuation statement v_2(c_k) = k - 3 + v_2(5k+4) is immediate;
for odd k, 5k + 4 is odd, so v_2(c_k) = k - 3 infinitely often and
the decay slope is exactly 1. QED (2).

**(3) Cylinder indicators.**

*Integrality.* c_k(f) is an integer linear combination of the values
f(j) in {0, 1}.

*Generating function.* For any bounded integer-valued f, sum the
finite-difference formula against T^k -- an identity of formal power
series, each coefficient a finite sum:

    sum_k c_k(f) T^k = sum_j f(j) sum_{k>=j} (-1)^(k-j) binom(k,j) T^k
                     = sum_j f(j) T^j / (1+T)^(j+1),

using sum_{i>=0} binom(i+j, j) (-T)^i = (1+T)^(-(j+1)). For
f = 1_{j == r mod 2^m}, substitute z := T/(1+T); the right side
becomes (1+T)^(-1) z^r / (1 - z^(2^m)), and clearing powers of
(1+T) gives

    T^r (1+T)^(2^m - r - 1) / ( (1+T)^(2^m) - T^(2^m) ).

The denominator D(T) = (1+T)^(2^m) - T^(2^m) has degree 2^m - 1 and
D(0) = 1, and the numerator has degree 2^m - 1 as well, so for
k >= 2^m the coefficients satisfy the integer linear recurrence

    c_k = - sum_{i=1}^{2^m - 1} binom(2^m, i) c_{k-i}.        (*)

*Valuation bound.* Write M = 2^m, s = 1/2^(m-1), and phi(k) :=
ceil((k - M + 1) s) (phi(k) <= 0 for k <= M - 1). Claim:
v_2(c_k) >= phi(k) whenever c_k != 0, by strong induction on k. For
k <= M - 1 the bound is <= 0 and c_k is an integer. For k >= M, (*)
and Kummer's theorem v_2(binom(2^m, i)) = m - v_2(i) for 0 < i < 2^m
give

    v_2(c_k) >= min_{1<=i<=M-1} [ (m - v_2(i)) + phi(k - i) ].

Since phi(k) - phi(k - i) <= ceil(i s) (subadditivity of the
ceiling), it suffices that m - v_2(i) >= ceil(i s) for 1 <= i <=
M - 1. Here i s < 2 always, so ceil(i s) is 1 for i <= 2^(m-1) and
2 for i > 2^(m-1). If i <= 2^(m-1): v_2(i) <= m - 1, so
m - v_2(i) >= 1. If 2^(m-1) < i < 2^m: i is not a power of 2 (the
only power of 2 in that range would be 2^m itself), so its odd part
is >= 3 and 2^(v_2(i)) <= i/3 < 2^m / 3, giving v_2(i) <= m - 2 and
m - v_2(i) >= 2. The induction closes.

*Sharpness (attested, not load-bearing).* The nonzero roots of D:
D(t) = 0 iff ((1+t)/t)^(2^m) = 1 iff 1 + 1/t = zeta with
zeta^(2^m) = 1, zeta != 1, i.e. t = 1/(zeta - 1) -- exactly 2^m - 1
simple roots. For zeta of exact order 2^j (1 <= j <= m) the standard
ramification computation in Q_2(zeta) gives v_2(zeta - 1) =
1/2^(j-1), so partial fractions write c_k as a sum of terms
gamma_zeta (zeta - 1)^k whose slowest-decaying contribution has
slope v_2(zeta - 1) = 1/2^(m-1) (from j = m). For m = 1 statement
(1) already exhibits slope exactly 1; for m <= 4 the machine
evidence checks, with exact valuations, that the ceiling bound is
attained with equality at >= 140 of the first 200 coefficients of
the r = 0 cylinder -- the slope is not better than 1/2^(m-1) on that
range. Nothing downstream consumes sharpness; the proved content is
the lower bound. QED (3).

**(4) The composition operator.**

*Formula.* c_k(Uf) = sum_j (-1)^(k-j) binom(k,j) f(C(j)) by the
finite-difference formula. Expand f(C(j)) = sum_m c_m(f)
binom(C(j), m): the series converges since c_m(f) -> 0 and
|binom(C(j), m)|_2 <= 1, and exchanging the two sums is legitimate
because for fixed k the outer sum is finite and the inner series
converge uniformly in j (every term is 2-adically <= |c_m(f)|).
This yields c_k(Uf) = sum_m U_{k,m} c_m(f) with U_{k,m} as
displayed; the second expression for U_{k,m} -- the Mahler
coefficient of x |-> binom(C(x), m) -- is the finite-difference
formula read backwards.

*(4a) Band.* binom(C(j), m) = 0 whenever m > C(j) (for j >= 0, C(j)
is a nonnegative integer, and binom(n, m) = 0 for integers
0 <= n < m). For 0 <= j <= k: C(j) <= 3j + 1 <= 3k + 1. Hence every
term of U_{k,m} vanishes when m > 3k + 1.

*(4b) Iterates.* Induction on n through the window map K -> 3K + 1:
g^n(K) = 3^n K + (3^n - 1)/2 by the geometric sum.

*(4c) Columns.* x |-> binom(C(x), m) is a composition of continuous
functions Z_2 -> Z_2 (binomial polynomials are continuous;
C is continuous), so its Mahler coefficients tend to 0 by Mahler's
theorem -- and those coefficients are exactly the column entries
U_{k,m}, k >= 0.

*(4d) Two-branch bookkeeping.* The identity f o C =
(1 - pi_1)(f o h) + pi_1 (f o g) holds pointwise on Z_2 by the
branch definition, with h(x) = x/2 a well-defined continuous map
into (1/2) Z_2 and g(x) = 3x + 1. The two transforms: from
(1+T)^(2y) = (1 + (2T + T^2))^y, extract the coefficient of T^m:
binom(2y, m) = sum_j binom(y, j) [T^m](2T + T^2)^j and
[T^m](2T + T^2)^j = [T^(m-j)](2 + T)^j = binom(j, m-j) 2^(2j-m),
nonzero only for ceil(m/2) <= j <= m. Similarly (1+T)^(3y+1) =
(1+T) (1 + (3T + 3T^2 + T^3))^y with [T^n](3T + 3T^2 + T^3)^j =
[T^(n-j)](3 + 3T + T^2)^j = t_j(n - j); the factor (1+T)
contributes the two shifts t_j(m-j) + t_j(m-1-j). Both sums are
finite, with the ranges forced by the vanishing of the extracted
coefficients. The index bookkeeping matches the band: halving
COMPRESSES the index (j runs to ~m/2), the odd branch STRETCHES it
(j runs down to ~m/3, i.e. inverted, one C-step needs source index
up to ~3k), which is (4a) again. QED (4).
