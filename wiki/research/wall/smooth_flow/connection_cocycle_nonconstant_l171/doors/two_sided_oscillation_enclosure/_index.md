---
name: research/wall/smooth_flow/connection_cocycle_nonconstant_l171/doors/two_sided_oscillation_enclosure
desc: |
  Dormant door: certify osc(E) two-sidedly (an adaptive interval
  cover of one clock period bounds sup E and inf E from both sides,
  the same machinery that certifies the L178 upper bound), replacing
  the two-pin floor by an enclosure of the oscillation itself. The
  machinery exists; no consumer demands the upper side for the
  undeformed map.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T21:11:36Z
---

# research/wall/smooth_flow/connection_cocycle_nonconstant_l171/doors/two_sided_oscillation_enclosure

[[research/wall/smooth_flow/connection_cocycle_nonconstant_l171/doors/_index|..]]

***

**Status: dormant** (a refinement, not a gap; nothing on the claim
page or its consumers needs it).

**The approach.** The claim certifies a FLOOR: two pins with
disjoint E-enclosures. The full invariant is osc(E) = sup E - inf E
over one clock period, and the family already contains the
machinery to enclose it two-sidedly: cover a superset of one
s0-clock period by adaptive boxes, evaluate E on each box with the
mean-value forms, and read sup/inf enclosures off the cover -- this
is exactly how
[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178]]
certifies its UPPER bound for the deformed map's oscillation.
Applied to f_C itself it would replace the floor 0.00398479854300
by an enclosure of osc(E) (an uncertified evaluation, with no
retained record, put the true value near 3.98480e-3 with the two
pins within grid distance of the true extremes, so the floor is
expected to be nearly sharp; L171 records only that the pins sit
near the extremes of E over one clock period).

**What opening it would take.** A consumer that needs the upper
side for the UNDEFORMED map -- for instance a quantitative
comparison of connection moduli across a family of extensions, or a
sharp-constant statement in which the floor's slack matters. None
of the family's standing conclusions is of that shape: the
embedding kill of
[[theory/wall/smooth_flow/L177_flow_embedding_criterion/_index|L177]]
consumes only osc(E) > 0, and the annihilation verdict of
[[theory/wall/smooth_flow/L178_stage2_annihilation_test/_index|L178]]
compares its deformed upper bound against L171's floor, where
slack in the floor only makes the kill margin conservative.
