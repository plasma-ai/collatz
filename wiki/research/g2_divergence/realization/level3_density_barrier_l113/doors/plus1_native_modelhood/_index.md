---
name: research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood
desc: |
  Open door: re-emit a +1-native level-3 witness whose cap has a
  valid derivation. The draft accounting (odd-shift slop <= 1) is
  refuted -- deficits double under even steps, exact counterexample
  paths on the emitted witness -- and the corrected run-grouped
  deficit lemma demands root size >= 10748, above the emitted
  10059. The theorem does not need this door (the +1 barrier rides
  L16 transport, and no +1 model is constructed); success would give
  the first +1 modelhood proof and a second, transport-free proof of
  the +1 barrier.
tags: []
sources: []
status: open
created: 2026-07-23T22:00:00Z
updated: 2026-10-07T22:33:19Z
---

# research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood

[[research/g2_divergence/realization/level3_density_barrier_l113/doors/_index|..]]

***

**Status: open.**

**The goal.** Prove R1-exact modelhood for a +1-sign level-3 unfolding
directly, so that the +1 half of the barrier stands on a native witness
instead of the
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
certificate transport that _proof.md section 4 uses. The theorem is
complete without this door; its value is a second, transport-free proof
of the +1 half and a template for native both-sign witnesses at higher
levels.

**What is refuted (do not retry).** The draft cap argument asserted
sizes >= c beta(e, o) - 1 along the +1 unfolding "because the odd
shifts sum to at most 1". This is refuted by exact computation on the
emitted +1 witness itself (root size 10059, root class 2): the odd
step's -1/3 deficit is doubled by every subsequent even step, so the
path O,E,E already has deficit 4/3 > 1 and O,E^10 has deficit 1024/3.
Deficits are unbounded along even runs; every "sizes >= c beta minus
bounded slop" accounting fails the same way. The machine checks live in
the claim's `evidence/main.py`.

**The corrected route (viable, unexecuted).** Group deficits by odd
runs and bound the occupancy: an occupied depth-d prefix has
beta >= 1/(C0 lam^d), giving normalized deficit <= C0/(2(1 - lam)) and
hence the corrected cap requirement root size c >=
C0/(1 - lam)^2 + C0/(2(1 - lam)) = 10747.21..., i.e. c >= 10748.
Executing the door means: re-emit the +1 witness at root >= 10748,
prove the run-grouped deficit lemma cleanly, and re-verify the cap and
size floor (the floor already survives the corrected accounting at the
old root: min size >= 49.63 >= 1). The Perron certificate side needs no
change -- the sweep certificate is sign-blind and already verified.
