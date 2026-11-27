---
name: theory/g1_tower/L3613_late_phase_inventory
desc: Coercivity of ranked spatial packing excludes every sufficiently late transported terminal interval from a nonnegative packing at one fixed original bank.
tags: []
sources: []
id: L3613
statement: |
  Fix a positive odd integer M, a nonnegative nonincreasing sequence
  of finite weights w_r tending to zero, an integer s>=0, and p>0.
  For the ordered spatial packing of L3606 there is a finite H such
  that every packing declared at an endpoint A>=H has strictly
  negative priced value. Consequently a family of terminal pieces
  all at phases at least O_j, where O_j tends to infinity, eventually
  contributes no interval to any nonnegative source packing, even
  when arbitrary additional compatible source intervals are allowed.
  If fixed finite birth collections have phase lower bounds tending
  to infinity, the best value assembled from their growing prefixes
  and such terminal pieces eventually equals the optimum over a
  fixed finite prefix of birth collections, provided the empty
  packing is allowed and earlier collections do not change.
status: proved
tier: 0
depends_on: [L3606]
created: 2026-10-27T03:47:12Z
updated: 2026-10-27T03:47:12Z
---

# theory/g1_tower/L3613_late_phase_inventory

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3613_late_phase_inventory/_proof|_proof]]: The half-price source estimate excludes high endpoints, and fixed low-phase birth collections then give exact stabilization.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a
consequence of the coercive source estimate in
[[theory/g1_tower/L3606_ranked_spatial_packing/_index|L3606]]. Its
cutoff is ineffective. No finite scan certifies that cutoff.

**Role.** The
[[research/spine_potential/g1_tower_kill_l527/gap_energy/terminal_inventory|terminal
inventory construction]] transports a terminal interval back with phase
O_j+a, charging all original odd letters. This result applies to any
number of such intervals and any terminal endpoint, without requiring
the terminal packing to optimize its own bank.

It does not forbid an arithmetic contradiction derived from H1. It
does not control moving-bank resources or a construction that changes
the assigned original phases. The cofinal signed remainder required
for [[theory/g1_tower/_index|L527]] remains open.

## Roadmap

Literal terminal inventory is eventually unavailable at a fixed source.
An exclusion of H1 still needs an additional arithmetic implication;
source finiteness and transport alone provide none.
