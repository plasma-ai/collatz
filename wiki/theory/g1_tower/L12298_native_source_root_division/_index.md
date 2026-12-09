---
name: theory/g1_tower/L12298_native_source_root_division
title: A complete native root-division fiber and a cheaper joint quotient
desc: At one unchanged actual source and order, a fixed source-root quotient requires a large integral multiplier and every lift is expensive, while a different jointly selected quotient is much cheaper.
tags: []
sources: []
id: L12298
statement: |
  Let F be the complete literal even-letter series of shortcut source
  x0=27, C=28, and let K_24 have deg Q0<=23, deg Qj<=22 for j=1,...,4,
  and P(z,F)=O(z^46). Count only Q1,...,Q4, and keep the original
  image J_P(X)=3^23 P(2/3,-X). There is a cost-315 contact with
  J_P=(X-28)R, where R=(26339712,251866176,257973912,7300248)
  in increasing X-degree. The least positive integer d for which dR
  belongs to the full original image lattice is exactly 2^41. Every
  integral lift of this image has counted cost at least 14045007;
  a retained lift has cost 845324957446. Dividing R by its content24
  changes the least multiplier to 24*2^41 and gives the same first
  attainable image. At this same source and order there are complete
  native contacts A,B of costs6244,1430 with J_A=(X-28)J_B and
  J_B=(-122561810304,-470002297584,-687862052208,-282563455083,0).
  Thus J_B is positive-root-free and J_B(28)=-3*2^51. The complete
  original-value gcd is 2^51, whereas the profile exponent is50.
  The fixed-quotient lower bound is not a bound on jointly selected
  quotients and implies no cofinal obstruction or actual-H1 supplier.
status: proved
tier: 0
depends_on: [L12288]
created: 2026-10-29T18:45:00Z
updated: 2026-12-09T08:08:24Z
---

# A complete native root-division fiber and a cheaper joint quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12298_native_source_root_division/_proof|_proof]]: Full integer-kernel reconstruction proves the exact image multiplier; the original value bound prices every representative, and complete coefficient witnesses establish the joint comparison.

[[theory/g1_tower/L12298_native_source_root_division/evidence/_index|evidence/]]: Complete integer-image reconstruction and coefficient replay for fixed and joint quotients, direct elimination, cumulative transport and formal checkpoint controls.

***

**Standing.** Author-recorded finite result, tier 0. The full integer
image is recomputed by the [evidence entry point](evidence/main.py);
the [proof](_proof.md) gives the complete-fiber lower bound. All tuple
coefficients, including the determined constant heads, are retained.

This separates two repairs of the same-source root obstruction. Dividing
one prescribed image by its source root can be expensive in **every**
integral representative. Selecting the root contact and its quotient
together can be much cheaper at the same order. Neither observation
settles the cofinal affordable-nonroot link in
[[research/spine_potential/g1_tower_kill_l527/native_image_fibers|the complete native-image argument]].

The associated
[[research/spine_potential/g1_tower_kill_l527/native_root_repairs|root-module and elimination analysis]]
keeps the full contact order, all removed coefficient content, and the
degree cost of the differential repair. The evidence also replays those
finite identities and the literal controls in
[[theory/g1_tower/L12299_literal_h1_approximation_controls/_index|L12299]].

## Roadmap

The stated finite complete-fiber comparison of fixed versus jointly selected source-root quotients is closed at author standing (tier 0; no independent review or Lean formalization). Proving the cofinal affordable-nonroot link in [[research/spine_potential/g1_tower_kill_l527/native_image_fibers|the native-image argument]] remains open.
