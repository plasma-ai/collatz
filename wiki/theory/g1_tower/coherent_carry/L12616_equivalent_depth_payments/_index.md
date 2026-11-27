---
name: theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments
desc: Universal original-height bill, bounded accumulated depth, and fresh-depth second-moment bounds are equivalent with changed constants.
tags: []
sources: []
id: L12616
statement: |
  Let x_n be the shortcut-3x+1 orbit of a positive odd integer M<2^B,
  d_n=v_2(x_n+1), D(N)=sum_{n<N}d_n,
  W(x)=max_{h>=0}(D_x(h)-2h-S_x(h)^2), and
  Q(N)=sum_{n<N, x_n even}(v_2(x_n+2)-1)^2.
  The following universal bounds are equivalent, allowing different finite
  nonnegative constants and different finite nonnegative functions of B:
  (i) W(x_N)-W(M)+D(N)-2N<=C_0 N+G_0(B);
  (ii) D(N)<=CN+G(B); (iii) Q(N)<=C_1 N+G_1(B).
  Each bound would exclude positive integer orbits whose tie-inclusive pd
  checkpoint depths tend to infinity.
status: proved
tier: 0
depends_on: [L12610, L12612]
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:40:10Z
---

# theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12616_equivalent_depth_payments/_proof|_proof]]: Universal original-height bill, bounded accumulated depth, and fresh-depth second-moment bounds are equivalent with changed constants.

***

**Standing.** Author-recorded proof, tier 0. No independent review is recorded.

The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/source_payment|source-payment analysis]] uses the equivalence to identify the precise cumulative supplier. No one of the three bounds is proved here. No converse from L527 to the universal bounds, and no strict weakening of L527, is asserted.

**Dependency roles.** [[theory/g1_tower/coherent_carry/L12612_actual_word_phase/_index|L12612 supplies the finite potential, cutoff and original-height bound]]. [[theory/g1_tower/coherent_carry/L12610_h1_depth_average/_index|L12610 supplies the H1 lower estimate for the conditional consequence]].

The [proof](_proof.md) supplies the mathematical warrant.
The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|shared evidence entry point]] reconstructs the finite fixtures; it does not establish an infinite conclusion from samples.

## Roadmap

The stated result is complete. The [[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|cumulative original-height bill]] remains open.
