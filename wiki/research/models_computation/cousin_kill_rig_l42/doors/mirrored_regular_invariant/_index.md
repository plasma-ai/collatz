---
name: research/models_computation/cousin_kill_rig_l42/doors/mirrored_regular_invariant
desc: |
  Dormant door: D' admits the mirrored regular over-approximation
  R' = a*(cb)* U b(cb)*a* U (cb)*a* with a 3-shape parameter table
  (the mirror of D's invariant, claim L18); not needed by the claim
  — the immortal orbit already starts at an encoding in a* — and left
  unformalized until a use case appears. Structural contrast worth
  keeping: D's known cycles avoid its invariant, D' cycles through a*.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:09:46Z
---

# research/models_computation/cousin_kill_rig_l42/doors/mirrored_regular_invariant

[[research/models_computation/cousin_kill_rig_l42/doors/_index|..]]

***

**Dormant** (nothing is wrong; nobody has pushed).

**The approach.** The words visited by D' runs from a* stay inside
the mirrored regular language R' = a*(cb)* U b(cb)*a* U (cb)*a* —
read the inventories of [_proof](../../../../../theory/models_computation/L42_cousin_kill_rig/_proof.md) (i)/(ii): a-phase
words lie in a*(cb)*, b-phase words in b(cb)*a*, c-phase words in
(cb)*a*. A formalized invariant would come with a 3-shape parameter
table mirroring the one for De Mol's D (its regular
over-approximation is claim
[[theory/models_computation/L18_regular_over_approximation/_index|L18]]),
enabling the
same shape-indexed certificate searches on the cousin side that the
D-side table enables.

**Why dormant.** The claim does not need it: the immortal orbit of
(iv) is the run from the encoding a^4 and returns to it, so the kill
rig is complete without any invariant. The structural contrast is
the datum worth keeping: D's known immortal configurations avoid its
regular invariant entirely (claim
[[theory/models_computation/L19_immortal_tag_configurations/_index|L19]]),
while D' cycles THROUGH a* (its 20-word cycle visits a^4, a^6 and
a^9, inside R') — immortality on the cousin side sits exactly on the
encodings.
Formalizing R' becomes worthwhile when a consumer appears (a
cousin-side certificate search keyed on shapes, or the
general-(m, b) door maturing to where per-rig invariants are wanted).
