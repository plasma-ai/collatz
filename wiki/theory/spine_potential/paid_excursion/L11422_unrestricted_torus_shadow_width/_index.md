---
name: theory/spine_potential/paid_excursion/L11422_unrestricted_torus_shadow_width
title: "L11422: Unrestricted torus shadow width"
desc: "Every non-annihilating integer multiplier of the binary native shadow retains torus covering width at least two over p."
tags: []
sources: []
id: L11422
statement: |
  Let p>q>=2 be coprime and G in Z[z] satisfy G(p/q)!=0.
  Write H(z)=G(z)(z-1)/(p-qz)=sum_(j>=0)h_j z^j.
  The subset-sum shadow {sum h_j e_j mod1 : e_j in {0,1}}
  cannot be covered by a closed torus arc of length less than2/p.
  The bound is attained by G=1. The non-annihilation assumption
  is essential: G=p-qz has real shadow diameter2 but torus width0.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T19:05:34Z
---

# L11422: Unrestricted torus shadow width

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11422_unrestricted_torus_shadow_width/_proof|_proof]]: Every non-annihilating integer multiplier of the binary native shadow retains torus covering width at least two over p.

***

The proof is elementary and does not import a published interval-exclusion theorem. Its unrestricted-word quantifier leaves actual-source restrictions available.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/evidence/_index|exact retained witnesses]] check finite constructions and controls. They imply no unproved asymptotic estimate and confer no independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/primitive_selection/_index|whole-source sketch and joint height-margin gap]] distinguish this result from the open native exclusions and L529.
