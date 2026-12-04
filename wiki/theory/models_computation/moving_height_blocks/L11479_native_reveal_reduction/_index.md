---
name: theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction
desc: |
  L11479: An exact native reveal identity and a sufficient aggregate odd-imbalance estimate for the original two-block core.
tags: []
sources: []
id: L11479
statement: |
  Use the exact original population A_h, auxiliary second clock H,
  native inventory Qhat_core and first-modulus projection Lhat_core
  defined in the proof, preserving both core first-word families.
  Revealing actual second-word bits gives the finite identity
  Qhat_core-Lhat_core=sum_r Delta_r. With M_r, I_h, U_r and P_h
  defined in the proof, Qhat_core<=c0^-1*(I_h+P_h) and
  I_h<(3/2)W_0*lambda^(2h), where c0=1/[2(1-2^(-3/2))].
  For every h>=71, P_h<=(1/2)W_0*(29/30)^(2h) implies CORE2:
  W_core<(49/18)W_0*(29/30)^(2h). The bound on P_h is not asserted.
status: proved
tier: 0
depends_on: [L9782]
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:45:52Z
---

# theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L11479_native_reveal_reduction/_proof|_proof]]: Exact native parity reveals express the phase residual and give a sufficient aggregate odd-imbalance estimate for the two-block core.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the stated construction and bounds. There is no independent review
or formal verification, and no claim of a proof of Collatz.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_index|L9782 supplies the native upper cover, clock-exception payment and first-modulus projection]]. Its exact constants and original core families are retained.

**Evidence.** The
[[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared exact construction checker]]
reconstructs the constants, finite native witnesses and controls. Its
floating character and sampled-population outputs are diagnostics only.
The unbounded statements follow from the proof, not from a finite panel.

## Roadmap

The aggregate signed increment bound OH and the guarded positive-variation bound remain open. Neither is replaced by a local cell or a sampled average. Relative continuation after the absolute two-block bound is a separate gap.
The
[[research/moving_height_block_potential/source_carry_phase/reveal|source/carry construction]]
states the failed stronger assertions, tested repairs and remaining input.
CORE2, HIGH, OH, NW32, D16 and convergence remain open.
