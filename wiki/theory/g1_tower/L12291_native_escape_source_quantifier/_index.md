---
name: theory/g1_tower/L12291_native_escape_source_quantifier
title: A native nonroot cannot be transferred to a different source
desc: "The actual source C=28 gives a norm-three native image that vanishes at 28 but escapes 2 below the source-28 capture threshold."
tags: []
sources: []
id: L12291
statement: |
  Let F be the literal even-letter series of the shortcut orbit starting at
  27 and let C=28. At n=43, N=84, G=(1-2z)F is an integral polynomial
  of degree 42. The native contact P=(1-2z)Y-G has nonconstant
  coefficient 1-norm three and original image J(X)=3^41(X-28).
  Its complete profile exponent is mu_43=96 and
  3*3^42*M_28(43)<2^96, with M_C(n) as in L12288.
  Thus a native image nonzero at the candidate source 2 can vanish at
  the actual positive source even when its price is below the latter's
  capture allowance. A one-image transfer must keep the source fixed.
status: proved
tier: 0
depends_on: [L12288]
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T16:01:43Z
---

# A native nonroot cannot be transferred to a different source

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12291_native_escape_source_quantifier/_proof|_proof]]: The actual source C=28 gives a norm-three native image that vanishes at 28 but escapes 2 below the source-28 capture threshold.

***

The exact counterexample concerns the source argument of a selected image.
It does not contradict
[[theory/g1_tower/L12288_native_dyadic_profile_content/_index|L12288's original-source divisor and size bound]].
Those bounds apply at the same source supplied by the literal orbit.
Five independent degree-four images would avoid a common root at every
source, but one image nonzero at one source supplies no such guarantee.

The [proof](_proof.md) gives the complete argument. [[theory/g1_tower/L12295_filtered_native_image_witness/evidence/_index|The retained exact evidence]] checks its finite witnesses.

**Standing.** Author-recorded proof, tier 0. No independent verification or solution of L527 is asserted.

## Roadmap

The stated result is established at author standing. The remaining joint integral price on one actual positive H1 source is recorded in [[research/spine_potential/g1_tower_kill_l527/native_image_fibers|the complete native-image argument]].
