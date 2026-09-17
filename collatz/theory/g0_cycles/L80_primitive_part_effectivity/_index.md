---
name: theory/g0_cycles/L80_primitive_part_effectivity
desc: |
  L80 (ray primitive-part effectivity; positive-side T-cycle window):
  on a window ray X = 2^nhat, Y = 3^khat, Phi_g(X,Y) carries at most
  one non-primitive prime, = P(g) to the first power, so Phi*_g >=
  X^(phi-c)(X-Y)^c/P(g) > D(g)^theta(g), all its primes == 1 (mod g)
  with apparition exactly g; exact floors: q0 = 72 057 431 991 at
  2^68 AND 2^71 (window empty below), q1 = 78 644 250 661 resp.
  137 528 045 312; summed coverage pi(y) floor(K/q0) + straddle.
  Proved.
tags: []
sources: []
id: L80
statement: |
  Ray primitive-part effectivity. Map convention: T (accelerated
  (3x+1)/2); the window is the positive-side cycle window W_B in
  cone form of [[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79]]
  (ratio-only, hence by L75 a union of full integer rays over
  coprime directions). Ray notation: for a coprime window direction
  (nhat, khat) write X := 2^nhat, Y := 3^khat (so X > Y >= 3,
  gcd(X, Y) = 1, XY even) and D(g) := X^g - Y^g; the apparition
  rank of an odd prime p not dividing XY is e_p := least m >= 1
  with p | X^m - Y^m (L76); the ray-primitive part of D(g) is
  Phi*_g := prod over p with e_p = g of p^(v_p(D(g)));
  Phi_d(X, Y) := Y^(phi(d)) Phi_d(X/Y) is the homogenized d-th
  cyclotomic value (a positive integer for X > Y >= 1); P(m) is the
  largest prime factor (P(1) := 1); c(g) := 2^(omega(g) - 1).
  Clauses (i)-(ii) assume only X > Y >= 1, gcd(X, Y) = 1, XY even,
  g >= 2 -- the algebra is shared by the mirror instantiation
  X = 3^khat > Y = 2^nhat, and sign enters only at instantiation.
  (i) (cyclotomic structure) D(g) = prod_{d | g} Phi_d(X, Y) and
  Phi_g(X, Y) = prod_{d | g} D(g/d)^(mu(d)). Every prime
  p | Phi_g(X, Y) is odd, prime to XY, and satisfies EITHER
  e_p = g (ray-primitive) OR g = e_p p^j with j >= 1, in which
  case v_p(Phi_g(X, Y)) = 1 and p = P(g). At most one prime of the
  second (intrinsic) kind exists for a given g; hence
  Phi*_g >= Phi_g(X, Y)/P(g).
  (ii) (effective lower bound) phi(g) >= c(g) for every g >= 2,
  with equality iff g in {2, 6}, and
  Phi_g(X, Y) >= X^(phi(g) - c(g)) (X - Y)^(c(g)); hence, with
  beta0 := ln(X - Y)/ln X in [0, 1), Phi*_g > D(g)^(theta(g)) for
  every rational theta(g) <=
  [phi(g) - c(g)(1 - beta0) - ln P(g)/ln X]/g, and every prime of
  Phi*_g is == 1 (mod g) with apparition exactly g. On the first
  window direction at B = 2^68 (see (iii)), beta0 is certified in
  [0.999999999667, 0.999999999677], giving
  theta(g) >= phi(g)/g - 2*10^(-10) for every 2 <= g <= 24.
  (iii) (exact window structure at the floors)
  q0(B) := min{k : (n, k) in W_B for some n} equals the least
  denominator of a rational in the window ratio interval I_B. At
  BOTH floors B = 2^68 and B = 2^71: q0(B) = 72 057 431 991, with
  first direction (nhat0, khat0) =
  (114 208 327 604, 72 057 431 991) -- so W_B is EMPTY for
  k < 72 057 431 991. For k < q1(B) (the second-least denominator)
  the window contains EXACTLY ONE pair, the base point
  (nhat0, khat0) itself; q1(2^68) = 78 644 250 661 (second
  direction (124 648 188 195, 78 644 250 661)) and
  q1(2^71) = 137 528 045 312 (second direction
  (217 976 794 617, 137 528 045 312)). q0 > K0 at both floors
  (K0 = 24 771 202 935 resp. 70 063 542 295), so the global
  collinearity radius of L79(ii) is vacuous at the real floors:
  the regime below K0 is empty.
  (iv) (summed small-prime window coverage) Fix a floor B,
  K >= q0(B), y >= 5; for a prime p let hits_p(K) :=
  #{(n, k) in W_B : k <= K, p | 2^n - 3^k}. (a) If all window hits
  of p with k <= K lie on one primitive direction (nhat_p, khat_p)
  -- in particular whenever 1000 K^2 <= 2079 B |H_p|, by L79(iii)
  -- then hits_p(K) <= floor(K/(e_p khat_p)) <= floor(K/q0), with
  e_p the apparition rank on that ray. (b) Unconditionally,
  hits_p(K) is at most the sum of the per-ray apparition counts
  over the hit directions, and more than one hit direction makes p
  a straddling prime, so |H_p| < 1000 K^2/(2079 B) and
  p < 6^sqrt(|H_p|) by L79(iv). (c) Summed:
  #{(n, k) in W_B : k <= K, some prime p <= y divides 2^n - 3^k}
  <= sum over p <= y of hits_p(K); above the straddle threshold
  this is <= pi(y) floor(K/q0) plus a straddle correction
  supported on p < 6^((694/1000) K/sqrt(B)). Contrapositive: at
  least #W_B(K) - sum_{p <= y} hits_p(K) window pairs with k <= K
  have all prime factors > y. The g = 1 base points are not
  covered by (ii): at coprime window pairs the theorem makes no
  primitive-part size assertion.
status: proved
tier: 1
depends_on: [L3, L73, L75, L76, L79]
created: 2026-07-23T17:20:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L80_primitive_part_effectivity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L80_primitive_part_effectivity/_proof|_proof]]: Proof of L80 (ray primitive-part effectivity): the cyclotomic
factorization with a Mobius-inverted LTE valuation computation
forcing at most one intrinsic prime = P(g) at first power; the
log-product majorization giving Phi_g >= X^(phi-c)(X-Y)^c and the
theta-form; certified least-denominator computation of the exact
window constants q0/q1 at 2^68 and 2^71; and the summed coverage
template composed with L79 and the apparition progression of L76.

[[theory/g0_cycles/L80_primitive_part_effectivity/evidence/_index|evidence/]]: Machine evidence for L80: cyclotomic identities and full
primitive/intrinsic classification on toy rays of both signs (the
classical (2,1,6) exception exercised, sharp), the phi >= 2^(omega-1)
enumeration (equality set {2, 6}) and integer size inequality at
every toy pair, certified q0/q1 constants at toy floors (brute
cross-checked) and at 2^68/2^71 with margin certificates, the beta0
interval and theta table on the first direction, and per-prime plus
summed coverage on toy windows. All exact.

***

**Significance.** L80 is the effectivity bridge of the
divisor-lattice band: it turns the ray structure of the window
(L75/L76) into fully effective size statements about the prime
content of window values, with every constant printed. Clause (i)
re-derives, elementarily and with no literature input on the proof
path, the classical cyclotomic dichotomy: on a ray, the g-th
cyclotomic value is made of ray-primitive primes except for at most
one intrinsic prime, which is forced to be the largest prime factor
of g and to appear to the first power. Clause (ii) makes existence
quantitative: the ray-primitive part of D(g) is not merely nonempty
(the Zsygmondy-type reading of L75) but exponentially large --
above D(g)^theta(g) with theta(g) explicit in (phi(g), c(g), beta0,
P(g)) -- and its primes carry exact congruence and apparition data,
== 1 (mod g) with rank exactly g. On the first real window
direction theta(g) is within 2*10^(-10) of phi(g)/g. Clause (iii)
pins the window's arithmetic bottom exactly: the window is empty
below k = q0 = 72 057 431 991 at both published floors, and up to
q1 it contains exactly one pair -- the strongest unconditional
low-k statement in the band, strengthening the small-k exclusions
of L74 in the same convention, and showing L79's collinearity
radius governs an empty regime at the real floors. Clause (iv)
packages (i)-(iii) with L79's per-prime rigidity into a coverage
template: few window pairs below K can have all their prime factors
small, quantitatively pi(y) floor(K/q0) plus an explicitly bounded
straddle correction. Like the rest of the band, L80 is an input: it
is sign-aware only at instantiation (the mirror family carries the
same primitive-part growth), so it excludes nothing by itself, and
any consumer must source its sign-dependence elsewhere -- the
burden statement of
[[theory/g0_cycles/L77_cycle_valuation_balance/_index|L77]] applies
verbatim.

**How to verify.** Re-derive the four clauses against
[_proof.md](_proof.md): (i) is the classical factorization plus a
Mobius-inverted valuation computation on the lifting-the-exponent
identity of L76 -- the pairing argument that kills v_p(Phi_g) for
e_p < g unless g/e_p is a p-power is the heart; (ii) majorizes the
mu = +1 terms of the log-product by the closeness parameter beta0
and needs the enumeration phi(g) >= 2^(omega(g)-1) (equality
exactly at g in {2, 6}); (iii) is a least-denominator computation
over a certified rational sub-interval (simplest-rational descent
with convergent margin certificates at both endpoints); (iv)
composes (i)-(iii) with L79(iii)/(iv) and the apparition
progression of L76. Then run `python3 evidence/main.py --quick`
(~0.3 s) or in full mode (no flag, ~1.5 s): it checks the cyclotomic
identities and the full primitive/intrinsic classification on toy
rays of both signs, the integer inequality of (ii) at every toy
pair for 2 <= g <= 24 with the phi >= c enumeration, the exact
q0/q1 constants and first directions at toy floors (cross-checked
by brute enumeration) and at B = 2^68 and 2^71 (margin
certificates; q0 > K0 checked against L79's exact radii), the
certified beta0 interval and the theta(g) >= phi(g)/g - 2*10^(-10)
table on the first direction, and per-prime plus summed coverage on
toy windows; fixtures and mirror rays confirm the sign scope. No
float participates in any accepted comparison.

**Dependency roles.**
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 supplies the positive
cycle window and its ratio interval]],
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73 supplies the
order-divisibility link behind the prime congruences]],
[[theory/g0_cycles/L75_ray_zsygmondy/_index|L75 supplies the full-ray
decomposition]],
[[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76 supplies the
apparition progression and LTE valuation law]], and
[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79 supplies the
collinearity radii and straddling-prime correction]] used in the
coverage template. The
[[library/stewart_2013_divisors_lucas_lehmer/_index|S-unit shelf's held Stewart 2013
card records the classical intrinsic-prime provenance]], while the
proof here remains self-contained; the
[[library/hercher_2023_no_mcycles_91/_index|cycles shelf's held Hercher card
grounds the explicitly consistency-only frontier comparison]], not
a proof dependency.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames the
divisor-lattice window band whose ray effectivity L80 closes]].

**Standing.** Proved. Reconciliations with the source corpus:
the registry row compressed the dependency line to the ray
machinery (L75, L76); the page load-bearingly consumes L3 (the
window interval I_B is the ratio clause of the cycle product
identity), L73 (the order-divisibility link behind the congruence
content of (ii)), and L79 (the exact K0 radii compared in (iii)
and the collinearity/straddle thresholds consumed by (iv)) -- all
five are listed here; the short row line was a row defect, not a
mathematical one. The source corpus printed the beta0 enclosure
with upper endpoint 0.999999999676 -- a round-to-nearest display of
the exact bound 0.9999999996760306..., which as an enclosure
endpoint must round outward; the interval here carries 677, the
lower (load-bearing) endpoint is unchanged, and no downstream
figure moves, since only the lower bound feeds theta. The frontier
citation in (iii) is
consistency-only, deliberately not a dependency: the corridor
q0(2^68) = 7.2057*10^10 reproduces the leading digits of the
published unconditional cycle-length bound K > 7.20*10^10
(Hercher), and at 2^71 the published conditional K > 1.375*10^11
is stronger than the bare corridor because it consumes exclusion
machinery on top -- no clause of L80 depends on either published
figure's truth. That citation survives the in-corpus repair audit
of Hercher's Theorem 21
([[theory/g0_cycles/L183_hercher_thm21_repair/_index|L183]], the Hercher
Thm 21' repair): the
conditional figure's source (Corollary 29 there) does not consume
the repaired step at all, and the repaired-window rerun reproduces
the printed unconditional ladder identically, so the consistency
cross-check stands on audited ground. Provenance of (i): the
intrinsic-prime clause has a classical ancestor -- Stewart's Lemma
1 (Acta Math. 211 (2013), p. 5, itself citing an earlier Stewart
lemma) states that for Lucas pairs, Phi_n carries at most one
non-primitive prime divisor, to the first power, all others
== +-1 (mod n), sharpened to == 1 (mod n) for coprime integer
pairs -- but the proof here is self-contained (LTE plus Mobius),
asserts the stronger exact-apparition form on rays, and invokes no
literature on the path; the classical statement is provenance, not
input. Zsygmondy's theorem is likewise nowhere used: existence at
g >= 2 with XY even follows already from (i) (X + Y odd has an odd
prime factor of rank exactly 2), and (ii) is strictly stronger
where it applies. Scope notes: (ii) is silent at g = 1 -- the
coprime base points, which by (iii) constitute ALL of the window
below k = q1 at the real floors, so the theorem's bite starts at
k = 2 q0; that gap is the open door of this claim. The greatest
prime factor of D(g) is not improved by (ii) (mass, not max). The
mirrored window has its own q0 by the same method; it is not
computed here because no consumer exists. No Lean declaration for
this claim exists in this tree.
Holding at tier 1: an independent fresh-context refutation review --
an independent cyclotomic battery (polynomial-coefficient route against
the Mobius quotient, 326 classified instances, the theta-form probed at
the exact max-admissible rational and both theta <= 0 corners), a
300-bit floor-structure re-derivation, and an ln2-free beta0 enclosure
-- failed to refute the claim. No record of that verification
(revision, scope, verdict) is retained in this repository; the tier
rests on this card's assertion until a record is filed under
`evidence/verify/` or the tier is revised.

## Roadmap

The four delivered clauses and their scrutiny are folded into
Standing. One mathematical gap remains:

- [ ]
  [[research/g0_cycles/primitive_part_effectivity_l80/doors/coprime_base_points/_index|coprime_base_points]]
  (open): effectivity at the g = 1 base points, where clause (ii) is silent --
  by (iii) the whole window below k = q1 at the real floors, so the band's bite
  starts at k = 2 q0.

**Next:**

1. Push the open door: an effective primitive-mass statement for
   D(1) = 2^n - 3^k at coprime window pairs -- a definite share of
   ln D(1) in prescribed prime classes, or a superpolynomial-in-k
   largest-prime-factor bound with extracted constants.
2. Consume the two-log margin side (Laurent's explicit theorem,
   instantiated on the door): it certifies beta0 -> 1 uniformly along
   the window, sharpening theta(g) for every g >= 2 without per-ray
   computation -- currently consumed nowhere on the proof path.
3. Compute the mirrored window's q0 by the same method if a consumer
   appears; deliberately not done while none exists.

## Research

Approaches and exploratory work concerning L80 are collected in
[[research/g0_cycles/primitive_part_effectivity_l80/_index|its research collection]].
