---
name: research/g2_divergence/bx/bx2_ancestry_structure_l98/doors/ghost_forest_repair
desc: |
  Open door: can an S*-style divergent witness be repaired to
  satisfy BX(eps, infinity)? Any such repair must attach a full
  backward forest to the planted ray, with growth floored at
  x^(1/4) (this claim; above x^(7/16) by L130) and ceilinged near
  x^(1/2) by the Ax1 mass budget; BX2 label rigidity pins the whole
  forest to one 3-adic root label. A worst-phase Perron lower bound
  > 1/2 at any level closes the question negatively.
tags: []
sources: []
status: open
created: 2026-07-23T21:30:00Z
updated: 2026-10-07T21:02:42Z
---

# research/g2_divergence/bx/bx2_ancestry_structure_l98/doors/ghost_forest_repair

[[research/g2_divergence/bx/bx2_ancestry_structure_l98/doors/_index|..]]

***

**Status: open** (both directions; the closure tool is quantified).

**The question.** Does any class-A member with BX(eps, infinity)
have a divergent point? Part (iii) of the claim does not exclude
this: an x^(1/4)-thick divergent set has density 0 and coexists
with Ax1-Ax3. The bare ghost ray is dead -- BX1 already fails at
every ghost
([[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96]],
Proposition S*) -- so a repair must attach a full backward forest
to the planted divergent ray: every forest point needs its even
preimage (BX1) and its odd preimage exactly where the label enables
one (BX3).

**The squeeze.** The forest's growth is bracketed from both sides.
Floor: each unit-label non-periodic forest point carries the
x^(1/4) engine floor (this claim's unit branch), so the forest has
at least x^(1/4)-many points below x. The engine ladder already
lifts this floor: forest points are divergent, hence non-periodic,
and under BX(eps, 3) every non-periodic unit-label point carries an
ancestry exponent above 7/16 (the windowed level-3 engine
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]],
proved, tier 0). Ceiling: Ax1 budgets only C0 N^(1/2) points of mass
on top of a full-density N-part, so the forest's growth exponent is
at most 1/2. Existence therefore turns on whether the label-forced
backward tree of a unit root can be built with growth exponent
<= 1/2 for some 3-adic root label.

**Label rigidity.** The design space is one 3-adic number: BX2
transports labels deterministically both ways, so a single
alpha = lambda(root of the planted ray) forces every label in the
forest. There is no per-point freedom to steer growth.

**The closure tool.** Level-k worst-phase Perron lower bounds,
uniform in alpha, decide the negative direction: if at any level
the worst-phase growth exponent of the label-forced forest exceeds
1/2, no S*-style repair exists at all. The realized floors above
1/4 (the level-2 and level-3 phase-average engines, claim ids L95
and L103, and the windowed level-3 engine L130, above 7/16) are the
first rungs of exactly this computation; the door closes
negatively the first time a worst-phase (not average-phase) bound
clears 1/2.

**What a positive answer needs.** A construction: a divergent ray
with a label-compatible backward forest of growth exponent in
(7/16, 1/2] (at least 1/4 by this claim alone), verified as a
class-A member. No such construction is recorded, and the
zero-label escape is unavailable on the ray itself: a divergent
orbit passes odd steps infinitely often (part (ii)), and each
post-odd point is unit-label (L96's Lemma B), so the
thick-forest obligation recurs along the entire orbit.
