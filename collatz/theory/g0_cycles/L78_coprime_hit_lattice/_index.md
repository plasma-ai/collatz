---
name: theory/g0_cycles/L78_coprime_hit_lattice
desc: |
  L78 (coprime hit lattice; map-free mod-p algebra on the
  cycle-equation side): at a coprime hit p | 2^n - 3^k, (n, -k) is
  primitive in the exponent lattice L_p; H = <2,3> mod p collapses to
  <2^s 3^t> for ANY Bezout complement, of order
  |H| = lcm(ord_p 2, ord_p 3) = [Z^2 : L_p]; the hit order divides
  gcd(ord_p 2, ord_p 3); every nonzero lattice vector yields a
  positive integer < 6^max of one of two shapes; covol = |H|,
  lam1*lam2 in [|H|, (4/pi)|H|], sup-norm lam1 <= floor(sqrt(|H|)).
  Proved.
tags: []
sources: []
id: L78
statement: |
  Coprime-hit lattice package. Map convention: map-free Diophantine
  input on the cycle-equation side -- no dynamical map enters. The
  objects, per L73 (the divisor lattice structure), are
  D(n, k) = 2^n - 3^k, the exponent lattice
  L_p = {(a, b) in Z^2 : 2^a 3^b == 1 (mod p)} with evaluation map
  phi(a, b) = 2^a 3^b, and H = H_p = <2, 3> <= F_p^x. Terminology
  (binding): "index" for L_p always means the LATTICE index
  [Z^2 : L_p], which equals |H|; never the index (p - 1)/|H| of H in
  F_p^x. Let p be a prime with p | D(n, k) for some n, k >= 1 with
  gcd(n, k) = 1 (hence p does not divide 6). Then:
  (i) (primitivity) (n, -k) lies in L_p and is a primitive vector of
  Z^2 -- not an integer multiple m*w, m >= 2, of any w in Z^2 -- and
  a fortiori primitive in L_p.
  (ii) (explicit generator) For ANY Bezout complement (s, t) in Z^2
  with n*t + k*s = 1: H = <2^s 3^t>, and
  ord_p(2^s 3^t) = |H| = lcm(ord_p 2, ord_p 3) = [Z^2 : L_p].
  (iii) (hit-order link) m := ord_p(2^n) = ord_p(3^k) satisfies
  m = ord_p(2)/gcd(n, ord_p 2) = ord_p(3)/gcd(k, ord_p 3), and
  m | gcd(ord_p 2, ord_p 3).
  (iv) (relation shapes) Every nonzero (a, b) in L_p yields a
  positive integer divisible by p and < 6^s with s = max(|a|, |b|),
  of exactly one of two shapes: mixed sign (a*b <= 0),
  p | |2^|a| - 3^|b|| (nonzero); same sign (a*b > 0),
  p | 2^|a| 3^|b| - 1.
  (v) (geometry) covol(L_p) = [Z^2 : L_p] = |H|; the Euclidean
  successive minima obey |H| <= lam1(L_p)*lam2(L_p) <= (4/pi)*|H|;
  in the sup norm lam1 <= floor(sqrt(|H|)), i.e. L_p contains a
  nonzero (a, b) with max(|a|, |b|) <= floor(sqrt(|H|)), which by
  (iv) exhibits p dividing a nonzero positive integer
  < 6^floor(sqrt(|H|)). Consequently, if the hit vector (n, -k) is
  not lam1-realizing, a strictly shorter nonzero relation vector
  exists; if it is lam1-realizing, lam2 >= |H|/||(n, -k)||.
  Scope: the coprimality gcd(n, k) = 1 is used exactly in (i) and
  (ii); clauses (iv) and (v) need no hit and no coprimality and hold
  for every prime p not dividing 6.
status: proved
tier: 1
depends_on: [L73]
created: 2026-07-23T16:45:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L78_coprime_hit_lattice

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L78_coprime_hit_lattice/_proof|_proof]]: Proof of L78 (coprime hit lattice): primitivity of the hit vector,
the Bezout-generator collapse of H = <2,3> mod p with
ord = |H| = lattice index, the hit-order link through the cyclic
subgroup lattice, both relation shapes with the 6^max size bound,
and the covolume/successive-minima geometry with the closed-body
Minkowski step made explicit.

[[theory/g0_cycles/L78_coprime_hit_lattice/evidence/_index|evidence/]]: Machine evidence for L78: every coprime hit in range checked for
the Bezout-generator collapse (several complements per hit), the
order/index identities, the hit-order link, and the lam1-dichotomy;
every prime not dividing 6 gets a from-scratch Hermite basis of
L_p, exact successive minima checked against the
Hadamard/Minkowski bounds (certified rational pi), a sup-norm
witness, and relation-shape checks with the 6^max bound; mutation
legs prove the checker's teeth.

***

**Significance.** L78 is the dictionary of the divisor-lattice band:
it translates between the group theory of H = <2, 3> mod p, the
geometry of the exponent lattice L_p, and explicit small integers
divisible by p. At every coprime hit the a-priori two-generator
subgroup H collapses to a single constructive generator 2^s 3^t --
any Bezout complement works -- whose order is the lattice index
[Z^2 : L_p] = |H| (never the group-theoretic index (p - 1)/|H|; the
terminology rule in the statement is binding on every consumer).
Clause (iv) is the translation lattice-vector-to-integer-relation:
short vectors of L_p are small integers divisible by p, in exactly
one of two shapes. Combined with the Minkowski bound of (v) it says
every prime p (not dividing 6) with small |H| divides a small
explicit integer -- less than 6 to the power floor(sqrt(|H|)) -- and
the lam1-dichotomy makes the hit vector itself either the shortest
relation or the reason all other relations are long (lam2 >=
|H|/||(n, -k)||): a large index forces the hit relation to be
essentially the only short one. Clause (iii) caps the order of the
common value 2^n = 3^k mod p by gcd(ord_p 2, ord_p 3), uniformly in
(n, k). The quantitative consumer is
[[theory/g0_cycles/L79_per_prime_window_collinearity/_index|L79]], the
per-prime window collinearity, which runs (iv) and (v) against the
window cone. L78 itself feeds no exclusion: it is sign-free
structure input (the sign of D never enters), so any exclusion built
on it must source its sign-dependence elsewhere.

**How to verify.** Re-derive the five clauses against
[_proof.md](_proof.md): (i) is coprimality plus membership; (ii) is a
determinant-one change of basis pushed through the evaluation map;
(iii) is the cyclic power-order formula plus the uniqueness of
cyclic subgroups per order; (iv) is a four-way sign split with
unique factorization for nonvanishing; (v) is the sublattice-index
plus Hadamard lower bound, Minkowski's second theorem, and
Minkowski's first theorem in its closed-body form (the equality
boundary matters and the proof records why). Then run
`python3 evidence/main.py --quick` (~0.05 s) or in full mode (no
flag, ~0.1 s): it enumerates every coprime hit with p < 300, n, k < 40
(quick) or p < 800, n, k < 60 (full), checks the Bezout generator
and order identities over several complements per hit, the
hit-order link both ways, and the lam1-dichotomy; independently, for
every prime p not dividing 6 in range it builds a Hermite-form basis
of L_p, verifies covol = |H|, computes the exact successive minima
by Lagrange-Gauss reduction (which provably attains both minima in
dimension 2), checks |H| <= lam1*lam2 <= (4/pi)|H| — the lower
inequality in pure integers, the upper against the certified
rational bound pi < 355/113 — finds a sup-norm witness within
floor(sqrt(|H|)), and verifies every box relation vector against
(iv) including the 6^max size bound; mutation legs confirm the
checker's teeth.

**Standing.** Proved. Holding at tier 1: an independent fresh-context
refutation review — clause (v) certified as a pure lattice fact
over all 74,309 sublattices of Z^2 of index <= 300, every prime
800 < p < 2000 (disjoint from the evidence range) swept with
exhaustive Bezout solution families, and the closed-body Minkowski
argument re-derived at the exact equality boundary — failed to refute
the claim. Two registry reconciliations from the source
corpus are recorded here. First, the registry row carried no
dependency line, but every clause consumes
[[theory/g0_cycles/L73_divisor_lattice_structure/_index|L73, the divisor
lattice structure]], load-bearingly -- the conventions L_p, phi, and H are
L73's, membership (n, -k) in L_p at a hit is L73's clause (iv), the
identity |H| = lcm(ord_p 2, ord_p 3) = [Z^2 : L_p] is L73's clause
(iii), and the power-order formula is L73's clause (v) -- so L73 is
listed as a dependency; the omission was a row defect, not a
mathematical one. Second, the source registry carried an earlier
duplicate fold of this same lemma under a distinct id (L60) at a
lower tier; the registry's own canonicality ruling marked the L78
row canonical and the duplicate retired, ids never reused, and the
statements were verbatim-identical -- so this page is the unique
rewrite and no separate claim exists for the retired id. The scope
note is exact: coprimality enters only through the Bezout equation
n*t + k*s = 1 behind (i) and (ii), while (iv) and (v) are
unconditional lattice facts, which is what lets downstream counting
apply them to arbitrary pairs of hits. The evidence computes the
successive minima exactly (dimension-2 reduction attains them), so
the geometry bounds are verified as identities on every prime in
range, not sampled. No Lean declaration for this claim exists in
this tree. No record of that verification (revision, scope, verdict)
is retained in this repository; the tier rests on this card's
assertion until a record is filed under `evidence/verify/` or the tier
is revised.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim in the divisor-lattice wall: the coprime-hit dictionary packaging
the interface between the exponent lattice and the group generated by 2
and 3]].

## Roadmap

Closed -- nothing open; a finished dictionary claim whose quantitative
consumer is L79, the per-prime window collinearity.

- [x] Proved: all five clauses, with the closed-body Minkowski step
  made explicit; machine evidence green with exact successive minima
  on every prime in range.
- [x] Holding at tier 1: an independent fresh-context refutation
  review (74,309 sublattices, the disjoint prime range 800-2000,
  the equality boundary re-derived) failed to refute.
- [x] Registry reconciliations recorded: L73 listed as the load-bearing
  dependency, and the duplicate id (L60) retired with this page
  canonical.
