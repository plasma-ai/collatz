---
name: theory/g0_cycles/L73_divisor_lattice_structure
desc: |
  L73 (divisor-lattice structure): any prime p dividing any member of
  {2^n - 3^k} is coprime to 6, and the family's divisibility by p is
  exactly a rank-2 lattice L_p with Z^2/L_p isomorphic to
  H = <2,3> <= F_p^*, of lattice index [Z^2 : L_p] = |H| =
  lcm(ord_p 2, ord_p 3) dividing p - 1; order link and
  Legendre parity constraints. Sign-blind input skeleton for the
  cycle-equation window. Proved; map: cycle-equation side.
tags: []
sources: []
id: L73
statement: |
  Let n, k >= 1 be integers, D := 2^n - 3^k (never zero), and let p be
  any prime dividing D. Then: (i) p does not divide 6; (ii) 2^n = 3^k
  (mod p); (iii) L_p := {(u, v) in Z^2 : 2^u 3^v = 1 (mod p)} is a
  rank-2 sublattice of Z^2 with Z^2/L_p isomorphic to H := <2, 3> <=
  F_p^*, of index [Z^2 : L_p] = |H| = lcm(ord_p 2, ord_p 3), a divisor
  of p - 1; (iv) for ALL integers a, b >= 0: p | 2^a - 3^b iff
  (a, -b) in L_p; (v) ord_p(2)/gcd(n, ord_p 2) =
  ord_p(3)/gcd(k, ord_p 3); (vi) (2|p)^n = (3|p)^k (Legendre symbols),
  so n even & k odd forces p = +-1 (mod 12), n odd & k even forces
  p = +-1 (mod 8), and n odd & k odd forces p = +-1 or +-5 (mod 24).
  [map: cycle-equation side -- pure arithmetic, no dynamical map
  enters; the facts feed shortcut-T cycle windows through the cycle
  equation x_min * D = rho, which every consumer names per part.]
status: proved
tier: 0
lean: Collatz.L73.claim
depends_on: []
created: 2026-07-23T16:32:49Z
updated: 2026-10-07T19:14:47Z
---

# theory/g0_cycles/L73_divisor_lattice_structure

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L73_divisor_lattice_structure/_proof|_proof]]: Proof of L73 (divisor-lattice structure): elementary group theory in
F_p^* (first isomorphism theorem for the exponent lattice, cyclicity
for the lcm index) plus quadratic reciprocity's supplementary laws
for the Legendre case table.

[[theory/g0_cycles/L73_divisor_lattice_structure/evidence/_index|evidence/]]: Machine evidence for L73: all six parts re-checked at every prime of
every |D| on the grid n <= 40, k <= 25 (complete factorizations,
exact arithmetic), with a fundamental-domain point count certifying
the lattice index wherever ord_p(2) * ord_p(3) <= 2 * 10^5.

***

**Significance.** This is the input skeleton of the divisor-lattice band:
every later statement about primes of D = 2^n - 3^k stands on these six
facts. The structural heart is (iv): a single prime p constrains the ENTIRE
doubly-indexed family at once — the set of pairs (a, b) with p | 2^a - 3^b
is one fixed rank-2 lattice slice, rigid and fully explicit once ord_p 2,
ord_p 3, and one relation are known. In a cycle window (a thin cone around
the direction (log2 3, 1); L3, the cycle product identity, gives the exact
form), a fixed prime can therefore meet the window only where its lattice
meets a very thin cone — the counting consequences are developed in L79,
the per-prime window collinearity claim, and the per-prime valuations along
rays in [[theory/g0_cycles/L76_ray_padic_rigidity/_index|L76]]. The Legendre
constraint (vi) chains with the forced prime classes of
[[theory/g0_cycles/L74_forced_prime_classes/_index|L74]]: at a forced prime the
case table converts one symbol value into the other. The same table
serves a fence read far from this band: -1 lies in <2> mod p exactly
when ord_p(2) is even (-1 is the unique involution of F_p^*), and
(2|p) = -1 forces that — so the case table evaluates, one-sidedly and
prime by prime on this family, the subgroup fence
[[theory/wall/wallk/L273_anchored_census_transport/_index|L273's
anchored-census transport runs through (-1 in <2> mod q^r)]] and the
twin-split criterion of
[[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568's TWIN
DICTIONARY clause at S-unit conductors]].

**Convention.** The statements are pure arithmetic about the integers
D(n, k) := 2^n - 3^k; no dynamical map enters. They reach cycles only
through the cycle equation of the shortcut map T (L2, the cycle equation
admissibility claim): a positive T-cycle of period n with k odd steps,
rotated to start at its least element, satisfies x_min * D = rho with rho
a positive integer determined by the cycle word, so D | rho and every
prime here divides rho.

**Sign discipline.** Everything on this page is sign-blind in D by design:
the facts hold for any prime of any nonzero member, either sign. This is an
input page; no exclusion is fed. Any consumption argument built on these
facts must introduce the sign of D explicitly — the sign-sensitive residue
profile lives in [[theory/g0_cycles/L74_forced_prime_classes/_index|L74]].

**How to verify.** [_proof.md](_proof.md) is self-contained elementary group
theory and quadratic reciprocity. `evidence/main.py` re-checks every part
on the full grid 1 <= n <= 40, 1 <= k <= 25, for every prime of every |D|
(complete factorizations, exact arithmetic only), including a
fundamental-domain point count certifying the lattice index wherever
ord_p(2) * ord_p(3) <= 2 * 10^5.

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md);
machine evidence green. The declaration named in the `lean:` field,
`Collatz.L73.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins are retained for its module, and no independent
whole-statement fidelity audit of that declaration is retained (no report, grade
or decision record naming its subject date, paths, scope and verdict). The
mod-p^2 lifting refinement (Wieferich-type dichotomy per prime) is recorded as a
dormant door, not developed. Author-recorded (tier 0): no independent
verification record (subject date, scope, verdict) is retained under
`evidence/verify/`; the standing rests on the proof, evidence and Lean
declaration named here.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the divisor-lattice wall's opening: the exact rank-2 lattice
structure of the family's divisibility, the sign-blind skeleton the band
builds on]].

## Roadmap

- [x] Proved: all six clauses by self-contained group theory and
  quadratic reciprocity; machine evidence green on the full grid
  n <= 40, k <= 25 with complete factorizations.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject date, paths, verdict) and
  a distinct grader's grade retained under `evidence/verify/`.
- [ ]
  [[research/g0_cycles/divisor_lattice_structure_l73/doors/mod_p2_lifting/_index|mod_p2_lifting]]
  (dormant): the mod-p^2 lifting lattice and its Wieferich-type dichotomy per
  prime, recorded but not developed.

**Next:**

1. Open the mod-p^2 door when a consumer needs global p^2-density
   (squarefree-type inputs to size or counting arguments); the band's
   current consumers use per-ray valuations (L76) instead, so the door
   stays dormant until one appears.

## Research

Approaches and exploratory work concerning L73 are collected in
[[research/g0_cycles/divisor_lattice_structure_l73/_index|its research collection]].
