---
name: theory/g1_tower/L428_shared_break_ledger
desc: |
  L428 (depth production is 2-adic self-tuning — the shared G0/G1
  break ledger): via THEOREM U (L379) and the reduction (L577), H1
  is equivalent to the CLEARANCE tending to infinity along PD
  ANCHORS — never the depths (record-margin separation witnesses
  both non-entailments; actual-orbit realizability open). Freshness
  is priced by the cofactor law. Closed on cycles by the ledger
  identity, open on divergent orbits; the first demand fragment is
  L579. Open composition claim. Map: T.
tags: []
sources: []
id: L428
statement: |
  DEPTH PRODUCTION IS 2-ADIC SELF-TUNING — the shared G0/G1 break
  ledger. Via THEOREM U (L379) and the anchor-clearance reduction
  (L577), H1 (the tower horn: a positive shortcut-T orbit diverges
  with checkpoint depths TENDING to infinity along pd times —
  eventually always past every depth bound, not merely unbounded —
  the hypothesis L527 negates) is EQUIVALENT to the anchor stream
  (m_k, d_k) self-tuning so that the CLEARANCE tends to infinity
  along PD ANCHORS: with Q_r the clearance (D3 at the block's even
  exit; closed anchor form, one-block carry/reset recursion, and the
  positional pd criterion all per L577), H1 holds iff for every V
  there is R such that every pd anchor r >= R has Q_r > V.
  INDEX-SET AND CURRENCY WARNING (the record-margin separation, this
  claim's own ladder): over the structural anchor-hop laws taken as
  axioms, "anchor depths tend to infinity" — on any index set — does
  NOT entail H1's clearance form, and the all-anchors coset reading
  fails the forward direction too; both NON-ENTAILMENTS are
  machine-witnessed by abstract schedules satisfying the laws.
  Neither witness is a T-orbit and their arithmetic realizability is
  OPEN, so no strictly-weaker claim is made for actual orbits: on
  actual positive T-orbits the relation between the depth
  formulations and H1 is open. The warning's operative content is
  unchanged — the demand law must be stated ON THE CLEARANCE along
  pd anchors, because over the structural laws nothing weaker
  suffices. Per hop the tuning is a coset demand: taking
  v_2 of the hop identity m'·2^{d'+v} = 3^d·m + (2^v − 1) gives
  d_{k+1} + v_k = v_2(3^{d_k}·m_k + 2^{v_k} − 1), i.e.
  m_k ≡ 3^{−d_k}(1 − 2^{v_k}) mod 2^{d_{k+1}+v_k}; THEOREM U is
  quantifier-free per hop, so the clearance-side quantifier
  transfers to the coset side verbatim through L577 (B)/(C)/(E). The
  stream's freshness is PRICED, never free: L378's zero law covers
  consecutive DEEP points only — the anchor stream can freeze a
  mantissa (witnesses 3 → 1 and 23 → 5, on this claim's ladder) —
  and the exact price is the cofactor law
  gcd(m_k, m_{k+1}) | 2^{v_k} − 1 (one substitution from THEOREM U;
  the general window form gcd | c' is inside L381's proof): freezing
  a mantissa m costs gap v >= log2(m+1); at v = 1 consecutive
  mantissas are COPRIME; and within LEMMA LOCK's regime (L381,
  2·E·m_B <= X_f, fence carried) deep arrivals have zero carry
  freedom. The break ledger is therefore a SHARED G0/G1 object —
  closed on cycles by the ledger identity Sum v_i = W + X >
  (L3 − 1)·D, with the all-deep (n_1 = 0) sharpening Sum v_i > W +
  (L3 − 3/2)·D (both L379 THEOREM S-dagger), open on divergent
  orbits as a recurrence demand — and coset-minimum increments pay
  both faces at once. NAMED MISSING OBJECT: the divergent-side
  window-ledger demand law — nothing yet bounds the RATE at which a
  divergent orbit may self-tune ON ITS SURVIVING FACE. FIRST
  FRAGMENT IN HAND (L579, unconditional, fence-free): no divergent
  orbit's anchor tail self-tunes on bounded gaps with a bounded
  mantissa bank — past an explicit depth d*(G, M) the stream must
  churn its mantissas or its gaps; the surviving face is unbounded
  bank or unbounded gaps, or sparse non-consecutive recurrences
  (L427(b)'s territory). Scope honesty: uses only THEOREM U and the
  ledger identity from L379 (its dagger set and E1 are cycle
  statements), plus L577's reduction (tier read live;
  initial-segment fence carried — all eventual quantifiers past the
  first anchor). [map: T]
status: open
depends_on: [L378, L379, L381, L577, L579]
created: 2026-07-23T23:30:00Z
updated: 2026-10-07T20:22:57Z
---

# theory/g1_tower/L428_shared_break_ledger

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L428_shared_break_ledger/evidence/_index|evidence/]]: Evidence home for the shared-break-ledger card. The card's author
evidence lives with its leads (the record-margin separation's
machine face rides that lead's own evidence home); this directory
holds the keeper harness of the independent verification pass under
verify/.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the
shared break ledger as the tower program's cycles-divergence
bridge: the one demand instrument both faces read]].

## Significance

The ledger row is the bridge between the cycles face and the
divergence face: it reads
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s
hop identity as a statement about ALL positive orbits — depth
production is a 2-adic coset-membership demand at growing moduli —
and states the divergent side exactly through
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]'s clearance
currency: the horn is the clearance tending to infinity along pd
anchors, never the depths. The statement was repaired to this form
from an earlier headline quantified on the depths; the
[[research/g1_tower/shared_break_ledger_l428/leads/record_margin_separation/_index|record-margin
separation]] on this ladder witnesses, by machine-checked schedules,
that the old form fails in both directions over the structural laws.
Freshness is priced by the
[[research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/_index|cofactor
law]] (the earlier "forced perpetually fresh via L378" reading was
false on anchors: [[theory/g1_tower/L378_consecutive_germ_empty/_index|L378]]'s zero law is deep-points-only). On cycles the
demand closes into the proved ledger identity; on divergent orbits it
stays open as a recurrence demand, with
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]] the first
unconditional fragment. The same coset-coherence object is priced
from the 3-adic completion elsewhere in the corpus; where those
results land, the two-completion pin is recorded there — this row
carries the tower-face (2-adic) form.

## How to verify

The repaired equivalence is a composition of proved one-line legs:
L577 (E) carries H1 iff Q → ∞ along pd anchors (proof and runnable
evidence on L577's card); taking v_2 of THEOREM U's identity (L379
_proof.md) gives the per-hop coset form; the freshness price is the
cofactor substitution (the lead's page; the general form inside
L381's proof) and [[theory/g1_tower/L381_u2_collar/_index|L381]]'s LEMMA LOCK within its regime. The
ledger-identity constants are quoted verbatim from L379's THEOREM
S-dagger. The record-margin separation's evidence re-runs on its
lead; L579's evidence re-runs on its card.

## Current standing

Open. The statement is pinned on the TENDING form of H1, in the
clearance currency along pd anchors, matching the repaired horn of
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]], whose
kernel-backed do-not-weaken warning governs this row: the
merely-unbounded form overlaps H2, and a G1 kill formalized against
it would register false progress (the defect exhibit is preserved in
L527's proof file). The repaired equivalence, assembled from proved
legs, SURVIVED the batch independent verification pass as one statement
(L577, L578, L579, L580, this row): equivalence means clearance
tending along pd anchors, the abstract schedules claim only
schedule-law non-entailment, the cofactor/LOCK fences are correct,
the cycle/divergence split is honest. That pass nevertheless
adjudicated this row's full package refuted-as-stated on two
grounds, both repaired: the consumed batch-internal L579 package was
itself refuted-as-stated (the consumed L579(iv) bounded-tail
fragment survived the pass's independent rederivation; L579's
evidence and consequence surfaces are repaired on L579's card, and
L579's repaired card has since survived the post-repair verification's
isolated blind pass refutation-failed, the event this row's provisional
rider waited for, so the rider is discharged; no report or grade of
that pass is retained, but a later fresh-context review of the card as
of 2026-09-18T03:50:30Z, retained and graded under L579's
`evidence/verify/refutation_review/`, warrants its tier 1 from
2026-09-18T05:42:56Z, when its grade's conversion condition was met —
it read tier 0, under the rider, through 2026-09-18T05:42:56Z, and an
unrecorded tier 1 through 2026-09-18T00:26:09Z), and the card's two
batch-pass rosters disagreed about L580 (they now agree: L577, L578,
L579, L580, this row). The gap
is quantitative on the divergent side: the NAMED MISSING OBJECT is the
demand rate law on the surviving face (unbounded bank or gaps;
concretely the g ≡ 1 regime's coset demand v_2(3^{d_k}·m_k + 1) =
d_{k+1} + 1 → ∞ with a churning, consecutively-coprime bank). The
missing object, the candidate instruments, and what the door is not are
stated at
[doors/demand_rate_law](../../../research/g1_tower/shared_break_ledger_l428/doors/demand_rate_law/_index.md); the
spine-side bar is fixed on
[[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|L527's
rank-1 door]].

Per [[theory/g1_tower/L601_tape_infinitude_form/_index|L601]]'s H1⇒DIV\* note,
the divergence premise in this equivalence is redundant: the condition
may be read with H1 alone.

## Roadmap

- [x] The headline equivalence repaired onto the clearance currency
  along pd anchors (L577 (E)); the old depth-quantified form is dead —
  the record-margin separation witnesses both non-entailment
  directions over the structural laws (schedule witnesses;
  actual-orbit relation open).
- [x] Freshness re-priced: the cofactor law replaces the false
  anchor-stream reading of L378's zero law.
- [x] Closed on cycles by L379's ledger identity; the break ledger
  is a shared G0/G1 object.
- [x] First divergent-side fragment:
  [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]] closes the
  bounded-(g, m) corner fence-free (L579 tier 1, read live; tier 0
  through 2026-09-18T05:42:56Z, an unrecorded tier 1 through
  2026-09-18T00:26:09Z).
- [ ]
  [[research/g1_tower/shared_break_ledger_l428/doors/demand_rate_law/_index|demand_rate_law]]
  — the named missing object on the surviving face: unbounded bank or
  gaps, sparse recurrences (L427(b)), the g ≡ 1 coset demand.
- [ ] An adversarial pass returning clean on this row's full package —
  its L579 gate, survival of a verification pass by L579's repaired
  card, has cleared (the post-repair verification's isolated blind pass
  filed L579 refutation-failed with no report or grade of it retained;
  the later review as of 2026-09-18T03:50:30Z, retained and graded on
  L579's card, returned refutation-failed, and L579 reads tier 1,
  having read tier 0 through 2026-09-18T05:42:56Z and an unrecorded
  tier 1 through 2026-09-18T00:26:09Z), leaving the clean full-package pass itself as
  the open act (the batch pass's grounds here, the L579 batch
  dependency and a batch-roster contradiction, are repaired; the
  equivalence as one statement survived that pass).

**Next:**

1. The re-verification pass on the repaired package (L577, L578,
   L579, L580, this row).
2. Mint the demand law on the surviving face — the rank-1 door's bar
   names the currency (even steps and bank churn, never window
   length) and the sanity harness.

## Research

Approaches and exploratory work concerning L428 are collected in
[[research/g1_tower/shared_break_ledger_l428/_index|its research collection]].
