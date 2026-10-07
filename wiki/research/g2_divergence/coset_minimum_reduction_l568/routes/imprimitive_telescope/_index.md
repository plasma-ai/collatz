---
name: research/g2_divergence/coset_minimum_reduction_l568/routes/imprimitive_telescope
desc: |
  Open route on the composite-cell structure of the deep-regime
  census: at imprimitive S-unit conductors the diagonal subgroup
  factors through a generalized-CRT fiber product, and the census
  law fails there by exact witness.  The surviving statement is the
  fiber-product identity itself; the posed sub-problem is uniform
  control of the compatibility fiber or the primitive-rung law.
  Also carries the pairing-gcd lemma and the genesis record
  refuting rough-root value-inheritance at recorded scope.
tags: []
sources: []
status: open
created: 2026-07-31T09:00:00Z
updated: 2026-10-07T20:51:23Z
---

# research/g2_divergence/coset_minimum_reduction_l568/routes/imprimitive_telescope

[[research/g2_divergence/coset_minimum_reduction_l568/routes/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/routes/imprimitive_telescope/evidence/_index|evidence/]]: One self-contained exact probe: the full 47,532-value deep census
at (130,82) with its two-root refutation and the block-mutation
check of the fiber-product identity, plus the (110,66) root
memberships; the exhaustive 1,023,613-value scan re-runs from
util/.  main.py pins the recorded verdicts.

***

**Status: open.**  A route on the composite-cell face of the surviving
question of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/zone_ii_statement/_index|zone_ii_statement]]
-- bound N^II in the deep regime -- at the cells where the
finite-alphabet census law of
[[research/g2_divergence/coset_minimum_reduction_l568/routes/extreme_deep_finite_alphabet/_index|extreme_deep_finite_alphabet]]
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

**The pairing-gcd lemma -- which primes two cells can share.**
For any two cells (A,K), (A',K') on the map's frame and any odd prime
p dividing both D = |2^A - 3^K| and D' = |2^{A'} - 3^{K'}|: reducing
both relations mod p gives 2^A === 3^K and 2^{A'} === 3^{K'}, so
ord_p(2) divides |AK' - A'K| whenever the 3-sides are eliminated
against each other -- five lines of order bookkeeping pin exactly
which primes CAN be shared between two cells a priori, from
(A,K), (A',K') alone: the divisors of 2^Delta - 1, Delta =
|AK' - A'K|.  Consequences carried here: (i) where Delta = 1 no prime
can be shared, so the lemma proves D and D' coprime -- this holds for
every adjacent pair of cells on the spine from (3,2) through (401,253),
so the two-block composite D_k * D_{k-1} of the Q-8 boundary
identity above is a coprime fiber-product modulus by theorem; where
Delta > 1 the lemma leaves a finite list of candidate primes to check,
and a non-adjacent composite need not be coprime: D = 5 at (5,3)
divides D at (27,17) = 5*71*14303 (Delta = 4, ord_5(2) = 4) and D at
(233,147) (Delta = 36); the doubled cell's blocks D_1 and C are coprime
by the separate fact that gcd(2^65 - 3^41, 2^65 + 3^41) divides 2;
(ii) the lemma lawfully predicts the
recorded shared-structure phenomena (7^3 dividing D at (149,94)
against 7 | D_7) and forbids others (no common factor of D_8 and
7153).  It is +1-blind order bookkeeping, declared, in the same genre
as the order-import frame of
[[research/g2_divergence/coset_minimum_reduction_l568/leads/order_coupling_law/_index|order_coupling_law]]
(cited, not duplicated).

**The across-rung genesis question -- settled at recorded scope.**
Whether the census law's measured failures INHERIT their values from
earlier rungs is decided negatively on the whole recorded record, by
two complementary exact results:

- *Freshness.*  Every informative prime factor (> 31) of every
  recorded plus-sign rough root -- 463, 653, 149, 173, 181 -- is
  tower-fresh
  over the entire recorded direction inventory: it divides no recorded
  conductor, no complement block 2^{A_i} + 3^{K_i}, and no tower layer
  <= 42 over any recorded direction strictly below its cell (exact
  minimum depths 154, 163, 37, 43, 12).  Small-prime coincidences
  (65 = D_1 * D_2; the defect-letter presentations of 17787 and
  180999) are carried entirely by primes <= 31, whose lattices have
  index <= 30 in Z^2 and hit some recorded cell with near-certain
  null probability -- no informative bornness among them.  The twin
  roots 1663 at (233,147) and 7451 at (317,200), both prime and
  recorded on the finite-alphabet route's census, are not in the
  scanned list, and their freshness is not recorded.
- *Membership.*  The last live across-rung mechanism -- rough roots as
  compatible members of <2> at predecessor conductors, +-y*3^a in <2>
  at D_j, the fiber-product identity read at the across-rung composite
  D_k * D_j (coprime at each of the battery's nine pairs) -- is
  refuted at recorded
  scope: the pre-registered 3x3 battery (463 at (149,94) against its
  three predecessors; 4571 at (233,147); 17787 at (317,200); both
  signs, all a below the predecessor's anchor exponent, exact
  Pohlig-Hellman local dlogs at committed factorizations) returns 0
  events in all 9 root-by-predecessor cells, with planted-member and
  planted-non-member controls passing at all five predecessor
  conductors and seeded 20-unit null cohorts at rates 0,0,0,1,1
  (sparse, consistent with the certified-outside controls).  The
  driver re-runs from util/across_rung_genesis_probe.py; outputs are
  never committed.

Together: rough-root genesis is PATTERNLESS at recorded scope -- the
across-rung reading of this route's identity is bookkeeping, not a
value-inheritance mechanism, and any residual-count consumer must
carry an exceptional-rung tolerance rather than a genesis cap.  What
alone would reopen the question: battery riders on fresh censuses
(per-root factorization, depth vectors, defect-word status,raw
membership at predecessors) beating the pinned null rates
(fresh-fraction ~75% for root primes near the recorded size,
membership ~2*s_3/index per conductor), or a pre-registered
dlog-alignment predicate read off the committed transport-multiplier
evidence -- raw membership demands are now known too coarse AND too
rare simultaneously to carry genesis.

**What landing would establish.**  Either branch of the posed sub-problem caps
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
fiber-product identity is stated at coprime block decompositions
(the pairing-gcd lemma proves coprimality only where Delta = 1, as at
adjacent rungs; elsewhere it is checked per split) and nothing is
claimed at non-coprime splits; the genesis refutation is a
recorded-scope statement -- nine cells, five witnesses, the stated
scan bounds -- never an all-rung theorem, and the freshness scan
covers a <= 400, b <= 252; no windowed minimum, inventory theorem,
divergence statement, or Collatz implication.
