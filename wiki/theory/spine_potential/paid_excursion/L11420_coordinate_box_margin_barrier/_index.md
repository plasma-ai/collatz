---
name: theory/spine_potential/paid_excursion/L11420_coordinate_box_margin_barrier
title: "L11420: Coordinate-box margin barrier"
desc: "Uniformly bounded complete integer bases can have exponentially small coordinate-box margin even when the same binary bank has a robust height-one positive vector."
tags: []
sources: []
id: L11420
statement: |
  Fix coprime integers p>q>=2 with p odd, h>=1 and K>=2. The kernel of an all-one
  h by (K+1) binary bank has a complete integer basis B_i with
  coefficient heights bounded independently of K such that
  min_j L_j(sum a_i B_i)<=(p-q)/p^K whenever |a_i|<=1.
  Here L_j(c)=sum_(l=j)^K c_l(q/p)^(K-l).
  The same bank contains c=x^K-1, with height1 and
  min_j L_j(c)=1-(q/p)^K>=1-q/p. Thus bounded height and
  saturation do not imply a useful margin in a box of basis coordinates.
  This does not refute the coefficient-normalized rounding criterion.
status: proved
tier: 0
depends_on: ["L11419"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:05:34Z
---

# L11420: Coordinate-box margin barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11420_coordinate_box_margin_barrier/_proof|_proof]]: Uniformly bounded complete integer bases can have exponentially small coordinate-box margin even when the same binary bank has a robust height-one positive vector.

***

The failure and its repair are separated: [[theory/spine_potential/paid_excursion/L11419_short_span_suffix_rounding/_index|L11419 normalizes the polynomial and permits large real basis coordinates]]. This barrier does not prohibit adapted short spans.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/_index|exact retained witnesses]] check finite constructions and controls. They imply no unproved asymptotic estimate and confer no independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|whole-source sketch and joint height-margin gap]] distinguish this result from the open native exclusions and L529.
