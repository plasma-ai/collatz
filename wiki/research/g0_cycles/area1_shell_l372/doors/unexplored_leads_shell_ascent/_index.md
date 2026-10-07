---
name: research/g0_cycles/area1_shell_l372/doors/unexplored_leads_shell_ascent
desc: |
  Dormant door: the recorded backlog of unexplored approaches to the
  depth-ladder / trade-calculus ground of the shell ascent -- the
  unit-depth excess problem, its posed carry lemma, two
  reformulations that open published literatures, and a
  counterexample-backed deformation fixture. Surveyed rows,
  never pushed past their first tests; exact identities re-verified
  by this door's evidence leg.
tags: []
sources: []
status: dormant
created: 2026-08-05T00:00:00Z
updated: 2026-10-07T20:59:08Z
---

# research/g0_cycles/area1_shell_l372/doors/unexplored_leads_shell_ascent

[[research/g0_cycles/area1_shell_l372/doors/_index|..]]

[[research/g0_cycles/area1_shell_l372/doors/unexplored_leads_shell_ascent/evidence/_index|evidence/]]: main.py: exact re-verification of every identity this door
records -- the CF ladder certification, the three unit-depth
reconstructions of rho_j (j <= 14), the two-term conductor
expansion (all r < j <= 13), and the peel identity at j = 8, 13.
Deterministic, stdlib only (uses gmpy2 when available); exit 0 =
green. Full run ~2-4 minutes; `--quick` stops at j <= 13.

***

**Status: dormant.** Nothing here is wrong; nobody has pushed. This
door is the shell ascent's recorded negative space on the depth-ladder
ground: rows judged worth the record, developed only through their
recorded first tests, and consolidated here so the judgments, the
exact verified kernels, and the proposed first tests survive. The
ground is the
[[research/g0_cycles/area1_shell_l372/doors/area_r_usable_depth_collapse/_index|area_r_usable_depth_collapse]]
door's frame rule (its bar item 3) and the
[[research/g0_cycles/area1_shell_l372/doors/bcz_gcd_upper_bound/_index|bcz_gcd_upper_bound]]
door's excess problem, in the vocabulary of
[[theory/g0_cycles/L618_depth_m_collapse_identity/_index|L618]] (the
depth-m collapse coefficients K_{r,j}, the conductors
D_j = 2^{p_j} - 3^{q_j}, the ladder weights rho_j). No entry is a
claim, no entry asserts a tier; where a computation is quoted it is
either re-verified by this door's `evidence/` (marked so) or carried
as recorded-only data. A push on any entry that produces independent
value graduates to its own claim per the anatomy.

## The unit-depth excess and the posed carry lemma

- **The unit-depth chart (identities re-verified by `evidence/`).**
  The unit conductors D_0 = -1, D_1 = 1, D_2 = -1 make depth r = 2
  universally gcd-clean (gcd(K_{2,j}, D_j) = gcd(D_2, D_j) = 1 for
  every j -- L618(iii) with |D_2| = 1), with exact reconstructions
  rho_j = 2 K_{0,j} - D_j = D_j + 8 K_{1,j} = 2^9 K_{2,j} - 7 D_j
  (re-verified j <= 14) and the two-term conductor expansion
  D_j = K_{r,j} D_{r+1} + B_{r+2} K_{r+1,j} D_r (re-verified at
  all pairs r < j <= 13; B_n = 2^{a_n p_{n-1}} as in
  L618's recurrence). At j = 14 the (14,11) wall of 125,771 excess
  bits collapses to 46 bits at r = 2 (the fixture on
  [[theory/g0_cycles/L618_depth_m_collapse_identity/size_law_addendum|L618's
  size-law addendum]]), and by
  [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] the
  unit-depth excess is <= 14.3 log2 q_j + O(1) bits at EVERY level --
  the open Archimedean clause is a LOG-scale cancellation problem at
  the right depth. The catch, recorded-only measurement: the
  unit-depth form is trade-inert (0 of the 113 monomials of
  2^9 K_{2,8} admit the one-step lattice trade in either direction;
  113 is the classical continuant of the digits a_4..a_8), and trade
  room grows with |D_r| exactly as excess does -- the frame rule is
  the optimum of the two-column ledger the addendum's M-formula
  records. Consistent with the addendum's F-cap: at r = 2,
  F <= b_2 = 9 bits, so at least 37 of the 46 unit-depth excess bits
  at the (14,11) level need genuine CANCELLATION -- which the flat-form row
  below quantifies as a three-distance quantized supply, two independent
  derivations agreeing.
- **The deformed-Ostrowski carry lemma (the posed sub-problem of
  this ground).** The peel identity rho_j = 32 D_j +
  39 * 2^16 K_{3,j} + 5 K_{2,j} (re-verified j = 8, 13 by
  `evidence/`) is the prototype exact
  trade quantum; iterated, it is a deformed Euclidean/Ostrowski
  digit extraction. What must exist: a carry lemma for that
  extraction. [[../library/ostrowski_1922_hamburg/ostrowski_numeration|Classical Ostrowski numeration]]
  (Rockett-Szusz; Berthe) proves exactly the needed digit-bound
  shape by positivity induction from a three-term recurrence +
  positivity + a Wronskian -- ALL of which have exact deformed
  counterparts in-corpus
  ([[theory/g0_cycles/L337_necklace_gcd_package/_index|L337]](N1), the
  A_n/B_n positivity, L618(i)); the deformed carries are
  2-3-monomial-weighted where classical carries are +-1, and
  bounding them needs the corpus theta/gap apparatus -- no published
  theorem does this step. Caution: Ostrowski 1922 is carded with its
  representation (display (1), p. 78) and digit bound (p. 80) claims
  checked on the page images, uniqueness and the carry rule still read
  only in the Allouche-Shallit carrier (Theorem 3.9.1, p. 106); the
  proof-route description here (three-term recurrence + positivity +
  Wronskian) is not checked against any print; the held carrier's
  proof runs through the inequality (3.33); Rockett-Szusz and Berthe
  2001 are not held. Fence honesty: this pose answers the
  area_r door's cut/wrap obituary at its stated reopen clause
  (H_n-geometric subsums align 3-exponents at every scale,
  cut-free) rather than dodging it -- the first mechanism on record
  to do so. First test: state the carry lemma at one level and check
  the positivity induction's base case exactly.

## Reformulations (direction and bridge stated per the anatomy)

- **The flat-form reformulation (unit-depth flat S-unit
  equivalence).** At unit depths the whole R-defect collapse is a
  coefficient-+-1 flat S-unit sum: rho_j = 8 K_{1,j} + D_j =
  512 K_{2,j} - 7 D_j (the same reconstructions as above;
  re-verified by `evidence/`). Direction: "flat-form
  non-divisibility" is EQUIVALENT per level to the R-defect
  exclusion; bridge = the identities + L618(i) + the floor t_0,
  audit open. The cancellation NEED is
  ~(log2 q_j + log2 q_{j+1} - b_2) bits and its SUPPLY is quantized
  in <= deficit_j-bit units by three-distance -- the one place the
  effective irrationality measure quantifies BOTH sides of a mechanism.
  Opens the flat-S-unit / three-distance literature with the
  Bajpai-Bennett obstruction honestly bypassed (the object now
  genuinely has unit coefficients, which is what that obituary said
  was missing). Statement-strength honest: the row claims the
  need/supply arithmetic, NOT that the cancellation exists. First
  test: the three-distance c-spectrum feasibility computation.
- **The toric frame grammar.** The trade calculus IS reduction
  modulo the binomial lattice ideal (x^{p_j} - y^{q_j}) in Z[x,y];
  one-step trades are the binomial reduction moves. Direction:
  equivalent per shell component, bridge cost zero by
  construction. Opens the Eisenbud-Sturmfels / Graver-basis
  literature on the frame rule -- canonical normal forms, finite
  move bases, termination/confluence on bounded windows: the
  missing formal grammar of the area_r door's bar item 3. Imports
  NO size bound (it makes the size clause well-posed, never proves
  it). First test: compute a Graver basis of the ideal on one
  bounded window and compare its moves against the frame rule's
  admitted trades.
- **The x0 tower reformulation (the mirror duality).** Per-cell
  realized-cycle form of L526 as windowed class avoidance at fixed
  shallow conductors (direction: equivalent per cell given L2
  (tier 1) and the window rows (read live from `wiki/lemmas.md`);
  outward bridge = the finite-orbit lemma; rides the
  [[research/spine_potential/no_nontrivial_t_cycles_l526/routes/x0_pin_sieve/_index|x0_pin_sieve]]
  route). The duality worth the record: the area_r door's UC_mS
  wants a small representative to EXIST, while
  [[theory/g2_divergence/L568_coset_minimum_reduction/_index|L568]]'s
  center gate wants small representatives NOT to exist -- one
  family, two windows, opposite quantifiers; a repulsion increment
  obtained for either side serves the other. Adjacent ground:
  [[research/g0_cycles/area1_shell_l372/leads/four_term_window_bridge/_index|the
  four_term_window_bridge lead]] carries the same conductor-family
  bridge without the quantifier mirror.

## Negative space and standing fixtures

- **The q-deformation fixture (counterexample-backed).** NO
  monomial substitution carries the q-deformed-rationals program
  (MGO and successors) onto K_{r,j}: the diagonal specialization
  K(q,q) has sparse {0,1} non-AP support (recorded exact data: at
  window (2,5), 7 monomials with gap set {3,4}; at (3,7), 23
  monomials, degree 169) while every digit-level q-continuant is
  dense with multiplicities -- the q-program is the rank-1 shadow
  and forgets exactly the resonance direction defining |D_j|.
  Standing fixture: any future two-variable-deformation proposal
  must reproduce sparse {0,1} non-AP support -- a one-afternoon
  support test per published definition. Named close-outs:
  Bapat-Becker-Licata left/right q-rationals and the
  arXiv:2607.22308 two-parameter family, tested at windows (2,5)
  and (3,7). Until a close-out runs, the fixture stands as
  recorded.
- **The bounded-depth endpoint hint (design constraint for the
  area_r bar items 3-4).** Hunt the fixed-coefficient bound at
  BOUNDED depth only: at m = 3, L618(iv)'s closed form is a
  TWO-term object (3^{q_{j-2}+q_{j-3}} H_j H_{j-1} plus one power of
  2) whose normalized rows could admit a fixed
  comparison of the (R)-style; any bound must survive large-a
  levels (the (14,11) near-miss is a depth-3 site with a_14 = 55).
  Consistent with the recorded depth-3 both-legs data.
- **The explicit-modulus Skolem program.** The local-global Skolem
  method at explicit moduli, re-targeted at the two-defect stratum
  (the [[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|two_defect_frontier]]
  door's residue). Judged worth a note, with its bridge estimated in a
  source no longer carried -- flagged reconstruction-owing: the
  estimate must be re-derived before anything is built on it.
- **The four-term bridge aim flag.** The
  four_term_window_bridge lead's object was flagged as needing an
  aim correction before it is pursued; the correction itself is
  reconstruction-owing (not carried). The
  [[research/g0_cycles/area1_shell_l372/doors/two_defect_frontier/_index|two_defect_frontier]]
  door records two of the lead's premises as unsupported: the
  collapsed two-defect object is not a fixed-coefficient 4-term
  S-unit equation under any normalization found, and the
  92.8/76.0-percent closure pair (hence the lead's 7.2/24.0-percent
  open strata) has no runnable derivation. The flag survives so the
  lead is re-audited before any push rather than pursued as filed.

**What would change this door.** Any entry pushed past its first
test either dies (record the kill here or as its own walled door)
or produces an object that graduates to its own claim -- the carry
lemma and the flat-form bridge are the two entries whose landing
would immediately reshape the area_r and BCZ doors. Until then
the door stays dormant: the judgments above are survey judgments,
and no deeper standing is asserted.
