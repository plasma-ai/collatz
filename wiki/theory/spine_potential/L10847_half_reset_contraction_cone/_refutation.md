---
name: theory/spine_potential/L10847_half_reset_contraction_cone/_refutation
desc: "A half-reset can send an immediately killed head law to an expanding all-odd head."
tags: []
sources: []
created: 2026-10-28T22:37:23Z
updated: 2026-10-28T22:37:23Z
---

# theory/spine_potential/L10847_half_reset_contraction_cone/_refutation

***

**Verification.** Author-recorded exact refutation of the [stated claim](_index.md), with no independent tier.

Take a=delta_81809. The exact first window has length 16, odd count 8,
and endpoint R(81809)=8191<=81809/2. Therefore gamma(81809)=1 and a satisfies
every stated head-contraction inequality, since all its positive ages vanish.
But Q a=(6561/65536)^sigma delta_8191. The next window has length 12 and
all 12 steps odd, with R(8191)=1062881 and multiplier 531441/4096=(3/2)^12.
It survives the root's half threshold. Its age-1 to age-0 ratio is
(531441/4096)^sigma>1, approximately 5.490138, in band H=12.

This is an actual positive integer path. Multiplying a by w(81809) preserves
the counterexample. Its output 8191 is 1 mod 3, so the image guard does not
repair the claim. The arithmetic fixture also underlies
[[theory/spine_potential/L10842_first_progression_member_flat_bound/_index|the first-member flatness obstruction]],
but the inference refuted here is the invariance of the head-contraction cone.
Neither contraction for the one fixed complete b nor an unspecified larger
band cutoff is refuted by this atom.
