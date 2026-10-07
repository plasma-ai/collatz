---
name: research/models_computation/ms_localization_theorem_l138/doors/margin_without_common_denominator
desc: |
  Dormant door: the margin/Q corollary's converse needs the
  boundary image to admit a common denominator — a Q_{>=0}-valued
  MS certificate whose boundary values do not have one yields
  strictness but no uniform margin, so the cone-side margin
  normalization does not apply to it. Charting which boundary-shape
  classes escape the common-denominator hypothesis (and whether any
  usefully do) is open; nothing downstream needs it.
tags: []
sources: []
status: dormant
created: 2026-07-23T17:20:00Z
updated: 2026-10-07T21:10:42Z
---

# research/models_computation/ms_localization_theorem_l138/doors/margin_without_common_denominator

[[research/models_computation/ms_localization_theorem_l138/doors/_index|..]]

***

**Dormant** (nothing wrong, nobody has pushed).

**The gap.** The margin/Q corollary is an equivalence only over
boundary images with a common denominator: margin-1 maps produce
Q_{>=0}-valued certificates (well-founded when phi's image has a
common denominator, as the proof records), and Q_{>=0}-valued
certificates whose boundary image lies in (1/N) Z_{>=0} rescale
back to margin 1. A certificate whose boundary values have
unbounded denominators is still forced into strict descent by the
theorem's (1)-implies-(2) direction, but the rescaling does not
apply and a uniform margin need not exist, so such a boundary sits
outside the cone-normalized classes that
[[theory/models_computation/L137_macro_step_cone/_index|L137]]
decides. The affine cone classes always carry a common denominator
(their coefficients are finitely many rationals), which is why the
normalization there is lossless; a shape class defined by
genuinely denominator-unbounded values — for instance boundary
values accumulating at a limit from above — would need its own
treatment.

**What pushing would look like.** Either (a) show every
"reasonable" shape class (any class closed under the scalings the
cone normalization uses) is decided by its common-denominator
fragment, closing the gap by a reduction; or (b) exhibit a natural
shape class with denominator-unbounded values whose MS decision
genuinely differs from every fixed-denominator restriction — which
would be the first MS question the localization does not hand
directly to a monovariant search with margins. The well-founded
constraint is severe here: values in Q_{>=0} with strict descent
along T and no uniform margin must still avoid infinite descending
chains on every orbit, which is close to a margin in disguise;
making that precise is the natural first step.
