---
name: theory/wall/sign_datum/L415_blind_f_ownership
desc: |
  L415 (Blind_F ownership: model closure + smuggling discharge):
  the model construction left open by L159's Prop 3, recorded as
  closed at Port_inf strength (deviant-exponential models,
  v2(3^N + 1) cofinal in the model's own order), and the named gap's
  "visibly does not smuggle" as checkable syntactic criteria
  discharged per family in a 26-row table over F7/F2/F1/F4. Open;
  (iii) is L159's R2. Map: per L159's setting.
tags: []
sources: []
id: L415
statement: |
  Setting as in L159: the sign-datum fragment language; A0 =
  L159's A0 (per-instance congruence arithmetic on closed
  numerals), with no exponent quantifier and no exponent-inventory
  induction; Blind_F = the committed sign-blind class data of the
  rowed families; Port_d(F) = the port package at generation depth
  d, Port_inf(F) = all depths; S_att(M_{3,+1}) the universal
  attractor sentence. (i) MODEL CLOSURE (Prop 3's "full model
  construction OPEN", closed, at Port_inf strength): there are
  models of A0 + Blind_F + Port_inf(F) in which S_att(M_{3,+1})
  fails, constructed as deviant-exponential models in which the
  valuations v2(3^N + 1) are COFINAL IN THE MODEL'S OWN ORDER as N
  ranges over the model's exponents -- for every element B of the
  model, some N has v2(3^N + 1) > B. (Three independent
  constructions are recorded; cofinality in the model's own order
  is the quantifier the compactness sketch demands, and it kills
  Port_inf, not merely every finite d.) Such a model is
  non-elementary over the standard one in exactly this way, since
  the standard model obeys the exact law of clause (iii).
  (ii) SMUGGLING DISCHARGE: the criterion "the committed sign-blind
  class data visibly smuggles no exponent induction" is replaced by
  CHECKABLE SYNTACTIC CRITERIA -- exp3-cleanness of the committed
  schemas, the (T)/(W)/(G) shape classification, and the
  (X)-boundary fence -- and is discharged family-by-family against
  each family's pinned fragment in a per-family discharge/
  obligation table covering all four rowed families (F7, F2, F1,
  F4; a recorded 26-row table with sentence-level citations).
  (iii) STANDARD LAW (the forcing fact, exact): in the standard
  model, v2(3^N + 1) = 2 for N odd and 1 for N even -- bounded by
  2 -- so cofinal valuations as in (i) certify non-elementarity.
  [map: fragment setting per L159's statement and its
  prop3_below_induction door; families F7, F2, F1, F4 as pinned in
  L158 (V3); Blind_F and port packages per L146 clause (III)]
status: open
depends_on:
  - L159
created: 2026-07-24T12:02:00Z
updated: 2026-10-07T22:50:01Z
---

# theory/wall/sign_datum/L415_blind_f_ownership

[[theory/wall/sign_datum/_index|..]]

[[theory/wall/sign_datum/L415_blind_f_ownership/evidence/_index|evidence/]]: Machine evidence for L415 (iii): the standard-model valuation
law v2(3^N + 1) = 2 (N odd) / 1 (N even) verified by direct
exact-integer valuation over N = 1..4000 (--full: 40000), plus
the two mod-8 congruences that prove it.

***

**Significance.** This records a closure of the named gap on the
[[research/wall/sign_datum/sign_datum_fragment_entailment_l159/doors/prop3_below_induction/_index|prop3_below_induction]]
door of [[theory/wall/sign_datum/L159_sign_datum_fragment_entailment/_index|L159]]: the
door's compactness sketch needed (a) a model construction with valuations
cofinal in the model's own order and (b) a proof that Blind_F smuggles no
exponent induction. Clause (i) supplies the construction -- at Port_inf
strength, stronger than the door's "no finite d" conjecture -- and clause (ii)
turns "visibly does not smuggle" into syntactic criteria a reader can check
against the committed family data. The door's A0-row upgrade is the claim
owner's call, not this filing's: this page records the closure at its honest
grade (author-recorded).

**Statement notes (fidelity).** Clauses (i) and (ii) are
author-recorded: the three model constructions and the 26-row
discharge table are not held in this repository; this filing
carries their verdict and criteria, not a re-execution.

**How to verify.** Clause (iii) is elementary: 3^2 = 9 == 1
(mod 8), so 3^N == 3 (mod 8) for N odd (giving 3^N + 1 == 4
(mod 8), v2 = 2) and 3^N == 1 (mod 8) for N even (giving
3^N + 1 == 2 (mod 8), v2 = 1). `evidence/main.py` re-verifies the
law by direct exact-integer valuation over N = 1..4000 (`--full`:
N = 1..40000) and checks the two mod-8 congruences at every N of
the same range; exit 0 = green, runtime seconds. Clauses (i)
and (ii) are author-recorded; verifying them here means constructing
the models and executing the discharge table against the committed
family data -- the promotion path, deliberately not claimed by this
filing.

**Area frame.** [[theory/wall/_index|The wall chapter lists this claim
as the filed Blind_F ownership, its disposition carried on this card:
in-tree proof for the valuation law, author-recorded standing for the
model closure and the smuggling discharge]].

**Standing.** Open: on 2026-10-07 the row was set to open, because
the tree holds its statement and no proof of clauses (i) and (ii):
the three deviant-exponential model constructions and the 26-row
discharge table are author-recorded and not held in this
repository. Clause (iii), the standard-model valuation law
v2(3^N + 1) = 2 for N odd and 1 for N even, stands proved as
L159's R2 (cap leg), whose proof is on L159; evidence/main.py
re-verifies it exactly over N = 1..4000 (--full: 40000) and it is
not this row's own content. The closure this row records remains
the named gap of the prop3_below_induction door, and L159's A0
verdict-table row stays conditional until the constructions and the
table are held and checked here. Recorded by the filing author;
never promoted by its own filer. The statement text was reworded to
remove predecessor identifiers and stale standing glosses; its
mathematical content is unchanged (the text before rewording is the
text of this path as it stood on 2026-09-17; it is not retained).
On 2026-10-07 the
statement's A0 gloss was corrected from the exponent quantifier
attributed to L159 to L159's A0 extended by the exponent quantifier
as the prop3_below_induction door reads it (L159's statement,
REFERENCE FRAGMENTS, has no quantifier over exponents), and its map was
corrected from families and port packages per L159's statement to
the families as pinned in
[[theory/wall/wallk/L158_two_adic_datum_entailed/_index|L158]] (V3)
and Blind_F and port packages per
[[theory/wall/sign_datum/L146_additive_sign_datum/_index|L146]]
clause (III). On 2026-10-07 the statement's A0 gloss was corrected
again, from L159's A0 extended by the exponent quantifier as the
prop3_below_induction door reads it to L159's A0 itself, with no
exponent quantifier and no exponent-inventory induction, as L159's
statement (REFERENCE FRAGMENTS) and the door's desc and proposition
paragraph state it; clause (i) so read is no stronger than before,
since a model of the extended A0 is a model of L159's A0.

## Roadmap

- [x] Clause (iii) proved in-tree (the elementary mod-8 valuation
  law, L159's R2), machine evidence green in quick and full modes.
- [ ] Clauses (i)-(ii): open; the model constructions and the
  discharge table are author-recorded and not held in this tree.
- [x] The
  [[research/wall/sign_datum/blind_f_ownership_l415/doors/recorded_ideation_kills_sign/_index|recorded_ideation_kills_sign]]
  door walled: six recorded proposals (five killed, one parked), each with its
  kill mechanism, scope, and reopening condition.
- [ ] The promotion path: construct the models and run the 26-row
  discharge table against the committed family data -- deliberately
  not claimed by this filing.
- [ ] The claim owner's ruling on L159's conditional A0
  verdict-table row, which cites this filing.

**Next:**

1. Execute the promotion path in-tree -- the only route by which
   clauses (i)-(ii) earn tree-warranted standing.
2. The L159 A0-row ruling against this filing's recorded grade (the
   claim owner's call, not this filing's).

## Research

Approaches and exploratory work concerning L415 are collected in
[[research/wall/sign_datum/blind_f_ownership_l415/_index|its research collection]].
