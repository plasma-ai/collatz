---
name: theory/models_computation/moving_height_blocks/L11478_residue_reference_bound
desc: |
  L11478: The residue reference has an all-height exponential bound and pays any bank of at most h frequencies per fibre above height 12000.
tags: []
sources: []
id: L11478
statement: |
  For sigma in {1,-1}, h>=1 and 1<=k<=h, put P=3^k and N_k=binom(h-1,k-1). Define
  F_(h,k) and R(h)=sum_k (N_k/P) sum_{z=P}^{2P-1} F_(h,k)(z)
  by the actual integer tail and second block in the proof, with reference
  first-survival threshold 2^h*z/P. Put W_0=2^(h-1), rho=29/30.
  Then R(h)<(9/2)W_0*(3267/3500)^h and 3267/3500<rho^2.
  Consequently for h>=12000, any bank of at most h Fourier frequencies
  in each fibre has total absolute native-measure/reference-function
  pairing less than (1/2)W_0*rho^(2h). The complement is not bounded.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:40:00Z
updated: 2026-10-29T03:45:52Z
---

# theory/models_computation/moving_height_blocks/L11478_residue_reference_bound

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L11478_residue_reference_bound/_proof|_proof]]: Complete parity averaging bounds the residue reference at every height and pays a growing bank of Fourier frequencies.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes
only the stated construction and bounds. There is no independent review
or formal verification, and no claim of a proof of Collatz.

**Dependency roles.** The proof derives its parity and carry identities directly. It uses no claim about the distribution of native second blocks.

**Evidence.** The
[[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared exact construction checker]]
reconstructs the constants, finite native witnesses and controls. Its
floating character and sampled-population outputs are diagnostics only.
The unbounded statements follow from the proof, not from a finite panel.

## Roadmap

The signed native complement and the intermediate height range remain open. The reference and paid frequency bank do not prove native contraction.
The
[[research/moving_height_block_potential/source_carry_phase/reference|source/carry construction]]
states the failed stronger assertions, tested repairs and remaining input.
CORE2, HIGH, OH, NW32, D16 and convergence remain open.
