---
name: theory/g1_tower/L3878_prefix_class_price
desc: The best source-class-certified primitive gain is bounded above and below by the canonical positive residue, isolating the stabilization gap.
tags: []
sources: []
id: L3878
statement: >
  Let K and rho be integers with K>=1 and 0<rho<2^K. Over primitive nonzero integer forms A u+B that never vanish on the positive integer class rho+2^K Z, assign any nonnegative integer valuation V valid throughout that class and the gain V-log2 max(|A|,|B|). The supremum G_K(rho) of such gains satisfies min(log2 rho-1,floor(K/2))<=G_K(rho)<=log2(rho+1). For a coherent sequence of classes with K tending to infinity, unbounded gain is equivalent to unbounded canonical residues. This gives no exclusion of stabilization for an H1 word.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# theory/g1_tower/L3878_prefix_class_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3878_prefix_class_price/_proof|_proof]]: The best source-class-certified primitive gain is bounded above and below by the canonical positive residue, isolating the stabilization gap.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
whole-pillar conclusion is claimed. The [proof](_proof.md) states every
normalization and the scope of the remaining price gap.

**How to verify.** Read the proof and run the
[evidence entry point](../../../research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/evidence/main.py).
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/_index|evaluated transport argument]]
connects the result to the complete H1 sketch and its controls.

## Roadmap

The stated result is complete at author standing. Whether H1 ancestry
excludes stabilization of the canonical positive residues remains open.
