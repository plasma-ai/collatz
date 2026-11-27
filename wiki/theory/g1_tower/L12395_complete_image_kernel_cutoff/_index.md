---
name: theory/g1_tower/L12395_complete_image_kernel_cutoff
desc: A whole odd-dual cutoff separates image-kernel restrictions from the Schur quotient.
tags: []
sources: []
id: L12395
statement: |
  For a full joint contact class with difference lattice Gamma, let
  L0=ker(I|Gamma), V0=span L0, sigma=lambda_1(L0*) and let mu_I be
  the odd-dual minimum in V0-perp, equivalently in the projected quotient
  with its full Schur metric. Then min(sigma,mu_I)<=mu<=mu_I.
  If mu_I<=sigma then mu=mu_I; if mu_I<sigma every minimizing odd
  dual vanishes on L0. Equality may admit nonvanishing minimizers.
  Take sigma=infinity if L0=0. For the literal integral lattice K(n,N),
  n>=1, the complete image kernel is (3z-2)K(n-1,N); multiplication
  by 3z-2 changes the full padded coefficient l2 norm by a factor between1
  and5. No collapse to the quotient is asserted for arbitrary H1 sources.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:28:50Z
---

# theory/g1_tower/L12395_complete_image_kernel_cutoff

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12395_complete_image_kernel_cutoff/_proof|_proof]]: A whole odd-dual cutoff separates image-kernel restrictions from the Schur quotient.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
establishes exactly the card's scope. No independent whole-statement review
or Lean proof is claimed; L527 remains open.

**How to verify.** Read the argument and run
[[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/evidence/_index|the complete exact evidence entry point]],
whose finite checks and asymptotic limitations are stated separately.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/direct_confluence/complete_classes/_index|The full-class research sketch]]
places this result beside the unresolved arbitrary-H1 price estimate.

## Roadmap

The stated result is established at author scope.
The whole H1 supplier and useful increasing-excess estimate remain open.
