---
name: research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_cover_half
desc: |
  Door on L151: sufficiency's cover half -- upgrade the h = 1
  bookkeeping half (L133, +1 side only: the affine state sigma_1
  determines one generation exactly on a growing affine filtration,
  no pin consumed) to exact COVER (residual emptiness). No h = 1
  statement can decide it; it is exactly the depth-uniformity gap
  named on L56. Open.
tags: []
sources: []
status: open
created: 2026-07-23T22:55:00Z
updated: 2026-10-07T22:31:45Z
---

# research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/close_the_cover_half

[[research/g2_divergence/c2/missing_ingredient_characterization_l151/doors/_index|..]]

***

**Target.** The half of Hypothesis MI's sufficiency that the proved
package does not touch: show that pin + unbounded-depth cuts +
congruence base yield exact COVER -- the residual set empty -- not
merely the exact one-generation determination of the bookkeeping half.

**Why h = 1 cannot decide it.** The bookkeeping half
([[theory/g2_divergence/c1/L133_boundary_consumption_transitions/_index|L133]])
closes one generation exactly on the +1 side: the affine state sigma_1
determines the child multiset with zero discarded mass, its pullbacks
determine generation g on an affine filtration growing by one 3-power
and one additive term per generation, and no pin is consumed. But
residual emptiness needs the seeded induction -- the pin as base
case -- to close at UNBOUNDED depth, and any horizon-1 statement is
silent about depth uniformity. The
gap is precisely the residual obstruction of
[[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]]: positive
density forces depth >= c log x / log log x, so a cover argument
must control anchors uniformly in depth -- the same
depth-uniformity input that L56 names as its missing ingredient.

**How to push.** Any depth-uniform value-pinned anchor control
strong enough to seed the induction closes this door and, with the
bookkeeping half, would prove Hypothesis MI's sufficiency
direction. Conversely, a construction showing the residual can stay
nonempty under every pin + cut family in the hypothesis's class
would REFUTE Hypothesis MI as stated and force a stronger MI-a.
Both routes run through the L56 gap; neither has a recorded attack
that survives it.

**Status.** Open -- this door is the hypothesis's sufficiency
frontier, and it coincides with the depth-uniformity gap that the
anchored-ray analysis names independently.
