---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/order_coupling_law
desc: |
  Candidate order-coupling lemma with short proof: for every divisor
  m > 1 of |2^A - 3^K| coprime to 6, the reduced orders P/g and R/g
  divide A and K respectively -- equivalently the relation lattice
  at m lies in the rectangle p'Z x r'Z.  Composed against the
  repaired order-import frame and the relation-desert lattice as a
  divisibility constraint, with the ord_D(2) > 10^7 one-cell
  certificate at (1054,665).  Structure not control: +1-blind by
  construction, declared.  Lead language throughout.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-31T13:10:00Z
updated: 2026-10-07T20:48:59Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/order_coupling_law

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/order_coupling_law/evidence/_index|evidence/]]: One orchestrating driver over util/ legs: the law-compliance
check on every local-prime row exposed by the factor-aware
calibration transcript held under assets/, the four relation witnesses,
the p=37 out-of-sample block, the exact 22-block/8-conductor spine
battery carrying the support-table corrections, and the independent
100-block product certificate for ord_D(2) > 10^7 at (1054,665).

***

**Status: open.**  Design input for the order-import frame on this
claim's ladder, recorded at claim level; the frame's pages do not yet
consume it.

**The law (candidate lemma, proof inline).**  Let m > 1 divide
|2^A - 3^K| with gcd(m, 6) = 1.  Put P = ord_m(2), R = ord_m(3),
g = gcd(P, R), p' = P/g, r' = R/g.  Then p' | A and r' | K.  Proof:
2^A = 3^K (mod m), so 2^{AR} = (3^R)^K = 1 (mod m), hence P | AR;
canceling g and using gcd(p', r') = 1 gives p' | A.  Symmetrically
3^{KP} = 2^{AP} = 1 (mod m) gives r' | K.

**The composition — a rectangle constraint on the relation lattice.**
For any (a, b) with 2^a 3^b = 1 (mod m): raising to R gives P | aR
hence p' | a, and raising to P gives r' | b.  So the law, which is the
case (a, b) = (A, -K), extends to the whole relation lattice:

    Lambda_m subset p'Z x r'Z

— the relation lattice of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/relation_desert_reformulation/_index|relation_desert_reformulation]]
lies in a computable rectangle at every conductor divisor.  All four
committed off-line witnesses of that page satisfy both the exact
relation and both divisibilities (machine-checked here).  This is
structure, not a short-relation exclusion: the rectangle constrains
WHERE off-line relations can sit, it excludes none.

**What it serves.**  The repaired frame of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/periodic_conductor_order_import/_index|periodic_conductor_order_import]]
— the unsatisfiable-display proof, the repaired demand
ord_{M_pi}(2^S) > 2^Delta ceil(M_pi/2^S), and its per-(pi, r)
disjunction — quantifies order-clause demands class by class; the law
pins each class's order pair to a rectangle computable from (A, K)
alone, entering the disjunction's phase-cover and size-demand clauses
as a free constraint.  On the
[[research/g2_divergence/coset_minimum_reduction_l568/routes/factor_aware_two_clause_repose/_index|factor_aware_two_clause_repose]]
route it is the same instrument family as the Pocklington
tower-certificate leg (order certification without factorization of
the cofactor), and it bears on the X_d cap ask from the order side.

**Support (exact, executed scope).**  The law holds on all 22
prime-power blocks across the eight nondegenerate spine conductors and
on all eight whole conductors; two support-table corrections are
carried by the evidence (at (8,5) mod 13: ord_13(3) = 3, not 12; 22
blocks, not 20 — neither affects the law: 12/gcd(12,3) = 4 | 8 and
3/gcd(12,3) = 1 | 5).  All 20 local-prime rows exposed by the
factor-aware calibration transcript held under `evidence/assets/` pass
with independently certified orders.  Out of sample at (1054,665): the factor 37 has
orders (36, 18) and reduced pair (2, 1), dividing (1054, 665).

**The one-cell order certificate.**  At (1054,665),
gcd(D, 2^36 - 1) exposes 37 with exact 2-order 36, and the residual
1035-bit cofactor has NO prime factor of 2-order <= 10^7: hence
ord_D(2) > 10^7 at that rung, double-certified (induction sweep plus
an independent 100-block product verifier; the independent leg re-runs
from this folder).  This raises the provable deep-onset at the frontier
rung; scope honest — one conductor, cofactor unfactored, no
ladder-uniform floor.

**Scope limitation (loud).**  The order-import page's census exposes
the aggregate counts — 41 of 115 reduced-conductor classes killed, 15
order-hopeless — but the individual class rows exist upstream only at
runtime.  The evidence here law-checks every COMMITTED object and
claims no object-by-object check of the 115-class census; a
reproducible row export from the upstream census is still needed, and any
composition at class level waits on it.

**Structure, not control.**  The law is +1-blind by construction,
declared: it constrains order pairs and relation lattices, it bounds
no windowed minimum and spends nothing at any sign-site.  No anchored
effective engine enters anywhere in the lead or its evidence.

**What would sharpen it.**  (i) The 11-cell gcd-sweep extension of the
one-cell certificate along the recorded ladder; (ii) the class-level
composition once upstream row exports exist — whether the rectangle
forces any of the order-hopeless classes structurally; (iii) whether
the reduced pair (p', r') = (gcd-normalized turn quotient) identifies
the ladder-step closure's turn quotient at every rung, as it does on
the probed record.
