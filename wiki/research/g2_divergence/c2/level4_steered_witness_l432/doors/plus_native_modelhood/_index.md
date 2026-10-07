---
name: research/g2_divergence/c2/level4_steered_witness_l432/doors/plus_native_modelhood
desc: |
  Door on L432: construct a native eps = +1 steered unfolding cap
  instead of riding the L16 transport. The R1 size law at +1 sends
  s to (2s - 1)/3 < (2/3) s, so the size-floor induction that
  drives the -1 modelhood fails in direction; the analogous level-3
  draft was refuted on exactly this point. Transport makes the
  route unnecessary for every stated consequence. Dormant.
tags: []
sources: []
status: dormant
created: 2026-07-23T22:30:00Z
updated: 2026-10-07T21:03:35Z
---

# research/g2_divergence/c2/level4_steered_witness_l432/doors/plus_native_modelhood

[[research/g2_divergence/c2/level4_steered_witness_l432/doors/_index|..]]

***

**Target.** An eps = +1 NATIVE steered witness at level 4: an
unfolding of the mirrored schedule proved R1-exact directly, without
routing the +1 half of any consequence through the
[[theory/g2_divergence/c2/L16_negation_transfer_isomorphism/_index|L16]]
negation
transport.

**The obstruction.** The steered-witness lemma's size-floor step
(_proof.md section 3, Step 2) is sign-asymmetric. At eps = -1 the odd
size law s -> (2s + 1)/3 exceeds (2/3) s, so sizes stay above
c F(e, o) and above the floor c/C0 by induction. At eps = +1 the law
is s -> (2s - 1)/3 < (2/3) s: deficits against the ideal geometric
profile c F(e, o) GROW under subsequent even steps (doubling doubles
the deficit), so the induction fails in direction and no root size
fixes it uniformly along deep odd-heavy paths without a genuinely
different argument. The level-3 analog of this route was attempted
and refuted on exactly this point -- the drafted +1 root size was
shown insufficient once deficit doubling was accounted -- which is
why the level-3 and level-4 constructions both claim -1-native
modelhood only.

**Why dormant rather than open.** Every stated consequence of the
witness already reaches eps = +1 through the L16 transport with
identical certificate data, the same lam (consumed in
[[theory/g2_divergence/c2/L164_level4_barrier_bracket/_index|L164]]'s barrier
clause), and the
mirrored +1 certificate is machine-verified as corroboration; a
native +1 model would add no strength to any current claim. The
route is not proved impossible -- a shifted-weight argument tracking
the deficit exactly (e.g. certifying over the shifted variable
2s - 1 or pricing the deficit into the Perron vector) is untried at
any level -- so the door stays dormant, not walled: reopen it only
if some future consumer genuinely needs +1-native structure rather
than transported consequences. The level-3
[[research/g2_divergence/realization/level3_density_barrier_l113/doors/plus1_native_modelhood/_index|+1-native-modelhood
door]] records one such deficit-tracking route, unexecuted: group the
deficits by odd runs and raise the root size from C0/(1 - lam)^2 to
C0/(1 - lam)^2 + C0/(2(1 - lam)); its lemma is not proved there.
