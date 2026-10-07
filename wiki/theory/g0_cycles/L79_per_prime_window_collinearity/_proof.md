---
name: theory/g0_cycles/L79_per_prime_window_collinearity/_proof
desc: |
  Proof of L79 (per-prime window collinearity): the rational
  certificate 3 ln 2 > 2079/1000 by a positive artanh partial sum,
  the two-sided cone estimate giving the determinant bound, global
  collinearity below K0 by determinant integrality, per-prime
  collinearity by the sublattice-index lower bound with the
  apparition progression of L76, and the straddling-prime smallness
  bound through the sup-norm minimum and relation shapes of L78.
tags: []
sources: []
created: 2026-07-23T17:00:00Z
updated: 2026-10-07T20:08:13Z
---

# theory/g0_cycles/L79_per_prime_window_collinearity/_proof

[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|..]]

***

Throughout, B >= 1 is an integer floor (any certified bound
B <= x_min on the least odd element of a putative positive T-cycle),
and the window in cone form is W_B = {(n, k) in Z^2 with
n, k >= 1 : 0 < delta_nat(n, k) < k/(3B)},
delta_nat(n, k) = n ln 2 - k ln 3. This is
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]]'s positive-cycle
bound (ii) with the floor B in place of x_min (B <= x_min only
widens the window); dividing the cone inequality by k ln 2 yields
L3's approximation form (iii) at the same floor, so both define the
same set. Membership depends only on the ratio n/k, so W_B is a
union of full integer rays (L75, the ray Zsygmondy package, ray
clause). For a prime p not dividing 6, the divisor-lattice
dictionary of [[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73]]
applies: p | 2^n - 3^k iff (n, -k) in L_p, the exponent lattice;
H_p = <2, 3> <= F_p^x; and [Z^2 : L_p] = |H_p|, with "index"
always meaning the lattice index per the binding terminology rule
of [[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]].

## Certificate: 3 ln 2 > 2079/1000

ln 2 = ln((1 + 1/3)/(1 - 1/3)) = 2 artanh(1/3)
= 2 sum_{j >= 0} (1/3)^(2j+1)/(2j + 1). All terms are positive, so
every partial sum is a strict lower bound. Three terms give
2 (1/3 + 1/81 + 1/1215) = 842/1215, and
842 * 1000 = 842000 > 841995 = 693 * 1215, so
ln 2 > 842/1215 > 693/1000 and 3 ln 2 > 2079/1000. (The four-term
sum 53056/76545 gives the same conclusion with more margin:
53056000 > 53045685.) For clause (iv)(b) below, the companion
integer certificate 694^2 * 2079 = 1 001 321 244 > 10^9 = 1000^3
certifies sqrt(1000/2079) < 694/1000.

The direction of the transcendental input is load-bearing: the
window width k/(3B) is measured in units of ln 2 when converted to
a determinant, so a LOWER bound on ln 2 is what caps the window
width -- an upper bound would run the inequality the wrong way.
This is the single transcendental input on the page; everything
else is integer arithmetic.

## Clause (i): determinant bound

Let u = (n1, k1) and v = (n2, k2) be window pairs. Window
membership gives delta_i := n_i ln 2 - k_i ln 3 in (0, k_i/(3B))
for i = 1, 2, so n_i = (k_i ln 3 + delta_i)/ln 2 and

    n1 k2 - n2 k1 = [(k1 ln 3 + delta1) k2 - (k2 ln 3 + delta2) k1]/ln 2
                  = (k2 delta1 - k1 delta2)/ln 2 .

Both k2 delta1 and k1 delta2 lie in the OPEN interval
(0, k1 k2/(3B)), so their difference satisfies
|k2 delta1 - k1 delta2| < k1 k2/(3B). Dividing by ln 2:
|det(u, v)| < k1 k2/(3B ln 2). By the certificate,
3 ln 2 > 2079/1000, so k1 k2/(3B ln 2) < 1000 k1 k2/(2079 B),
giving the certified rational form
2079 B |n1 k2 - n2 k1| < 1000 k1 k2. QED (i).

## Clause (ii): global window collinearity

Suppose u, v are linearly independent window pairs with k_i <= K.
Then det(u, v) is a NONZERO integer, so 1 <= |det(u, v)|, and (i)
gives 2079 B <= 2079 B |det(u, v)| < 1000 k1 k2 <= 1000 K^2 --
contradicting the hypothesis 1000 K^2 <= 2079 B. So all window
pairs with k <= K are pairwise dependent, i.e. collinear through
the origin, and the common line meets the positive quadrant of Z^2
in the multiples of its unique primitive direction (nhat, khat).

The numerical radii satisfy, in exact integer arithmetic,
1000 K0^2 <= 2079 B < 1000 (K0 + 1)^2 at
(B, K0) = (2^68, 24 771 202 935) and (2^71, 70 063 542 295); the
evidence re-verifies both inequalities exactly.

Remark (consistency with the convergent window). L3's convergent
window (iv) makes each individual window ratio n/k a continued-fraction
convergent of log_2 3 (for k^2 <= x_min). Clause (ii) is a
statement about the JOINT set of window pairs and is proved
independently by the determinant argument above. The two are
consistent: distinct convergent directions are linearly
independent, so (ii) forbids two of them from both being window
pairs below K0 -- only one convergent direction survives per
K-range. QED (ii).

## Clause (iii): per-prime window collinearity and hit count

Let p not divide 6 and suppose 1000 K^2 <= 2079 B |H_p|. Let u, v
be two window hits of p with k-components <= K, i.e. window pairs
with p | 2^n - 3^k. Their lattice images (n1, -k1), (n2, -k2) lie
in L_p (L73 dictionary), and
det((n1, -k1), (n2, -k2)) = -det(u, v). If u, v were independent,
the sublattice M := <(n1, -k1), (n2, -k2)> of L_p would have

    |det(u, v)| = [Z^2 : M] = [Z^2 : L_p] [L_p : M]
                >= [Z^2 : L_p] = |H_p| ,

so 2079 B |H_p| <= 2079 B |det(u, v)| < 1000 k1 k2 <= 1000 K^2 by
(i) -- contradicting the hypothesis. Hence all hits of p in the
window with k <= K are collinear, on a single primitive window
direction (nhat, khat) with nhat, khat >= 1.

A level-g point (g nhat, g khat) of that ray is a hit iff
(g nhat, -g khat) in L_p iff (2^nhat 3^-khat)^g = 1 in F_p^x iff
e | g, where e = ord_p(2^nhat 3^-khat) is the rank of apparition of
the ray (this is L76's apparition clause; a hit exists by
assumption -- when p has no window hit below K the count is 0 and
the bound is trivial). The k-constraint g khat <= K leaves at most
floor(K/(e khat)) multiples of e, which is the stated hit count
bound. QED (iii).

## Clause (iv): straddling primes are elementarily small

Suppose p not dividing 6 divides window values in two distinct
directions at k1, k2 <= K -- hits u, v with n1 k2 != n2 k1.

(a) Distinct directions means det(u, v) != 0, i.e. u, v
independent, so the displayed inequality chain of (iii) runs
unconditionally: |H_p| <= |det(u, v)| and
2079 B |det(u, v)| < 1000 k1 k2 <= 1000 K^2, giving
2079 B |H_p| < 1000 K^2.

(b) By L78's sup-norm minimum (clause (v)) there is a nonzero
(a, b) in L_p with max(|a|, |b|) <= floor(sqrt(|H_p|)) =: s, and by
L78's relation shapes (clause (iv)) it yields a positive integer N
divisible by p, of the form |2^|a| - 3^|b|| or 2^|a| 3^|b| - 1,
with 0 < N < 6^s. Hence p <= N < 6^s <= 6^sqrt(|H_p|). By (a),
|H_p| < 1000 K^2/(2079 B), so
sqrt(|H_p|) < K sqrt(1000/2079)/sqrt(B) < (694/1000) K/sqrt(B)
using the certificate 694^2 * 2079 > 1000^3. Monotonicity of 6^x
finishes: p < 6^((694/1000) K/sqrt(B)).

Contrapositive (the giant-prime reading): every prime
p >= 6^((694/1000) K/sqrt(B)) hits at most one window direction
among k <= K, and on that single direction its hit count is bounded
by (iii)'s floor(K/(e khat)). Equivalently, distinct window
directions below K share only primes from the explicit finite set
of p with |H_p| < 1000 K^2/(2079 B), each of which divides an
explicit nonzero integer below 6^sqrt(|H_p|). The threshold is
driven by |H_p|, not by p: a straddling prime is small BECAUSE it
must divide a small explicit integer -- elementary and effective,
with no Baker-type or linear-forms input. QED (iv).

## Remarks

1. Upper bounds only: the page makes no equidistribution or density
   claims and no lower bounds on hit counts anywhere.
2. Edge cases: e >= 1 and khat >= 1 always (window directions have
   nhat, khat >= 1); the count-0 case is explicit in (iii); the
   nonvanishing of N in (iv)(b) is part of L78's relation-shape
   clause.
3. Uniformity: all bounds depend only on K, B, |H_p| and are fully
   effective with the printed rational constants.
4. Sign scope: the identical determinant argument runs on the
   mirrored negative-side window (2^n < 3^k) and is equally true
   there; as a counting statement this excludes nothing on either
   side, and consumers must source any sign-dependence elsewhere.
