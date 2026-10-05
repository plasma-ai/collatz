---
name: theory/g0_cycles/L3_cycle_product_identity/_proof
desc: |
  Proof of L3 (cycle product identity) by telescoping the cycle
  traversal, with the positivity chain, Legendre window, and
  negative sign flip.
tags: []
sources: []
created: 2026-07-23T16:35:50Z
updated: 2026-07-24T21:55:27Z
---

# theory/g0_cycles/L3_cycle_product_identity/_proof

***

Conventions as in
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]]: shortcut map
T(x) = x/2 (x even), (3x+1)/2 (x odd) on the nonzero integers; charter
transfer via [[theory/g0_cycles/L1_cycle_bijection/_index|L1]]. Logs are natural
unless subscripted.

**Claim.** Let x_0, ..., x_n = x_0 be a T-cycle traversal of period n with
k odd steps.

- (i) 2^n / 3^k = prod over odd x_j, 0 <= j < n, of (1 + 1/(3 x_j)).
- (ii) If all x_j > 0 and k >= 1, then 2^n > 3^k and, with
  x_min := min_j x_j: 0 < n log 2 - k log 3 <= k log(1 + 1/(3 x_min))
  < k / (3 x_min).
- (iii) 0 < n/k - log_2 3 < 1 / (3 x_min log 2).
- (iv) If moreover 2 k^2 <= 3 x_min log 2 -- in particular whenever
  k^2 <= x_min -- then n/k equals a continued-fraction convergent of
  log_2 3.
- (v) If all x_j <= -1, every factor lies in (0, 1), so 2^n < 3^k.

**Proof of (i).** All x_j are nonzero, so the telescoping product
prod_{j=0}^{n-1} x_{j+1} / x_j = x_n / x_0 = 1 is legitimate. For even
x_j: x_{j+1} / x_j = 1/2. For odd x_j:

    x_{j+1} / x_j = (3 x_j + 1) / (2 x_j) = (3/2) (1 + 1/(3 x_j)).

Multiplying all n factors: 1 = (3^k / 2^n) prod over odd j of
(1 + 1/(3 x_j)). QED

**Proof of (ii).** Each factor 1 + 1/(3 x_j) with x_j >= 1 exceeds 1, so
(i) gives 2^n / 3^k > 1, i.e. 2^n > 3^k, which is the strict positivity of
n log 2 - k log 3. Taking logs of (i) and bounding each of the k factors
by the largest, x_j >= x_min gives
n log 2 - k log 3 <= k log(1 + 1/(3 x_min)); and log(1 + t) < t for t > 0
gives the last inequality. QED

**Proof of (iii).** Divide (ii) by k log 2:
(1 / (k log 2)) * (k / (3 x_min)) = 1 / (3 x_min log 2). QED

**Proof of (iv).** Legendre's criterion (classical; e.g. Khinchin,
*Continued Fractions*, [[../library/khinchin_continued_fractions/theorem_19|Theorem 19]]): if a real alpha and a fraction p/q in
lowest terms satisfy |alpha - p/q| < 1/(2 q^2), then p/q is a convergent
of alpha. Apply it with alpha = log_2 3 and p/q = n/k: by (iii) the
distance is below 1 / (3 x_min log 2) <= 1 / (2 k^2) under the stated
hypothesis 2 k^2 <= 3 x_min log 2. If n/k is not in lowest terms, pass to
the reduced fraction n'/k': the distance is unchanged and k' <= k only
loosens the threshold (1/(2 k'^2) >= 1/(2 k^2)), so the hypothesis still
holds and n'/k' is a convergent; "n/k equals a convergent" is then an
equality of rationals, which is all the statement asserts. The sufficient
condition k^2 <= x_min implies the hypothesis because 3 log 2 = log 8 > 2,
equivalently e^2 < 8 (e^2 = 7.389... -- note the weaker e^2 < 9 would
not suffice). Only the true direction of Legendre is used: small error
forces a convergent. The converse is false -- the convergent 1/1 of
log_2 3 has |log_2 3 - 1| = 0.584... > 1/2 = 1/(2 * 1^2) -- and nothing
here relies on it. QED

**Proof of (v).** For x <= -1, 3x <= -3, so 1 + 1/(3x) lies in [2/3, 1) --
each factor is in (0, 1), making the product < 1, i.e. 2^n < 3^k. The
known negative cycles instantiate this exactly: the fixed point -1 has
2^1 < 3^1; the cycle {-5, -7, -10} has 2^3 = 8 < 9 = 3^2; the eleven-element
cycle through -17 (seven odd elements) has 2^11 = 2048 < 2187 = 3^7. QED

## Remarks

1. (ii) can be stated without logs: 3^k < 2^n <= 3^k (1 + 1/(3 x_min))^k.
   This exact multiplicative form is what the machine evidence checks, and
   the log form follows by monotonicity; only the final bound
   log(1 + t) < t is genuinely analytic.
2. The identity (i) and the cycle equation of
   [[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] are two
   packagings of the same traversal data: (i) is the multiplicative
   telescoping, L2 the additive expansion. Each is occasionally the more
   convenient interface; nothing here depends on choosing one.
