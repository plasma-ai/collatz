---
name: calibration
desc: |
  Pricing calibration: planned line items vs recorded spend per
  iteration, feeding each next PLAN's magnitudes. Rewritten in
  place; the current picture only.
tags: []
sources: []
created: 2026-07-29T13:57:35Z
updated: 2026-07-29T17:35:00Z
---

# calibration

Current picture (through iteration 3's REVIEW):

- **Iteration 3 planned vs recorded**: planned ceiling ≈ $160
  (ATTACK ≤ 30, CONVERGE ≤ 35, RESOLVE ≤ 30, REVIEW ≤ 30, attached rest
  ≈ 35). Recorded: ATTACK $15.34 (64 min, codex). CONVERGE + RESOLVE
  together ≈ $255 by budget delta (PLAN-start $7,079 − REVIEW-start
  $6,797 ≈ $282, minus PLAN ≈ $7 and ATTACK $15) — the overrun is
  DEPTH again and much larger than 4.2's: CONVERGE ran a full
  independent rebuild + two addenda (the Z-exposure finding and its own
  self-correction), RESOLVE ran the named Z-computation to exact
  ceilings (real compute: defect curves at L ~ 26k over all phases).
  Both overruns carried the problem further (spend per the attack
  charge) — but the LINES were fantasy-small for max-effort seats doing
  real verification+compute. Next PLAN prices CONVERGE ≤ $120 and
  RESOLVE ≤ $100 when the attack product is heavy (fence theorems,
  computations), ≤ $40 each on light product; REVIEW ≈ $30–45 when a
  mint + multi-home filing docket rides. Iteration ceiling ≈ $300–350
  for a heavy chain, ≈ $150 light.
- **Leaf/steward pricing floor updated**: own observed full-iteration
  burn ≈ $300 (heavy) → the two-iteration leaf solve floor moves to
  ≈ $400–600 for chain-running crew leaves; single-mission stewards
  unaffected (verify pricing rule binds: max($50, 25% author spend)).
  The $220 steward and $300 wall_estate caps priced at 4.3 PLAN stand
  (steward is single-mission; the leaf runs lighter chains than the
  front), but the NEXT crew leaf prices from the $400–600 floor.

Previous picture (through iteration 2's REVIEW):

- **Iteration 2 planned vs recorded**: planned ceiling ≈ $175
  (ATTACK ≤ 40, CONVERGE ≤ 40, RESOLVE ≤ 40, REVIEW ≤ 25, attached rest
  ≈ 30). Recorded: ATTACK $19.80 (76 min of 2h), RESOLVE ≈ $16 (~80 min),
  CONVERGE ≈ $20 (inferred from the budget delta net of scout burn),
  REVIEW ≈ $26–30 (heavy filing pass: mint + adoption docket + grave),
  attached rest ≈ $15. Whole own-thread iteration ≈ $95–105 vs $175
  planned — overestimate ~1.7x, better than iteration 1's 4x. The
  overrun direction inside lines was again DEPTH (CONVERGE ran two extra
  attack passes and self-superseded twice — spend per the attack charge,
  booked as calibration): next PLAN prices ATTACK ≤ $30, CONVERGE ≤ $35,
  RESOLVE ≤ $30, REVIEW ≤ $30 when a mint or adoption docket rides it
  (≤ $20 otherwise), iteration ceiling ≈ $150.
- **Scout burn, observed**: full-width iteration $105.93; defect-mitigated
  width-5 ≈ $64; tranche $200 exhausted in ~2 iterations ($55.40 left,
  ~$35 net of reserve). A re-arm should price a whole-iteration tranche at
  ≈ $110–130/iteration (unpaced seeds burn wall-clock faster — sponsor
  ruling — but per-iteration cost is the binding number).
- **Leaf pricing floor**: own observed burn now ≈ $95–105/iteration →
  two-iteration solve floor ≈ $200; the $250 cap priced for l566_rung
  stands (low end + margin). Next wave: $250–350 per leaf.
- **Verify steward pricing** (pool at governor, 4 claims): root's docket
  #1 armed at $150 for 3 claims — price ours at ≈ $150–200 for 4 claims,
  dependency-ordered (L571 → L302 chain inside it).
- **Time**: no step timed out; ATTACK 76 min, RESOLVE ~80 min; detached
  records complete on first collection both iterations.
