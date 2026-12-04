---
name: theory/g0_cycles/L2713_zero_block_carry_transfer
desc: "A complete zero-height block transports an exact dyadic entrance lattice to a ternary exit lattice, with a terminal valuation exclusion."
tags: []
sources: []
id: L2713
statement: |
  Let a positive ordinary unit paired source have a maximal block of r>=1
  zero-height input phases i,...,i+r-1 and nonzero terminal height H_e,
  e=i+r. Let w be its positive normalized word, c=sum(w), and U=P-Q
  be nonzero throughout. Then c=v2(U_i), 2^c U_e=3^r U_i and
  2^c S_e=3^r S_i+2*rho(w). The complete integer target paths having
  q=0 at those input phases, 0<R<S, and terminal v2(R_e)<=H_e are
  R_i=P_i+2^c*z, R_e=P_e+3^r*z, where z is an integer with
  -floor(P_i/2^c)<=z<=floor(Q_i/2^c), excluding exactly
  z=-P_e*(3^r)^(-1) modulo 2^(H_e+1).
  Writing k=R-P=A*U+eta with 0<=eta<abs(U), these paths satisfy
  A_e=A_i and eta_i=2^c*j, eta_e=3^r*j for one integer
  0<=j<abs(U_i)/2^c. This is local transfer, not periodic target supply.
status: proved
tier: 0
depends_on: [L2709]
created: 2026-10-28T02:53:09Z
updated: 2026-10-28T03:01:05Z
---

# theory/g0_cycles/L2713_zero_block_carry_transfer

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2713_zero_block_carry_transfer/_proof|_proof]]: A complete zero-height block transports an exact dyadic entrance lattice to a ternary exit lattice, with a terminal valuation exclusion.

***

The [proof](_proof.md) gives exact local attainability and both
remainder lattices. Ordinary integrality is used before division;
rational zero-block identities alone do not give these lattice points.
The remaining task is simultaneous selection across the intervening
nonzero-height segments and the original periodic target seam.

**Standing:** author-recorded proof, tier 0. No independent verification or solution of the complete ordinary-unit half-target implication is asserted.

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/_index|zero-block selection analysis]] explains the role and remaining gap. The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/zero_blocks/evidence/_index|shared executable evidence]] reconstructs the finite controls from exact inputs.

## Roadmap

The stated claim has no remaining mathematical obligation at author standing.
