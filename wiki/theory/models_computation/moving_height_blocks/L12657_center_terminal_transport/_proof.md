---
name: theory/models_computation/moving_height_blocks/L12657_center_terminal_transport/_proof
desc: |
  L12657: Author argument at its exact native and conditional scope.
tags: []
sources: []
created: 2026-10-29T13:10:00Z
updated: 2026-10-29T13:10:00Z
---

# theory/models_computation/moving_height_blocks/L12657_center_terminal_transport/_proof

***

The complete construction and argument are in
[[research/moving_height_block_potential/source_carry_phase/native_transport/signed_smoothing/_index|the center allocation, terminal telescoping and signed-norm proof]].
For p_i=(d_i)_+ and n_j=(-d_j)_+, write A_c=sum_i K_ci p_i,
B_c=sum_j K_cj n_j. The feasible flow is
p_i K_ci n_j K_cj/max(A_c,B_c), or zero when either sum vanishes.
Its rows and columns are bounded by the source capacities, and the
center flow is min(A_c,B_c). This proves the stated residual exactly.
Nonnegative smoothing is positive-part subadditive.

Native fields use the full word bijection, original guards, unequal
capacities and freezes. Telescoping gives sum g=sum_r sum d_r; apply
the existing terminal inequalities before taking any positive part.
The p and Y consumers retain their separate constants and thresholds.
Cauchy-Schwarz on each full slice, keeping its signed constant component,
gives the final norm expression. These arguments neither posit an
independent law for the fixed second word nor prove its uniform norm.

**Verification record.** Author-recorded argument and exact finite checks; no independent review. The linked mathematical pages supply the complete retained argument and qualifications.
