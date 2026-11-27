---
name: theory/g1_tower/L3371_mixed_window_value_width
desc: "Exact mixed-window value width, agreeing-bank pin and correctly initialized nested payment."
tags: []
sources: []
id: L3371
statement: |
  For positive rational h_j and rational S_j such that the rows
  1,S,h are independent, let N(u,v)=min sum|z_j| subject to
  sum z_j=u, sum S_j*z_j=v and sum h_j*z_j=0. For integer Y set
  y_j=Y+S_j and K=max_(i<j)|y_i*h_j-y_j*h_i|/(h_i+h_j).
  Then K>0 is the exact norm of z->sum y_j*z_j on h-perp
  with coefficient one-norm. If M=2^E and rho=Y mod M, the
  minimum D_min of N on the nonroot congruence lattice obeys
  M/K <= D_min <= M/K+N(1,-Y)/2.
  If Pi>=max_j|y_j|, then K<=Pi, strictly when every y_j>0.
  The paid optimum r=M/(Pi*D_min) satisfies
  r>=1/(Pi*N(0,1)). For nested full-source mixed windows at
  the same bank, with E'>=E and respective full prices Pi',Pi,
  r'*Pi'>=r*Pi. These bounds do not initialize an arbitrarily
  chosen certificate or assert increasing effective precision.
status: proved
tier: 0
depends_on: ["L3370"]
created: 2026-10-27T20:31:04Z
updated: 2026-10-27T20:40:06Z
---

# theory/g1_tower/L3371_mixed_window_value_width

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3371_mixed_window_value_width/_proof|_proof]]: Exact mixed-window value width, agreeing-bank pin and correctly initialized nested payment.

[[theory/g1_tower/L3371_mixed_window_value_width/evidence/_index|evidence/]]: Exact finite author checks for L3371, with full source, primitive payment and declared limits.

***

Author-recorded, tier 0. The [proof](_proof.md) and
[exact author evidence](evidence/_index.md) have no independent verification.
No proof of L527 is asserted.

## Roadmap

The finite value-width and payment bounds are closed. Neither continuous width nor the tested fixed gain at every qualifying block gives the missing H1 arithmetic estimate.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/_index|The full-source block-value sketch states how this result enters the target argument and where that argument remains open]].
