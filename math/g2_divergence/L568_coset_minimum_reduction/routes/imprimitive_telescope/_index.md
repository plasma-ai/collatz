---
name: g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope
desc: |
  Open route on the composite-cell structure of the deep-regime
  census: at imprimitive S-unit conductors the diagonal subgroup
  factors through a generalized-CRT fiber product -- membership at
  each algebraic block plus dlog compatibility across blocks -- and
  the census law of the finite-alphabet route fails there by exact
  witness, with the compatibility leg mutation-verified
  load-bearing.  The surviving statement is the fiber-product
  identity itself; the posed sub-problem is uniform control of its
  compatibility fiber on the doubled/multiples family, or the
  primitive-rung law with the witnesses as boundary stones.  Lead
  language throughout.
tags: []
sources: []
status: open
created: 2026-07-31T09:00:00Z
updated: 2026-07-31T09:00:00Z
---

# g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope

[[g2_divergence/L568_coset_minimum_reduction/routes/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/routes/imprimitive_telescope/evidence/_index|evidence/]]: One self-contained exact probe: the full 47,532-value deep census
at (130,82) with its two-root refutation and the block-mutation
check of the fiber-product identity, plus the (110,66) root
memberships; the exhaustive 1,023,613-value scan re-runs from
util/.  main.py pins the recorded verdicts.

***

**Status: open.**  A route on the composite-cell face of the surviving
question of
[[g2_divergence/L568_coset_minimum_reduction/leads/zone_ii_statement/_index|zone_ii_statement]]
-- bound N^II in the deep regime -- at the cells where the
finite-alphabet census law of
[[g2_divergence/L568_coset_minimum_reduction/routes/extreme_deep_finite_alphabet/_index|extreme_deep_finite_alphabet]]
FAILS: imprimitive conductor pairs (A,K) = d*(A',K') with d > 1, where
D = |2^A - 3^K| factors algebraically and the census question becomes a
fiber-product question.

**The exact surviving statement -- the fiber-product identity.**  At a
composite cell whose conductor splits into coprime algebraic blocks
(at the doubled cell (130,82) = 2*(65,41): D = D_1 * C with
D_1 = 2^65 - 3^41 the base-cell conductor and C = 2^65 + 3^41 its
complement), membership of +-y in the diagonal subgroup <2> of
(Z/D)^* holds exactly when

1. +-y is a member at every block (locally at every prime-power part),
   AND
2. the local discrete logarithms agree on the common cyclic quotient of
   each pair of blocks -- dlog compatibility modulo
   gcd(P_1, P_C) for the block orders P_1, P_C.

The compatibility leg is load-bearing by exact mutation: over the
(130,82) deep census domain, block memberships alone admit 17 values
while the full identity admits exactly the 8 true members -- the
compatibility clause rejects 9 spurious values (evidence/main.py runs
the mutation).  This identity is what survives of the census law at
composite cells: the law's failure there is a statement about how the
compatibility fiber populates, never a collapse of the dictionary.

**The refutation record, exact and re-runnable.**  Deep census
convention (P = ord_D(2), v = ceil(log2 P), domain = odd
y <= (D-1)/2^v, both signs tested, chains grouped by the least power
of 3 lying in <2>):

- (130,82) = 2*(65,41): the plus census over all 47,532 domain values
  is exactly the 3^2-anchor chain {1, 9, 81, 729, 6561, 59049} together
  with TWO nonanchor roots 21903 and 91171; the twin census is empty.
- (110,66) = 22*(5,3): over all 1,023,613 domain values the plus census
  is exactly {1, 180999, 294849}; no proper power of 3 lies in <2>
  there (anchor exponent 66), so both nontrivial members are nonanchor
  roots -- again two on one sign.

Both cells refute the at-most-one-nonanchor-root law; both are
imprimitive, so the law's primitive/near-critical retreat (recorded on
the finite-alphabet route) is open, not settled.  The accident-budget
null recorded there predicts where the retreat should ALSO fail if the
record is structureless -- roughly 15-30 further primitive sign-cells --
and that battery is this family of censuses run cell by cell.

**Q-8 boundary identity -- where the fiber product docks.**  The same
composite-modulus structure carries the regime split recorded on the
door side of the ladder: a guarded-to-pinned band event at rung k is
the guarded regime of the COMPOSITE modulus D_k * D_{k-1} with balanced
residue lambda in {0, +-1} -- i.e., the band species of windowed demand
is itself a fiber-product membership statement at a two-block
composite, formally the d = 1 boundary of this route's object.  A
theorem controlling the compatibility fiber on the doubled/multiples
family controls the band event's arithmetic by the same mechanism; the
door itself is owned elsewhere and nothing here edits it.

**What landing buys.**  Either branch of the posed sub-problem caps
census failures at composite cells: (i) uniform control of the
compatibility fiber on the doubled/multiples family turns the
imprimitive failures into a counted, structured stratum -- the
telescope: base-cell census data transported up the multiples tower by
the identity; (ii) the primitive-rung law with gcd(A,K) = 1 explicit
restores the finite-alphabet route's cap on the primitive ladder with
the composite cells fenced off.  Through L568's fenced conditional
clause either outcome prices part of the extreme-deep fragment of the
windowed demand; no kill is claimed, and L568's inventory clause stays
exactly as its row fences it.

**Posed sub-problem.**  (i) Control the fiber product -- simultaneous
block membership plus dlog compatibility mod gcd of the block orders --
uniformly on the doubled/multiples family (2*(A',K'), and generally
d*(A',K') along the certified ladder), with the boundary stones
(16,17), (29,8), (130,82), (110,66); or (ii) prove the primitive-rung
census law with primitivity explicit, the two imprimitive witnesses
marking the hypothesis boundary.  Either statement is a child-sized
attack with exact, re-runnable calibration data.

**First probe.**  Run the deep census on the next multiples-family
cells along the certified ladder (3*(A',K') and the remaining doubled
cells within reach of the embedded-factorization pattern): if the
two-root failure recurs with block-structure regularity, branch (i) has
its data; if the multiples family exhausts without new roots, the
telescope statement sharpens to the two recorded witnesses.  The
engine and convention are pinned in evidence/main.py; each new cell
needs only its conductor's factorization and the p-1 tables.

**Lens.**  P-2's frame verbatim: completion pair on L568's
zero-run/valuation-exchange dictionary; the +1 enters as the non-S-unit
defect terms of the three-term relation.  The fiber-product identity
itself is +1-blind bookkeeping (declared): it moves membership
questions between moduli and prices no defect term.  The conclusion
class is divergence-only through L568's fenced clause; answerable to
the ghost and the almost-all/all gap, not the twin-transportability
form.  CV1-clean: CRT and counting structure only, no anchored
effective engine.

**What is not claimed.**  No theorem on any family; the two censuses
are exact finite data at two cells; the embedded prime factors are
product- and order-checked, not re-certified by a primality proof; the
fiber-product identity is stated at coprime block decompositions (the
recorded cells' blocks are coprime -- the evidence asserts it) and
nothing is claimed at non-coprime splits; no windowed minimum,
inventory theorem, divergence statement, or Collatz implication.
