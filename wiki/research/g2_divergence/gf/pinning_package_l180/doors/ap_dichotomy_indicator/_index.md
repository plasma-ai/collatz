---
name: research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator
desc: |
  Open door: resolve the AP branch of the Remark-I dichotomy --
  every divergent orbit either contains a full arithmetic
  progression in its value set or its indicator series has the
  unit circle as a natural boundary (Polya-Carlson at radius
  exactly 1, the one forward-orbit object where it applies). No
  cheap exclusion of the AP branch is known; chi_O forgets orbit
  order, so even a resolution yields no D2 leverage as stated.
tags: []
sources: []
status: open
created: 2026-07-23T22:45:00Z
updated: 2026-10-07T20:41:54Z
---

# research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator

[[research/g2_divergence/gf/pinning_package_l180/doors/_index|..]]

[[research/g2_divergence/gf/pinning_package_l180/doors/ap_dichotomy_indicator/backward_union_transfer|backward_union_transfer]]: A nonrepeating positive T1 forward orbit meets each finite complete
backward union in a finite prefix, excluding agreement up to a
polynomial. An infinite backward completion gives one conditional
transfer with an unresolved rational correction.

***

**The dichotomy (proved; Remark I of
[[theory/g2_divergence/gf/L180_pinning_package/_index|L180]]'s
_proof.md, L180 tier 0).** For a divergent orbit with value set O,
the indicator series chi_O has radius exactly 1, so Polya-Carlson
applies on the nose: chi_O is rational or |z| = 1 is a natural
boundary of chi_O. Rational means the indicator of O is eventually
periodic, which (O infinite) forces O to contain a full arithmetic
progression from some point on; the converse fails, since a set
containing an AP need not have a periodic indicator.

**The open branch.** Excluding the AP branch -- showing a divergent
orbit's value set cannot eventually contain a full AP -- is open.
What was tried and yields nothing: value distinctness only bounds
visits below N by N (no contradiction with an AP); the orbit is
forward-closed, but the trajectories of the AP's elements merge
into the single orbit tail, producing no second constraint.

**Why it is worth a door and why it is not more.** This is the one
place Polya-Carlson genuinely applies to a forward-orbit object at
radius exactly 1 -- no rescaling, no integrality loss. But chi_O
forgets the orbit ORDER entirely, so resolving the dichotomy either
way yields no D2 leverage as stated; any future use must first
resolve the AP branch AND re-inject order information. Status open:
nothing is walled, nobody has a mechanism.
