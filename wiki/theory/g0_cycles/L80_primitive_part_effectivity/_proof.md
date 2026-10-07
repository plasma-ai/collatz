---
name: theory/g0_cycles/L80_primitive_part_effectivity/_proof
desc: |
  Proof of L80 (ray primitive-part effectivity): the cyclotomic
  factorization with a Mobius-inverted LTE valuation computation
  forcing at most one intrinsic prime = P(g) at first power; the
  log-product majorization giving Phi_g >= X^(phi-c)(X-Y)^c and the
  theta-form; certified least-denominator computation of the exact
  window constants q0/q1 at 2^68 and 2^71; and the summed coverage
  template composed with L79 and the apparition progression of L76.
tags: []
sources: []
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T20:04:04Z
---

# theory/g0_cycles/L80_primitive_part_effectivity/_proof

[[theory/g0_cycles/L80_primitive_part_effectivity/_index|..]]

***

Throughout, X > Y >= 1 are coprime integers with XY even, g >= 2,
D(m) := X^m - Y^m, r := Y/X in (0, 1), and the notation of the
claim statement (e_p, Phi*_g, Phi_d(X, Y), P, phi, omega, mu,
c(g) = 2^(omega(g)-1)) is in force. D(m) is odd for every m >= 1,
since exactly one of X, Y is even. The lifting-the-exponent
identity used below is the one recapped on
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]]: for an odd prime
p with p | D(e), e = e_p, and v_e := v_p(D(e)) >= 1, one has
v_p(D(m)) = v_e + v_p(m/e) when e | m, and v_p(D(m)) = 0 when
e does not divide m.

## Clause (i): cyclotomic structure

**Factorization.** x^g - y^g = prod_{d | g} Phi_d(x, y) is the
classical cyclotomic factorization in Z[x, y]; specializing at
(X, Y) gives D(g) = prod_{d | g} Phi_d(X, Y), and Mobius inversion
of the divisor-indexed product (mu * 1 = epsilon) gives
Phi_g(X, Y) = prod_{d | g} D(g/d)^(mu(d)). Both are exact integer
identities; each Phi_d(X, Y) is a positive integer since
Phi_d(t) > 0 for real t = X/Y > 1.

**Classification of the primes of Phi_g.** Let p | Phi_g(X, Y).
Then p | D(g), which is odd, so p is odd; and p | X^g - Y^g with
gcd(X, Y) = 1 forces p prime to XY (a common divisor of p and X
would divide Y^g, hence Y). Let e := e_p, so e | g (p | D(g)), and
write F(m) := v_p(D(m)). By the factorization,
v_p(Phi_g) = sum_{d | g} mu(d) F(g/d), and only squarefree d
contribute. Write g = e h. The divisors d of g for which
e | g/d (equivalently F(g/d) != 0) are, among squarefree d,
exactly the divisors of rad(h): for a prime q | d with
q^a || e and q^b || h, the requirement q^a | q^(a+b-1) is b >= 1,
i.e. q | h. Hence, by LTE,

v_p(Phi_g) = sum_{d | rad(h)} mu(d) (v_e + v_p(h/d))
= v_e [h = 1] + sum_{d | rad(h)} mu(d) v_p(h/d).

Three cases:

- **h = 1** (e = g): v_p(Phi_g) = v_e -- the ray-primitive case.
- **h has a prime factor q != p:** pair each d | rad(h) with dq
  (an involution on the divisors of rad(h) splitting them into
  d with q not dividing d and their q-multiples); mu flips sign
  across the pair while v_p(h/d) = v_p(h/(dq)) (dividing by
  q != p does not change the p-adic valuation), so the sum
  vanishes; and the first term vanishes since h > 1. Hence
  v_p(Phi_g) = 0: no such p divides Phi_g at all. Consequently
  any p | Phi_g with e < g has h = g/e = p^j for some j >= 1.
- **h = p^j, j >= 1** (the intrinsic case): rad(h) = p, and the
  sum is v_p(p^j) - v_p(p^(j-1)) = 1, the first term 0:
  v_p(Phi_g) = 1.

**The intrinsic prime is P(g), and it is unique.** If g = e p^j
with j >= 1, then any prime q | g with q != p divides e (it cannot
divide p^j), and e is the multiplicative order of X Y^(-1) in
F_p^x, so e | p - 1 and q <= e < p: every other prime factor of g
is smaller than p, i.e. p = P(g). If two intrinsic primes existed
for the same g, each would be the largest prime factor of g --
impossible. Dividing Phi_g by the single intrinsic prime (first
power) gives Phi*_g >= Phi_g(X, Y)/P(g). This proves (i). ∎

**Remark (existence without Zsygmondy).** For g = 2 with XY even:
X + Y is odd, so it has an odd prime factor q, and q has rank
exactly 2 (q | X + Y | D(2); if also q | X - Y then q | 2X and
q | 2Y, contradicting gcd(q, 2XY) = 1) -- so Phi*_2 > 1
unconditionally here. The classical Zsygmondy exceptions require
2 | X + Y or Y = 1, while on window rays X + Y is odd and
min(X, Y) >= 3, so they do not occur in this family; for g >= 3,
clause (ii) makes existence quantitative wherever it is nonvacuous.
Zsygmondy's theorem is not invoked anywhere in this proof;
[[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] cites it for its own
per-ray existence statement, and the two routes are independent.

## Clause (ii): effective lower bound

**phi(g) >= c(g), equality iff g in {2, 6}.** Write
phi(g)/c(g) = phi(g)/2^(omega(g)-1)
= 2 prod_{p | g} [(p - 1) p^(a_p - 1)/2] over the prime powers
p^(a_p) || g. Each factor (p - 1) p^(a-1)/2 is: 1/2 exactly at
(p, a) = (2, 1); 1 exactly at (p, a) in {(3, 1), (2, 2)};
and >= 2 otherwise (p = 2, a >= 3 gives 2^(a-2) >= 2; p = 3,
a >= 2 gives 3^(a-1) >= 3; p >= 5 gives >= (p - 1)/2 >= 2). A
product <= 1 therefore requires the 1/2 factor (so 2 || g) and no
factor > 1: g in {2, 2*3} = {2, 6}, where the product is exactly
1/2 and phi = c. Everywhere else phi(g) > c(g).

**The integer inequality.** By (i),
ln Phi_g = sum_{d | rad(g)} mu(d) ln D(g/d)
= phi(g) ln X + sum_{d | rad(g)} mu(d) ln(1 - r^(g/d)),
using sum_{d | g} mu(d) (g/d) = phi(g) (only squarefree d
contribute to either sum). Every term ln(1 - r^m) is negative, and
since 0 < r^m <= r < 1: |ln(1 - r^m)| <= |ln(1 - r)|
= ln X - ln(X - Y). The negative contribution comes only from the
mu(d) = +1 terms, of which there are exactly half of the 2^omega(g)
squarefree divisors, i.e. c(g) = 2^(omega(g)-1) of them (g >= 2).
Hence ln Phi_g >= phi(g) ln X - c(g) (ln X - ln(X - Y)), and
exponentiating (both sides positive, phi - c >= 0 by the
enumeration above):

Phi_g(X, Y) >= X^(phi(g) - c(g)) (X - Y)^(c(g)).

Dividing by the intrinsic prime, which is <= P(g) and enters at
first power by (i), gives
Phi*_g >= X^(phi(g) - c(g)) (X - Y)^(c(g)) / P(g).

**theta-form.** With beta0 := ln(X - Y)/ln X and D(g) < X^g:
ln Phi*_g >= (phi - c) ln X + c beta0 ln X - ln P(g)
= ln X [phi(g) - c(g)(1 - beta0) - ln P(g)/ln X]
>= theta(g) g ln X > theta(g) ln D(g) for every positive rational
theta(g) below the bracketed quantity divided by g. For
theta(g) <= 0 the conclusion holds directly: when theta(g) < 0,
Phi*_g >= 1 > D(g)^(theta(g)); at theta(g) = 0, strictness comes
from the mu(d) = -1 terms dropped in the integer inequality — each
contributes -ln(1 - r^(g/d)) > 0 for Y >= 1, so
Phi_g > X^(phi - c) (X - Y)^(c) strictly, and dividing by the
intrinsic prime, Phi*_g > X^(bracketed quantity) >= 1 = D(g)^0
since admissibility of theta(g) = 0 puts the bracket at >= 0 (at
the in-hypothesis boundary instance (X, Y, g) = (2, 1, 4) the
bracket is exactly 0 and indeed Phi*_4(2, 1) = 5 > 1). So
Phi*_g > D(g)^(theta(g)) for every admissible theta(g).

**Congruence content.** Every prime p of Phi*_g has e_p = g
exactly (by definition of Phi*_g), and e_p is the order of
X Y^(-1) in F_p^x, so g | p - 1
([[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]'s
order-divisibility link): p == 1 (mod g), with apparition exactly
g. At least a theta(g) fraction of ln D(g) is therefore carried by
such primes. This proves (ii). ∎

**Remark (regimes; what the constants depend on).** The bound is
nonvacuous iff phi(g) - c(g)(1 - beta0) > ln P(g)/ln X. Two honest
regimes: universal (no input beyond D(1) >= 1, i.e. beta0 >= 0):
theta(g) = [phi(g) - c(g)]/g - ln P(g)/(g ln X), nonvacuous at
window-scale X for every g >= 3 except g = 6 (where phi = c); at
small X the boundary is attained — theta is exactly 0 at
(X, g) = (2, 4) and at (X, Y, g) = (3, 2, 3), by exact power
comparison. Per-ray sharpened: a
certificate for beta0 upgrades every g uniformly, since
c(g) <= g/2 (2^omega(g) is at most the squarefree part of g):
theta(g) >= phi(g)/g - (1 - beta0)/2 - ln P(g)/(g ln X); on rays
with beta0 near 1 even g = 2, 6 become nonvacuous.

**Instantiation at the first real direction** (floor B = 2^68;
see (iii)): (nhat0, khat0) = (114 208 327 604, 72 057 431 991).
Certified by exact dyadic-bracket sandwiches (evidence, V3):
beta0 in [0.999999999667, 0.999999999677] (endpoints rounded
outward; the lower bound is the load-bearing side), and for g <= 24,
ln P(g)/ln X <= ln 24/(nhat0 ln 2) < 4.1*10^(-11) (rational
majorant ln 24 = 3 ln 2 + ln 3 < 3181/1000 over
nhat0 ln 2 > 693 nhat0/1000). Hence on this direction
theta(g) >= phi(g)/g - 2*10^(-10) for every 2 <= g <= 24.
Evaluating the per-g formula directly with the same certified
constants (not the uniform 2*10^(-10) line, which is a hair too
coarse for these roundings) gives theta(2) >= 0.4999999998,
theta(3) >= 0.6666666665, theta(6) >= 0.3333333332, and
theta(l) >= 1 - 1.001/l along primes l. At the ray multiple
k = g khat0, ln D(g) is approximately
g khat0 ln 3, so Phi*_g > D(g)^(theta(g)) is exponentially large
in k with exponent approaching 1 along prime multiples.

## Clause (iii): exact window structure at the floors

The window ratio interval is I_B = (alpha, alpha + 1/(3 B ln 2)),
alpha = log_2 3, per the cone form of
[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79]] (the
ratio clause of [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]
after dividing the log form by k ln 2), and W_B is the set of
integer pairs with n/k in I_B
([[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]]: membership depends
only on the ratio, so W_B is a union of full rays g (nhat, khat)
over coprime directions with nhat/khat in I_B).

**q0(B) is the least denominator of a rational in I_B.** If
(n, k) in W_B then n/k in I_B is a rational with denominator
<= k (reduced); conversely if n/k in I_B is reduced then its ray
meets W_B at the base point (n, k) itself. So the minimum
k-component over W_B equals the least denominator over rationals
in I_B, and the first direction is the (unique, reduced) simplest
rational.

**Computation with certificates** (re-run in evidence V3; the
method is exact throughout). Endpoints are irrational, so all
comparisons run on certified rational sandwiches for ln 2 and
ln 3 (positive-term artanh series with exact rational tail caps,
self-refining). Three certificate layers per floor:

1. **Candidate:** the simplest rational nhat/khat in the OPEN
   rational interval (alpha_hi, beta_lo) between the inner
   sandwich ends is computed by the Stern-Brocot / continued
   fraction descent (the standard least-denominator walk). By
   construction it lies in I_B whenever the sandwich is
   consistent, which is certified directly: nhat ln 2 - khat ln 3
   is bracketed strictly inside (0, khat/(3B)) using the
   sandwiches.
2. **Margin exclusion:** no rational with denominator <= khat
   hides between an irrational endpoint and its sandwich end. By
   the best-approximation theorem, min over q <= q* of
   |q alpha - p| is attained at a convergent denominator of
   alpha; the common continued-fraction prefix of the two
   sandwich ends (extended until consecutive convergent
   denominators exceed q*^2, dropping the last agreeing term as
   safety margin) determines the convergents of alpha to that
   resolution; each convergent's |q alpha - p| is lower-bounded
   through the sandwich, and the certificate is
   min > q* (sandwich width). The same runs at the other
   endpoint.
3. **Cross-checks:** at toy floors (B' = 10^3, 10^4) the same
   routine is checked against brute enumeration; at the real
   floors gcd(nhat, khat) = 1 is checked and q0 is compared with
   L79's exact K0.

The results are the table of the claim statement: at both
B = 2^68 and B = 2^71, q0 = 72 057 431 991 with first direction
(114 208 327 604, 72 057 431 991) -- the first direction's margin
fits even the 8x-narrower 2^71 interval, which is part of its
membership certificate. For the second constant, any rational in
I_B other than the simplest one lies in one of the two open
subintervals flanking it, whose one rational endpoint is exact;
running the same descent and margin certificates on both sides
gives q1(2^68) = 78 644 250 661 and q1(2^71) = 137 528 045 312
with the printed second directions.

**Consequences.** W_B is empty for k < q0 (no rational of smaller
denominator is in I_B, and every window pair's reduced ratio is
one). For k < q1 the only pairs available are multiples of the
first direction, and the second multiple sits at
k = 2 q0 > q1 at both floors, so exactly the base point remains.
q0 > K0 at both floors by direct integer comparison
(72 057 431 991 > 24 771 202 935 and > 70 063 542 295), so
L79(ii)'s single-direction regime k <= K0 is empty at the real
floors -- the honest reading of that radius here. This proves
(iii). ∎

## Clause (iv): summed small-prime window coverage

Fix B, K >= q0(B), y >= 5, and a prime p (necessarily p >= 5 and
p not dividing 6 if p divides any window value; 2 and 3 never
divide 2^n - 3^k).

**(a) Single-direction primes.** If every window hit of p with
k <= K lies on the ray of one coprime direction (nhat_p, khat_p)
-- which L79(iii) forces whenever 1000 K^2 <= 2079 B |H_p| --
then hits are pairs g (nhat_p, khat_p) with p | D(g), and by the
apparition rank on that ray
([[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]]), p | D(g) iff
e_p | g. The hit levels are therefore contained in the
progression e_p Z intersected with [1, K/khat_p], so
hits_p(K) <= floor(K/(e_p khat_p)) <= floor(K/khat_p)
<= floor(K/q0), the last step because every window direction has
khat >= q0 by (iii).

**(b) Unconditional form.** In general the hits of p partition by
direction, each direction contributing at most its apparition
count floor(K/(e khat)) as in (a); if more than one direction is
hit, p is a straddling prime in the sense of L79(iv), so
|H_p| <= |det| < 1000 K^2/(2079 B) and p < 6^sqrt(|H_p|).

**(c) Summed coverage.** The covered set is a union over p <= y
of the hit sets, so its size is at most
sum_{p <= y} hits_p(K). When every p <= y clears the straddle
threshold (1000 K^2 <= 2079 B |H_p|), (a) bounds the sum by
pi(y) floor(K/q0). In general, the primes below the threshold
contribute the straddle correction, supported on
p < 6^sqrt(|H_p|) < 6^((694/1000) K/sqrt(B)) by L79(iv)'s
certified constant. The contrapositive counting statement is
immediate: at least #W_B(K) - sum_{p <= y} hits_p(K) window pairs
with k <= K have all their prime factors > y. This proves (iv). ∎

**Remark (honest scope).** (iv) is counting-only and
regime-dependent. In the certified empty/single-pair regime of
(iii) it is trivially strong; its intended consumption is the
deep-K regime (many ray multiples), where the per-ray apparition
rigidity carries it. On toy windows the evidence's exact counts
confirm (a) and (c) and also show the aggregate bound is far from
tight at toy scale: most toy pairs are g = 1 base points of
distinct directions -- the toy window is direction-rich, unlike
the real floors, where (iii) shows the opposite. No claim is made
beyond the proved inequalities.
