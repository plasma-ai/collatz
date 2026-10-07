---
name: research/spine_potential/negative_cycle_shadows_l39/doors/density_discharge
desc: |
  Door (walled, conditionally): discharge the give-back firing
  obligation from prefix-density data. The wall is the density
  envelope L31 -- it supplies no per-window density floor, and both
  cycles' block densities lie inside the divergence-compatible window
  -- so the door stands or falls with L31's standing, not with a
  theorem of this claim.
tags: []
sources: []
status: walled
created: 2026-07-23T13:00:00Z
updated: 2026-10-07T21:14:20Z
---

# research/spine_potential/negative_cycle_shadows_l39/doors/density_discharge

[[research/spine_potential/negative_cycle_shadows_l39/doors/_index|..]]

***

The wall is conditional on L31. Corrected 2026-10-07: L31 is cited
for supplying no per-window density floor, not for proving that none
exists, and the window placement of the two densities is the proof
page's exact comparison, not an evidence leg.

**The approach.** Certify the give-back rule's (O1) from
prefix-density data: show that any orbit whose (v,t)-prefix has the
statistics of a deep shadow is excluded -- e.g. by a lower density
floor that every non-firing window must eventually violate. If some
such floor existed, deep shadows would be density-illegal beyond a
computable length and the firing obligation would discharge without
congruence input.

**The wall.** The density envelope claim
[[theory/wall/foundations/L31_divergent_boundary_conditions/_index|L31]]
(proved, tier 1 in the ledger as of 2026-10-07): its divergence window
constrains prefix densities only and supplies no per-window density
floor (its caveat (v)(a)), and the two cycles' block densities -- 2/5
for the (-5,-7) cycle and 7/18 for the (-17)-cycle, exact values
p/(p + sigma) from the cycle profiles that evidence leg 1 re-checks --
lie strictly inside its divergence-compatible window
[log2/log6, 1/2] (exactly: 6^2 = 36 > 32 = 2^5 resp.
6^7 = 279936 > 262144 = 2^18). Shadow prefixes are therefore
density-legal at every length. The brick is
L31, a claim of this corpus but not of this page: the wall stands
exactly as firmly as L31 does, and the claim of record marks the
density half conditional for precisely this reason. This is a cited
wall, not an honest-judgment wall -- but the citation is to a claim
whose own standing must be consulted live, not assumed.

**What survives.** The exact density computations (2/5, 7/18, and
their placement inside the window) are unconditional: the densities
follow from the cycle profiles that `evidence/main.py` leg 1
re-checks, and the placement is the exact power comparison above,
stated on the claim's proof page; if L31 ever falls, what
returns is not a discharge route but an open question, since a floor
strong enough to exclude the shadows must still beat the geometric
growth of theorem (iii).
