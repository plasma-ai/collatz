---
name: g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/evidence
desc: |
  Three exact stdlib batteries: an exhaustive-in-offset four-field
  collision census over the recorded rungs (8,5)..(84,53) carrying the
  three-field coordinate round trip; a capped canonical-offset census
  whose cap is disclosed and whose vacuous rungs are declared vacuous;
  and an exact budget-reach sweep of the (19,12) hover coset with the
  reach bound's scaling; main.py dispatches all three and pins every
  recorded count.
tags: []
sources: []
created: 2026-07-31T13:55:25Z
updated: 2026-08-01T02:07:15Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/evidence/main.py|main.py]]: Entry point: runs the three batteries and exits 0 only if the
recorded verdicts reproduce -- two base-rung obstructions and none
deeper under the label reading, 19/16/114 obstructions at the three
rungs the canonical-offset census decides, and the measured budget
reaches with the four Zone-II witness lifts.

[[g2_divergence/L568_coset_minimum_reduction/leads/anchor_transport_inventory/evidence/verify/_index|verify/]]: The commissioning chain's grading record for the compositions
docket's inventory half (C5-C8: all refutation-failed, accepted at
standing; the C8 (e) record classified as a split — lemma proper
passes, composed pincer/hatch consequences dependency-tier).  The
docket report of record is adopted whole on
bare_spine_composition's verify surface.

***

Exact standard-library integer arithmetic throughout; no floating-point
value decides any verdict, and every check is exit-determining.

- `util/collision_census.py` -- (i) the three-field coordinate on 19360
  cells across the recorded rungs: round trip `u -> (y, r, lambda) -> u`
  exact, `t = v_2(u)` and `sigma = sign(u)` recovered, ranges respected;
  (ii) the four-field collision census, **exhaustive in the offset** by
  the bound `2^t <= D_k D_{k-1} / |w_1 - w_2|`, printing per rung the
  licensed-label count, the obstruction count, and the head-to-head
  count.  Recorded verdicts: two obstructions at `(8,5)` (labels
  `(1,0)/(1,3)`, both signs, offset 0, lifts zero, targets `2201/2203`
  and `4952/4950`), zero at every deeper recorded rung, and zero
  head-to-head anywhere.
- `util/canonical_offset_census.py` -- the same question under the
  canonical-offset reading, where the record is `(y, lambda, sigma)`:
  19 obstructions at `(8,5)`, 16 at `(19,12)`, 114 at `(27,17)`, with a
  witness printed at each.  Anchors are capped below `2^40`; at
  `(46,29)`, `(65,41)`, `(84,53)` the conductor exceeds that cap, so the
  census is vacuous there and the driver prints the vacuity instead of a
  zero count.
- `util/budget_reach.py` -- the reach of a lift budget, exact: the full
  1705-offset sweep of the plus hover coset at `(19,12)` over all 36
  licensed labels, giving the measured reaches (176, 211, 386, 962,
  1582, 1705 offsets at `B = 0, 1, 255, 2^32-1, 2^64-1, 2^128-1`)
  against the two zone fences (cyclic Zone I 957, forward-only collar
  549); the minimal lift over every licensed label of the four recorded
  Zone-II witnesses (21, 29, 53, 22 bits); and the reach bound
  `|Lambda|(rho_k + ceil(log2(B+1)) + 1)` tabulated at the recorded
  rungs, with the base rung marked as the one where the bound is
  vacuous.
