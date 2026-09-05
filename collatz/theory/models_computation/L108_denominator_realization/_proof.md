---
name: theory/models_computation/L108_denominator_realization/_proof
desc: |
  Proof of L108 (denominator realization): CRT exponent rigidity
  for 2^j - 3^a mod M past the floors, the exact P2 x P3
  admissible-set formula with infinite valid realization, the
  lattice legs (compatibility forcing, pure periodicity with the
  L(pi) divisor, compatible-period pumping to unbounded distinct
  denominators), and coverage forcing via 1^K parity prefixes on
  n = -1 mod 2^(K+1). Elementary throughout; no logarithms in any
  claim-bearing step.
tags: []
sources: []
created: 2026-07-23T17:40:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L108_denominator_realization/_proof

[[theory/models_computation/L108_denominator_realization/_index|..]]

***

Notation as in the statement: d(j, a) = 2^j - 3^a; M = 2^s 3^t u
with gcd(u, 6) = 1; P2 = ord(2 mod 3^t u), P3 = ord(3 mod 2^s u)
(convention ord(x mod 1) = 1); a pair (a, j) is valid when
3^a < 2^j; a direction (alpha, beta) is compatible when
3^alpha < 2^beta. All comparisons of integer powers below are exact
integer comparisons; no logarithms appear in any claim-bearing
step.

**(i) Exponent rigidity.** Decompose Z/M by CRT along
M = 2^s * (3^t u). For j >= s the power 2^j is 0 mod 2^s, so the
2^s-component of 2^j is constant on j >= s; on the 3^t u-component
2 is a unit, so 2^j = 2^{j'} (mod 3^t u) iff j = j' (mod P2) by the
definition of multiplicative order. Conjoining the two components:
for j, j' >= s, 2^j = 2^{j'} (mod M) iff j = j' (mod P2). The
statement for 3^a is the same argument with the components
exchanged (3^a = 0 mod 3^t for a >= t; 3 is a unit mod 2^s u with
order P3). Since d(j, a) mod M is determined by 2^j mod M and
3^a mod M, on the range j >= s, a >= t it depends only on the pair
(j mod P2, a mod P3). QED (i).

**(ii) Admissible set.** By (i), A(M) is contained in the set of
residues of one representative per cell (j mod P2, a mod P3), each
representative lifted into the range j >= s, a >= t — at most
P2 * P3 values. Conversely every cell is attained on that range,
because every congruence class of a modulus contains arbitrarily
large members; so the containment is an equality, and membership in
A(M) is decided by enumerating the P2 * P3 cell representatives.

Properness in general, by the two hand instances. M = 8: s = 3,
t = 0, u = 1, P2 = ord(2 mod 1) = 1, P3 = ord(3 mod 8) = 2; for
j >= 3, d = -3^a (mod 8) and 3^a alternates 1, 3 (mod 8), so
A(8) = {-1, -3} mod 8 = {5, 7}. M = 3: s = 0, t = 1, u = 1,
P2 = ord(2 mod 3) = 2, P3 = 1; for a >= 1, 3^a = 0 (mod 3), so
d = 2^j (mod 3) alternates in {2, 1}; A(3) = {1, 2} and the class 0
is not admissible.

Realization by infinitely many valid pairs with distinct unbounded
values: given r in A(M), fix a representative (j1, a1) with
j1 >= s, a1 >= t and d(j1, a1) = r (mod M), and pump
j = j1 + n P2 with a1 held fixed, n = 0, 1, 2, .... Every pair has
residue r by (i); the values 2^{j1 + n P2} - 3^{a1} are strictly
increasing in n and tend to infinity; and every pair past the exact
threshold 3^{a1} < 2^j is valid — the threshold is met from some n
on and stays met, since 2^j strictly increases while 3^{a1} is
fixed. QED (ii).

**(iii-a) Compatibility forcing.** Suppose every nonzero period
pi_i = (alpha_i, beta_i) of Lambda is incompatible, i.e.
3^{alpha_i} > 2^{beta_i} (equality is impossible for
(alpha_i, beta_i) != (0, 0) by unique factorization; zero periods
contribute nothing and are discarded). For
x = x_0 + sum_i n_i pi_i in Lambda, the exact rational identity

3^{a(x)} / 2^{j(x)} =
(3^{a_0} / 2^{j_0}) * prod_i (3^{alpha_i} / 2^{beta_i})^{n_i}

holds, and each factor in the product is > 1, so with
c = min_i 3^{alpha_i} / 2^{beta_i} > 1 we get
3^{a(x)} / 2^{j(x)} >= (3^{a_0} / 2^{j_0}) * c^{sum n_i}. Validity
3^{a(x)} < 2^{j(x)} therefore bounds sum_i n_i, so only finitely
many points of Lambda are valid — contradicting Lambda* infinite.
Hence some period is compatible. QED (iii-a).

**(iii-b) Pure periodicity.** Fix x = (a, j) with a >= t, j >= s
and a period pi = (alpha, beta). By (i) the residue
d(x + n pi) mod M depends only on
(j + n beta mod P2, a + n alpha mod P3). The first coordinate
returns exactly when n beta = 0 (mod P2), i.e. when n is a multiple
of P2 / gcd(beta, P2), and likewise the second with
P3 / gcd(alpha, P3); their lcm is the divisor
L(pi) = lcm(P2 / gcd(beta, P2), P3 / gcd(alpha, P3)) (convention
gcd(0, m) = m, covering constant coordinates). Purity — periodic
from n = 0, not merely eventually — holds because alpha, beta >= 0
keep the coordinates at or above the floors for every n >= 0, so
(i) applies to every term of the sequence. The floor hypothesis is
load-bearing: from a below-floor start rigidity fails and the
sequence can differ at n = 0 (witness in the evidence: M = 3,
period (1, 0), start (a, j) = (0, 2) — divisor 1, sequence begins
0, 1). QED (iii-b).

**(iii-c) Pumping.** Let r in A_Lambda(M), realized at some
x = (a, j) in Lambda*. By (iii-a) pick a compatible period
pi_c = (alpha_c, beta_c); compatibility gives
2^{beta_c} > 3^{alpha_c} >= 1, so beta_c >= 1. Let L_c = L(pi_c)
from (iii-b) and pump x_m = x + m L_c pi_c, m = 0, 1, 2, ...:

- Same residue: d(x_m) = d(x) = r (mod M) by (iii-b).
- In Lambda*: coordinates only grow, so the floors stay met; and
  validity is preserved since 2^{j(x_m)} / 3^{a(x_m)} =
  (2^j / 3^a) * (2^{beta_c} / 3^{alpha_c})^{m L_c} with the first
  factor > 1 (x valid) and the second > 1 (compatibility scaled by
  m L_c).
- Distinct unbounded values: for consecutive m, with
  (a_m, j_m) = x_m, the difference is d(x_{m+1}) - d(x_m) =
  2^{j_m} (2^{L_c beta_c} - 1) - 3^{a_m} (3^{L_c alpha_c} - 1),
  strictly positive because 2^{j_m} > 3^{a_m} (validity) and
  2^{L_c beta_c} - 1 > 3^{L_c alpha_c} - 1 >= 0 (compatibility
  scaled by L_c). So the d(x_m) are strictly increasing, hence
  pairwise distinct; and they tend to infinity in exact form:
  d(x_m) = 2^{j_m} (1 - 3^{a_m} / 2^{j_m}), where the parenthesis
  is eventually >= 1/2 (the ratio 3^{a_m} / 2^{j_m} decreases
  geometrically) while 2^{j_m} grows without bound (beta_c >= 1).

QED (iii-c).

**(iv-a) Prefix forcing.** Induction on K. Base K = 1: any
n = -1 (mod 4) is odd, giving one odd step. Step: let
n = -1 (mod 2^{K+1}) with K >= 1; then n is odd and
T(n) = (3n + 1)/2. Writing n = 2^{K+1} m - 1,
T(n) = (3 * 2^{K+1} m - 2)/2 = 3 * 2^K m - 1 = -1 (mod 2^K), so by
the induction hypothesis at K - 1 (empty at K - 1 = 0) the parity
word of T(n) begins 1^{K-1}; prepending the odd step at n gives
1^K. QED (iv-a).

**(iv-b) Validity forces length and ones.** Let p be a valid
certificate word for such an n: the length-j T-parity prefix of n's
orbit, j = |p| >= 1, with 3^{a_p} < 2^j. If j <= K then p = 1^j by
(iv-a), so a_p = j and validity reads 3^j < 2^j — false for
j >= 1. Hence j > K, and the first K letters of p are ones by
(iv-a), so a_p >= K. QED (iv-b).

**(iv-c) Coverage forces an infinite component.** If the family
covers, for every K, some n = -1 (mod 2^{K+1}), then by (iv-b) it
contains valid words of unbounded ones count. Its Parikh image is a
finite union of linear sets (semilinearity, as for every
automatic/regular family by Parikh's theorem); infinitely many
valid Parikh points with unbounded a-coordinate distribute over
finitely many components, so some component Lambda carries valid
points with unbounded a. Restrict to those of its valid points with
a >= max(s, t): still infinitely many (a is unbounded), each has
a >= t by choice, and each has j >= s because validity gives
2^j > 3^a >= 2^a, hence j > a >= s. So Lambda* is infinite and
(iii) applies to Lambda. QED (iv-c) and the claim.
