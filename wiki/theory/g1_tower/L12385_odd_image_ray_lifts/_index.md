---
name: theory/g1_tower/L12385_odd_image_ray_lifts
desc: Odd image-ray cosets preserve primitive price and can have much cheaper coefficient lifts than their minimal image scale.
tags: []
sources: []
id: L12385
statement: |
  Let L be an integral polynomial-contact family of finite rank, I its
  complete integer original-image map with rank-two image Lambda, and C
  one fixed positive integer. Let v in Z^2 be primitive with v_1 C+v_0!=0.
  Let h>0 generate {q in Z:q v in Lambda}, choose U0 in L with I(U0)=h v,
  and put K=ker I. Then {U in L:I(U) in Q v}=K+Z U0, and the lifts
  I(U)=q h v with q odd are exactly U0+(K+2 Z U0). Every nonzero scale
  has the same actual primitive image margin; every odd scale also has
  the same common-floor margin before formal coefficient division.
  For the three exact image directions defined by origin_Q,origin_R in
  the retained selected_geometry.json ray records literal_image_first,
  literal_spectrum and wide24_guaranteed, there are coefficient-primitive
  odd-scale lifts with full l1 norm below 2^58,2^61,2^83, and actual/common-floor
  bit margins 15/4,15/(-3),70/59 respectively. Every lift of their minimal
  positive image scale has Euclidean norm greater than 2^73,2^71,2^92,
  respectively. Every lift with nonzero image on each entire ray has l1 norm at least
  2^55,2^57,2^79, respectively. The first two families are the full literal
  grade-20/order-37 contact lattice of seed 65534. The third is the full
  original transport of the local grade-50/order-97 depth-24 family in
  selected_boundaries.json, with original grade65/order112. It is not
  asserted to be the entire original contact lattice. No global l1 optimum
  over all directions or cofinal H1 statement is asserted.
status: proved
tier: 0
depends_on:
- L12381
created: '2026-10-29T17:26:18Z'
updated: 2026-10-29T17:37:48Z
---

# theory/g1_tower/L12385_odd_image_ray_lifts

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12385_odd_image_ray_lifts/_proof|_proof]]: Odd image-ray cosets preserve primitive price and can have much cheaper coefficient lifts than their minimal image scale.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
and the declared exact evidence support the stated scope. No independent
review, cofinal H1 acquisition or whole-target conclusion is asserted.

**How to verify.** Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|owner's exact evidence contract]]. Run
`uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/main.py` from the repository root.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry|The complete-selection argument]]
uses this result to price one fully reduced contact and its original image.

**Dependency role.** [[theory/g1_tower/L12381_prefix_ternary_strata/_index|L12381]]
supplies the complete prefix transport and original-image map of the wide
finite family. The general ray identities are proved directly.

## Roadmap

The stated construction is proved at author scope. Source-conditioned
cofinal pricing remains open in the linked research argument.
