---
name: theory/g0_cycles/L79_per_prime_window_collinearity
desc: |
  L79 (per-prime window collinearity; positive-side T-cycle window
  W_B, cone form): any two window pairs have
  2079 B |n1 k2 - n2 k1| < 1000 k1 k2; if 1000 K^2 <= 2079 B all
  window pairs with k <= K are collinear (K0 = 24 771 202 935 at
  B = 2^68); if 1000 K^2 <= 2079 B |H_p| all window hits of p lie on
  one primitive ray with apparition-progression levels, count
  <= floor(K/(e khat)); straddling primes obey p < 6^sqrt(|H_p|) <
  6^(0.694 K/sqrt B). Proved.
tags: []
sources: []
id: L79
statement: |
  Per-prime window collinearity. Map convention: T (accelerated
  (3x+1)/2); the window is the positive-side cycle window in cone
  form -- for an integer floor B >= 1 (any certified bound
  B <= x_min on the least odd element of a putative positive
  T-cycle), W_B := {(n, k) in Z^2 with n, k >= 1 :
  0 < delta_nat(n, k) < k/(3B)} where
  delta_nat(n, k) := n ln 2 - k ln 3. This is the multiplicative
  window clause of L3 (the cycle product identity) after taking
  natural logs; dividing by k ln 2 gives the equivalent ratio form.
  W_B constrains only the ratio n/k, so it is a union of full
  integer rays. Divisor-lattice dictionary per L73: for a prime p
  not dividing 6, p | 2^n - 3^k iff (n, -k) in L_p;
  H_p := <2, 3> <= F_p^x; [Z^2 : L_p] = |H_p| ("index" = lattice
  index throughout, per the binding terminology rule of
  [[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]]). Certificate:
  3 ln 2 > 2079/1000 (three-term artanh partial sum 842/1215 >
  693/1000). Let B >= 1 and K >= 1 be integers; all pairs below lie
  in W_B with k-component <= K. Then:
  (i) (determinant bound) For any two window pairs u = (n1, k1),
  v = (n2, k2): |det(u, v)| = |n1 k2 - n2 k1| < k1 k2/(3B ln 2),
  and in certified rational form
  2079 B |n1 k2 - n2 k1| < 1000 k1 k2.
  (ii) (global window collinearity) If 1000 K^2 <= 2079 B, then all
  window pairs with k <= K lie on one line through the origin -- a
  single primitive direction (nhat, khat) carries every one of
  them. At B = 2^68 the largest such K is K0 = 24 771 202 935; at
  B = 2^71, K0 = 70 063 542 295 (exactly:
  1000 K0^2 <= 2079 B < 1000 (K0 + 1)^2).
  (iii) (per-prime window collinearity and hit count) Let p be a
  prime not dividing 6. If 1000 K^2 <= 2079 B |H_p|, then all
  window pairs with k <= K and p | 2^n - 3^k lie on a single
  primitive direction (nhat, khat); their levels g
  (pair = g(nhat, khat)) form the apparition progression
  eZ intersect [1, K/khat] with e = ord_p(2^nhat 3^-khat) (L76(i)),
  so the number of such hits is at most floor(K/(e khat)).
  (iv) (straddling primes are elementarily small) If p (not
  dividing 6) divides window values in two distinct directions at
  k1, k2 <= K (hits u, v with n1 k2 != n2 k1), then (a)
  |H_p| <= |det(u, v)|, hence 2079 B |H_p| < 1000 k1 k2 <=
  1000 K^2; and (b) p < 6^sqrt(|H_p|) < 6^((694/1000) K/sqrt(B))
  (using the certificate 694^2 * 2079 > 1000^3 for
  sqrt(1000/2079) < 694/1000). Contrapositive: every prime
  p >= 6^((694/1000) K/sqrt(B)) hits at most one window direction
  among k <= K, with per-direction count bounded by (iii).
status: proved
tier: 1
depends_on: [L3, L73, L75, L76, L78]
created: 2026-07-23T17:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L79_per_prime_window_collinearity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L79_per_prime_window_collinearity/_proof|_proof]]: Proof of L79 (per-prime window collinearity): the rational
certificate 3 ln 2 > 2079/1000 by a positive artanh partial sum,
the two-sided cone estimate giving the determinant bound, global
collinearity below K0 by determinant integrality, per-prime
collinearity by the sublattice-index lower bound with the
apparition progression of L76, and the straddling-prime smallness
bound through the sup-norm minimum and relation shapes of L78.

[[theory/g0_cycles/L79_per_prime_window_collinearity/evidence/_index|evidence/]]: Machine evidence for L79: the window W_B' is enumerated EXACTLY at
five toy floors via certified rational artanh sandwiches (no
floats decide anything); the 2079/1000 determinant bound checked
on every window pair, global collinearity below K0(B') with exact
K0 radii at B = 2^68 and 2^71, apparition progressions verified
both directions on collinear hit sets, and a box witness for every
straddling prime giving p < 6^sqrt(|H_p|); teeth legs prove the
constants have bite.

***

**Significance.** L79 is the counting engine of the divisor-lattice
band: it converts the narrowness of the cycle window into rigidity
of its prime support. The window cone is so thin that any two window
pairs have a tiny determinant (i), so below the explicit radius K0
the whole window is a single ray (ii) -- at the published floor
B = 2^68 that radius is K0 = 24 771 202 935, so no putative cycle
data with k below twenty-four billion can occupy two window
directions. One honesty note on that reading: the regime below K0
is EMPTY at the real floors -- by
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80]](iii) the
least window denominator at both published floors is
q0 = 72 057 431 991 > K0, so W_B has no pairs at all with k <= K0
and clause (ii) is vacuously true there; its live content is the
K-parametric family of radii K0(B), which grows with the floor and
is what downstream consumers should cite. Per prime, the same
determinant argument runs against
the lattice index: as soon as |H_p| clears the threshold
1000 K^2/(2079 B), every window hit of p sits on one primitive ray,
and along that ray the hits are exactly the apparition progression
of L76, giving the hard count floor(K/(e khat)) (iii). The
complementary clause (iv) is the giant-prime reading: a prime
straddling two window directions must have small index, hence by
the geometry and relation shapes of
[[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78]](iv)/(v) it divides
a small explicit integer and is itself elementarily small, below
6^(0.694 K/sqrt(B)). Distinct window directions below K therefore
share only primes from an explicit finite set: the window ladder
must recruit new primes as it climbs, quantitatively and with no
cyclotomic level structure and no Baker-type or linear-forms input
anywhere. All bounds are uniform in k (they depend only on K, B,
|H_p|) and fully effective with the printed rational constants.
L79 is a counting/structure input: it excludes nothing by itself,
and it is sign-indifferent by design -- any downstream exclusion
consuming (i)-(iv) must source its sign-dependence elsewhere.

**How to verify.** Re-derive the four clauses against
[_proof.md](_proof.md): (i) is the two-sided cone estimate divided by
ln 2, with the certificate 3 ln 2 > 2079/1000 supplying the
rational form -- note the direction of the transcendental input: a
LOWER bound on ln 2 is what caps the window width; (ii) and (iii)
are the integrality of a nonzero determinant (respectively the
sublattice-index lower bound |H_p| <= |det|) run against (i); (iv)
adds the sup-norm minimum and relation shapes of L78. Then run
`python3 evidence/main.py --quick` (~0.5 s) or in full mode (no flag,
~3 s): it enumerates the window exactly (certified rational artanh
sandwiches for ln 2 and ln 3, self-refining until every candidate
classifies definitely -- no floats), checks (i) on every enumerated
pair of window pairs at each toy floor, checks (ii) below K0(B')
and exhibits independent pairs above it, verifies the exact K0
values at B = 2^68 and 2^71, and for every prime in range with two
or more window hits verifies the threshold trichotomy of
(iii)/(iv): collinear hit sets carry the exact apparition
progression (both directions: e | g for every hit level, and every
progression point in range is a hit), while straddling primes
satisfy the index bound, the smallness bound p < 6^sqrt(|H_p|) via
an explicit box witness, and the near-threshold ratio
2079 B' |det|/(1000 k1 k2) is reported (observed up to
2118501/2124548, about 0.99715, at B' = 500 in quick mode, and up
to about 0.99732 at B' = 1000 in full mode: the constant has
essentially no slack to tighten).

**Dependency roles.**
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 supplies the
positive cycle window after taking logarithms]],
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 supplies the
prime-hit exponent lattice and its index]],
[[theory/g0_cycles/L75_ray_zsygmondy/_index|L75 supplies the union-of-rays
window structure]],
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76 supplies the
apparition progression along a ray]], and
[[theory/g0_cycles/L78_coprime_hit_lattice/_index|L78 supplies the binding
lattice terminology, sup-norm minimum, and relation shapes]] used
to bound straddling primes.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
divisor-lattice counting lane whose collinearity engine is L79]].

**Standing.** Proved. Three reconciliations from the source corpus
are recorded here. First, the registry row listed only L76 as a
dependency; the page load-bearingly consumes L3 (the window cone is
L3's multiplicative window clause after logs, and the ratio form is
L3's ratio clause verbatim -- an equivalence that was
machine-verified when the citation was normalized), L73 (the
divisor-lattice dictionary behind every hit statement), L75 (window
membership depends only on n/k, so W_B is a union of full rays),
and L78 (the terminology rule, the relation shapes, and the
sup-norm minimum behind (iv)(b)) -- all five are listed; the short
row line was a row defect, not a mathematical one. Second, the
source registry carried an earlier duplicate fold of this same
lemma under a distinct id (L61) at a lower tier; the registry's own
canonicality ruling marked the L79 row canonical and the duplicate
retired, ids never reused, statements verbatim-identical -- this
page is the unique rewrite and no separate claim exists for the
retired id. Third, clause (ii) is complementary to L3's convergent
clause (each window ratio is a continued-fraction convergent of
log_2 3): (ii) is a statement about the JOINT set of window pairs,
proved independently by the determinant argument, and the two are
consistent -- distinct convergents have unit-type minors, so (i)
forbids two of them from being window pairs below K0. Scope notes:
the statement concerns the positive-side window only; the identical
determinant argument runs on the mirrored negative-side window and
is equally true there, which is admissible for a counting statement
(it excludes nothing, so there is no proves-too-much test to fire);
on the known negative-side cycle fixtures every collinearity
statement is vacuous, since each fixture is a single (n, k) pair
and L79 constrains sets of hits sharing a prime. The claim has no
doors: it is a finished counting input whose consumers live
downstream (the effectivity bridge L80 and the capstone window
clusters), and the giant-prime contrapositive is part of the claim
itself, not an unbuilt input. No Lean declaration for this claim
exists in this tree.
Holding at tier 1: an independent fresh-context refutation review --
the ln 2 > 693/1000 certificate re-derived at a different artanh point,
the K0 boundary checked exactly at both floors, a fully independent
window enumeration with the determinant bound strict on every pair, and
per-prime runs observing the stronger |H_p| | det divisibility on every
independent hit pair -- failed to refute the claim. No record of that
verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is
filed under `evidence/verify/` or the tier is revised.

## Roadmap

Closed -- nothing open; the finished counting input feeds
[[theory/g0_cycles/L80_primitive_part_effectivity/_index|L80's effectivity
bridge]] and the capstone window clusters, and the giant-prime
contrapositive is already part of the claim.
