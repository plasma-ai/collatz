---
name: theory/g1_tower/L3518_complete_evaluation_kernel_refinement
title: Complete evaluation-kernel refinement
desc: Exact binary kernel updates retain all polynomial corrections and separate an affine target from a covering bound.
tags: []
sources: []
id: L3518
statement: |
  For integers D>=0, n,s>=1, odd h>=1, and rprime=r modulo 2^n, let Lambda(n,r,h) be the degree-at-most-D polynomials H in Z[z] with H(r)=0 modulo 2^n and H(1)=0 modulo h. This lattice has index h*2^n. The map H -> H(rprime)/2^n modulo 2^s from Lambda(n,r,h) is onto, with kernel Lambda(n+s,rprime,h), so the latter has relative index 2^s. For s=1, let B_0,...,B_D be any old lattice basis, epsilon_i=B_i(rprime)/2^n modulo 2, and choose p with epsilon_p=1. A new basis is 2B_p and B_i-epsilon_i B_p for i!=p. An affine target satisfying the old congruences can be updated by the required residual bit times B_p and then reduced in the new kernel. For any basis C_i of the target kernel and any weighted coefficient l1 norm W_b, every target coset has a representative of norm at most one half of sum_i W_b(C_i). No bound on that basis sum follows from the index alone.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T17:01:19Z
---

# Complete evaluation-kernel refinement

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3518_complete_evaluation_kernel_refinement/_proof|_proof]]: Exact binary kernel updates retain all polynomial corrections and separate an affine target from a covering bound.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent review or Lean verification is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images|whole-target construction]] explains the remaining H1 root-separation obligation. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] checks finite witnesses and controls, not an infinite parameter census.

## How to verify

Read the proof and its stated hypotheses. From the repository root run

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/main.py
```

## Roadmap

The stated result has no remaining proof gap at author-recorded standing. H1-specific integer-root escape remains open and is not part of this claim.
