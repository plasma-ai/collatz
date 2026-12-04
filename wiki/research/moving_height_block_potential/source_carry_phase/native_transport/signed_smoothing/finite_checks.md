---
name: research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/finite_checks
desc: |
  Exact complete-core center and terminal payments, high-cell expansion, and their precise finite scope.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-12-04T04:12:38Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/finite_checks

***

## Exact complete-population payments

[[theory/models_computation/moving_height_blocks/L12660_finite_center_terminal_payments/_proof|The proof page of L12660]] holds the exact two-step bounds for the complete native populations at h12, h14 and h16, with their arithmetic contract. They are outward upper certificates for CENTER_(mode,2), TC_(mode,2) and the signed Cauchy norm, each divided by its allowance.

At h12 the whole-core signed terminal debts are positive, approximately
0.05272145 L_p and0.00753502 L_Y. At h16 both are negative. Zero
whole-core drift is not an all-height identity. The proposed uniform
thresholds retain their positive allowances.

## Local terminal contraction still fails

For the four-source cells

    h75: x=3558041424740990114919+2^73 q, q=4,5,6,7,
    h90: x=8261535110399321114279479+2^88 q, q=4,5,6,7,

all originals remain in the unchanged native core. Their net terminal
debts, divided by their own initial mass, satisfy

|h|G_p/I_p within cell|G_Y/J_0 within cell|
|---|---|---|
|75|>3.4105027|>3.5842696|
|90|>5.7912306|>5.8084690|

Temporal cancellation does not prove local contraction or pay every
cell from only that cell's initial mass. Whole-height transport can
still use all actual suppliers. These examples do not refute its global
allowance.

The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/terminal_potential|distinct-sign witness]]
also shows that p and Y capacities must remain separate. The
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/spectral_limits|native isotropy counterexample]]
identifies a specific failed norm shortcut, not failure of these finite
payments.

## Verification and limits

All finite conclusions have author standing only. Run the
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/evidence/_index|shared exact evidence]]
from the repository root. The full run also tests every native Walsh
character at h12,14,16, the exact uniform constants, the original seven
block-descent witnesses, and the native controls3x-1 at5,17 and5x+1
at13,17,27. Those controls have no original boundary descent through32.

No finite height census supplies the uniform TC or CENTER estimate,
the character hypothesis, HIGH, later AW, pointwise TAIL, D16 or
convergence. No independent verification tier is asserted.
