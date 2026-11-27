---
name: theory/g1_tower/L3860_mass_preserving_norm_loss
desc: A single positive cycle supplies zero-mass-cost coarsenings with linear complete primitive norm loss.
tags: []
sources: []
id: L3860
statement: |
  For nonzero inputs with nonzero sum z, append -z, divide by the full
  gcd, let H be the largest absolute coordinate and W the product of
  outside-{2,3} parts, and set R=H/W. For every integer r>=1, the
  positive primitive row 4^r=3^r+sum_(i=0..r-1)4^i 3^(r-1-i) has R=4^r.
  It is the normalized length-2r prefix of the fixed shortcut orbit
  1 -> 2 -> 1, with original x+1 source bank 2 and complete gcd 2.
  Merging all toll columns into one output and leaving the source whole
  has only zero-one coefficients and unchanged expanded mass 4^r.
  The two-output complete norm is 4^r/(4^r-3^r), height 4^r, and defect
  D=log2(4^r-3^r)=2r+o(1). Thus zero logarithmic mass amplification
  does not imply sublinear complete-norm defect, even on a single
  fixed positive-integer orbit. This example has m/N=1/2, not H1.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:40:00Z
updated: 2026-10-27T23:51:57Z
---

# theory/g1_tower/L3860_mass_preserving_norm_loss

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3860_mass_preserving_norm_loss/_proof|_proof]]: Proof and exact scope of L3860.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes the stated scope. No independent verification or proof of L527 is asserted.

The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/_index|coupled-column argument]] states how this result changes the paid-transport construction and which cofinal inputs remain open. Its [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/coherent_transport/paid_consumers/coupled_columns/evidence/_index|executable evidence]] reconstructs the finite witnesses and control charts; the general assertions rest on the written proof.

## Roadmap

The stated result is complete at author standing. The cofinal complete-norm and ranked-support estimates remain open in the linked research argument.
