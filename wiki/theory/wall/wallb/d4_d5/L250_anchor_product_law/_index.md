---
name: theory/wall/wallb/d4_d5/L250_anchor_product_law
desc: |
  L250 (anchor-product law): INTO-a chains of the charter (q, c)
  map over odd nonzero integers obey the anchored margin identity
  q^r v_0 = a 2^E - c rho(V); negation is a word-preserving
  bijection realizing (c, a) ~ (-c, -a); every inventory and
  attainment datum of the cell (q, r, c, a) depends only on
  s = c*a. At (3511^2, 2) the s = +1 cells are attained and the
  s = -1 cells are empty at every depth: the door-5 emptiness
  asymmetries are one law. Proved; map: charter family.
tags: []
sources: []
id: L250
statement: |
  Charter family at an odd prime power q with sign c in {+1, -1}
  (odd v maps to (q v + c)/2^e, e = nu_2(q v + c), full extraction;
  at (q, c) = (3, +1) this is the Syracuse map of the shared tools
  package), extended to the odd NONZERO integers. An INTO-a chain,
  a in {+1, -1}, is a realized forward orbit v_0 -> ... -> v_r = a
  with every value odd and nonzero. Words, E_i, E, rho(V), and
  bar_q(r) are as in the door-5 conventions block (L206); words in
  ORBIT order. Preliminaries: (SIGN CONFINEMENT) q v + c has the
  sign of v on odd |v| >= 1, so every value of an INTO-a chain has
  sign a — the INTO-1 positive inventory is exactly the a = +1
  case; (ANCHORED IDENTITY) on every realized INTO-a chain,
  q^r v_0 = a 2^E - c rho(V). THEOREM (anchor-product law). Set
  s := c*a. For every odd prime power q, r >= 1, c, a in {+1, -1}:
  (i) negation N(x) = -x intertwines the maps with the SAME letter,
  N(M_{q,c}(v)) = M_{q,-c}(N(v)), and maps realized INTO-a chains
  of (q, c) word-preservingly and bijectively onto realized
  INTO-(-a) chains of (q, -c); (ii) the bar rho(V) = bar_q(r) is
  attained at (q, r, c, a) iff there is E with
  2^E == s*bar_q(r) (mod q^r), iff u*_q(s) := -s(q-2)^{-1} mod q^r
  lies in <2> (Lemma B of L206 verbatim with c replaced by s);
  (iii) the final step is realizable iff there is e >= 1 with
  2^e == s (mod q); (iv) hence EVERY inventory/attainment datum of
  the cell (q, r, c, a) depends only on (q, r, s), the negation
  bijection realizing the equivalence (c, a) ~ (-c, -a) exactly.
  THE FOUR-CELL TABLE at (q, r) = (3511^2, 2), criterion modulus
  3511^4. Order facts: ord_3511(2) = 1755 = 3^3 * 5 * 13;
  Wieferich stall ord_{3511^2}(2) = 1755;
  ord_{3511^k}(2) = 1755 * 3511^{k-2} for k >= 2 — ODD at every
  level, so -1 is not in <2> mod 3511^k at any k. Verdicts: the
  s = +1 cells (c, a) = (+1, +1) and (-1, -1) are NONEMPTY and
  bar-ATTAINED (witness ORBIT word (1, 19148594400) with the exact
  congruence certificate 2^{1 + 19148594400} == bar_{3511^2}(2)
  = 3511^2 + 2 mod 3511^4; replay fence: the ~19-gigabit power is
  certificate-only, never materialized); the s = -1 cells (-1, +1)
  and (+1, -1) are inventory-EMPTY at every depth (the final step
  needs 2^e == -1 mod 3511^2, unsolvable at odd order). MIRROR
  VERDICT: the c-flip at a FIXED anchor ("(3511^2, 2, -1) empty
  vs (3511^2, 2, +1) attained") survives simultaneous negation
  transport (the flip is present at the mirrored anchor with
  orientation reversed, covariantly); what negation kills is the
  labeling "c = -1 is the special sign at 3511^2" — which map sign
  carries the emptiness is anchor-relative bookkeeping, the
  invariant is s = c*a. The q = 7 dichotomy (L207) is the same
  s-law instance, so the door's two emptiness asymmetries are one
  law. [map: charter family, INTO-a odd nonzero domain, ORBIT
  words]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T03:10:00Z
updated: 2026-10-07T22:47:23Z
---

# theory/wall/wallb/d4_d5/L250_anchor_product_law

[[theory/wall/wallb/d4_d5/_index|..]]

[[theory/wall/wallb/d4_d5/L250_anchor_product_law/_proof|_proof]]: Proof of L250: sign confinement and the anchored margin identity
by telescoping; the law's four clauses (negation intertwining with
the same letter, s-form bar attainment via Lemma B of L206, the
final-step criterion with its odd-quotient converse, and the full
(c, a) ~ (-c, -a) datum transport); the 3511 order structure and
the four-cell table (odd order kills s = -1; the certificate-only
s = +1 witness); the mirror verdict and the q = 7 unification.

[[theory/wall/wallb/d4_d5/L250_anchor_product_law/evidence/_index|evidence/]]: Machine evidence for L250: sign confinement and mu conjugation on
grids; witnesses transported to INTO-(-1); the r = 2 mu-bijection
census under BOTH conventions (pair 27/11/10/6, unpruned
34/11/14/6); the anchored identity and floor on all four (c, a)
cells; the s-law and criterion by full-period scans; the 3511/1093
order structure; the (3511^2, 2) four-cell table with the
certificate-only witness check. Runtime ~1 s quick, ~2 s full.

***

**Significance.** The unification row of the door-5 program's sign
terrain. The door's opening stratum found two emptiness asymmetries —
the q = 7 sign dichotomy (L207) and the single sign-asymmetric empty
cell (3511^2, 2, -1) in the Wieferich landscape (Lemma W4 of L210) —
and asked whether the second is genuine structure or bookkeeping. The
anchor-product law answers both at once: once the anchor a of an
INTO-a chain is carried as first-class data, every inventory and
attainment datum of a cell (q, r, c, a) is a function of the product
s = c*a alone, transported by an exact word-preserving negation
bijection. The apparent "special sign" at any fixed anchor is
anchor-relative labeling; the residual, invariant content is the
s-law, of which the q = 7 dichotomy and the 3511^2 emptiness are two
instances of the s = -1 branch. The law is the convention layer for
the terrain closure of
[[theory/wall/wallb/d4_d5/L251_stabilization_terrain_closure/_index|L251]]
(its Corollary T is stated in s-form) and for the margin-residual
identity of
[[theory/wall/wallb/d4_d5/L252_margin_residual_identity/_index|L252]] (whose
anchored C2'a floor rho == s 2^E mod q^r is this page's identity read
modulo q^r).

**Conventions.** The door-5 conventions block and order-coupling line
are stated once on L206 and bind here: charter family at odd prime
power q, full extraction, INTO-1 chains realized forward orbits,
ORBIT words, rho and bar_q(r) as defined there. This page extends the
domain to odd NONZERO integers (nu_2(x) = nu_2(-x), so full
extraction is sign-blind) and generalizes INTO-1 to INTO-a; by sign
confinement the extension is conservative — the committed INTO-1
positive inventory IS the a = +1 case verbatim. The enumeration
counts quoted on this page and in the evidence follow the PAIR
CONVENTION, stated inline where used: interior chain values (indices
1..r-1) are pruned at |v| = 1 while the start v_0 = +-1 is allowed.
Under that convention the exhaustive depth-2 enumeration at
q in {3, 5, 7, 9} counts 27/11/10/6 chains per sign; without the
interior prune the same enumeration counts 34/11/14/6. The negation
bijection and the count transport hold under BOTH conventions, and
the evidence verifies both. (An audit note first
pinned this convention after the bare counts proved irreproducible
from prose alone; the convention is stated primary here.)

**Label and adjudication scope.** The asymmetry source is
exponent-constrained solvability of 2^e == s mod q^r — group theory
about <2>, decidable with zero orbit ports. The structural
observation that the surviving flip holds a fixed 2-adic point (the
anchor) across the map pair, and that inventory emptiness is an
orbit-reachability statement, is recorded WITHOUT a stake: whether
that satisfies the sign-consuming schema (the OLA-2 shape) is
adjudicated at the open-face statement of record L234, whose (PROD)
clause reads this law as sigma-variant and not sign-consuming alone;
the margin-comparison rows L253/L254 are context and name no verdict
on it — this claim stakes neither side.
The surviving flip is the point-fixed cross-map truth-flip pattern of
L208, not a family-pole artifact: no map-free incidence carries the
asymmetry.

**Order-coupling compliance.** All statements are
realizability/attainment facts about INTO-a inventories; the
power-residue conditions DECIDE realizability; no congruence
coordinate enters any certificate; no certificate is emitted.

**Scope and fences.** The exhaustive enumerations are capped (letters
e <= 14, values |v| <= 10^7, depth r = 2 for the count table; small
grid q in {3, 5, 7, 9}, r <= 3 for the brute-force verdict table) —
fence data, never non-existence data. The (3511^2, 2, +1) witness is
carried by its exact congruence certificate; the full forward replay
of a ~19-gigabit start is outside any replay cap and is never
attempted. The EMPTY verdicts carry no fence: emptiness at s = -1 is
a theorem (odd order at every level), not a scan result.

**Area frame.** [[theory/wall/_index|The wall chapter's bookkeeping
exposure: once the anchor rides as first-class data, every inventory
and attainment datum is a function of the product s = c*a alone, so
"c = -1 is special" is anchor-relative labeling — the invariant
residue is the s-law, and the surviving fixed-anchor flip is handed
to the adjudication rows with neither side staked]].

**Standing.** Proved (see [_proof.md](_proof.md)); recorded by its
author at tier 0. The prior corpus carried this claim at its highest
non-kernel scrutiny tier after an independent fresh-context
adversarial verification: the law (i)-(iii) was re-derived by hand,
the every-level-odd order structure at 3511 re-derived, the
~19-gigabit congruence certificate re-verified exactly, and the
s-law attacked by hunting an equal-s cell pair with differing
verdicts in an independent enumeration — none exists; the attempt
failed. The frozen claim row was pointer-grade (the audited claim
surface was the program page section, from which this statement is
rebuilt; the dependency list is transcribed from the audit's own
enumeration). No tier transfers: the machine evidence of this folder
re-establishes every load-bearing numeric from scratch on this tree.
Inputs cited in prose: Lemma B and the conventions block (L206), the
Wieferich cell verdicts (L210), the q = 7 dichotomy (L207), and the
adjudication hand-off consistency with L234's (PROD) clause — all outside
this cluster, cited bare.

## Roadmap

- [x] Proved: sign confinement, the anchored identity, and the
  four-clause law — negation intertwining, s-form bar attainment,
  the final-step criterion, and the full (c, a) ~ (-c, -a) datum
  transport.
- [x] The (3511^2, 2) four-cell table: s = +1 attained with the
  certificate-only witness; s = -1 empty as a theorem (odd order at
  every level); mirror verdict recorded, the q = 7 dichotomy unified
  under the s-law.
- [x] Evidence green under BOTH pair conventions (counts 27/11/10/6
  and 34/11/14/6), every load-bearing numeric re-established from
  scratch on this tree.
- [x]
  [[research/wall/wallb/d4_d5/anchor_product_law_l250/doors/anchor_relative_labeling/_index|anchor_relative_labeling]]
  walled by clause (iv): the "c = -1 is special" label is anchor-relative
  bookkeeping.
- [ ]
  [[research/wall/wallb/d4_d5/anchor_product_law_l250/doors/sign_consumption_adjudication/_index|sign_consumption_adjudication]]
  dormant: whether the surviving fixed-anchor flip instantiates the
  sign-consuming schema — adjudicated at L234's (PROD) clause, with L253/L254
  as context, staked by neither side here.
- [ ] Tier 0: author-recorded; the prior corpus's adversarial
  verification does not transfer, so the tier must be re-earned on
  this tree before the claim goes load-bearing.

**Next:**

1. Independent fresh-context verification to re-earn the tier; the
   recorded attack surface is the s-law itself — hunt an equal-s cell
   pair with differing verdicts in an independent enumeration.
2. Any push on the sign-consumption question starts from L234's
   (PROD) clause, which adjudicates this law (sigma-variant, not
   sign-consuming alone), and the open face its proof leaves, with
   L253/L254 as context, per the dormant door — not this page.

## Research

Approaches and exploratory work concerning L250 are collected in
[[research/wall/wallb/d4_d5/anchor_product_law_l250/_index|its research collection]].
