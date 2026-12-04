---
name: theory/g1_tower/L3877_native_cubic_transport
desc: A shared cubic realizes every pair of rational source forms on complete prefixes, with endpoints, residuals and primitive prices retained.
tags: []
sources: []
id: L3877
statement: >
  Let q in {3,5}, sigma in {-1,1}, and N>=3 complete rows q^D_i u_i+sigma A_i=2^k_i u_(i+1) have positive odd banks, positive odd A_i, positive integers D_i,k_i, and k_i>=2. For every integer h>=0, the map from a rational cubic Q to the two original-source coefficient pairs at phases h and h+1, using the finite series and low parts defined in the proof, is an isomorphism Q^4 to Q^4. Its determinant has binary valuation 6(h+1)+K_(N-2)+K_(N-3)+2. Each form retains the exact endpoint E_h and residual R_h and satisfies a_h u_0+b_h=E_h-R_h. All primitive binary prices of these rational forms are represented by the source congruence lattice Gamma_K after full denominator and gcd normalization. No upper bound on residual outside factors or cofinal gain is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# theory/g1_tower/L3877_native_cubic_transport

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3877_native_cubic_transport/_proof|_proof]]: A shared cubic realizes every pair of rational source forms on complete prefixes, with endpoints, residuals and primitive prices retained.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
whole-pillar conclusion is claimed. The [proof](_proof.md) states every
normalization and the scope of the remaining price gap.

**How to verify.** Read the proof and run the
[evidence entry point](../../../research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/evidence/main.py).
The [[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/_index|evaluated transport argument]]
connects the result to the complete H1 sketch and its controls.

## Roadmap

The stated result is complete at author standing. An upper bound on the
outside factors of the residuals, and a cofinal gain, remain open.
