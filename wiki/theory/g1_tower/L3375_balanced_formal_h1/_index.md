---
name: theory/g1_tower/L3375_balanced_formal_h1
desc: "A complete formal positive-three H1 word has quadratic price and width bounded away from one, with an explicit actual-bank mismatch."
tags: []
sources: []
id: L3375
statement: |
  For j>=1 set d_j=2+floor(log2(j)/2), O_1=0,
  O_(j+1)=O_j+d_j, t_j=ceil(log2(3^O_j*j)), and
  g_j=t_(j+1)-t_j-d_j. The full word of blocks 1^d_j 0^g_j
  at real chart bank Y=2^20+4 satisfies the complete real envelope
  and tending formal H1. With h_j=2^t_j/3^O_j and the complete
  positive source price Pi_j, it satisfies
  Y+[j(j+1)-2]/4<=Pi_j<=Y+j(j+1)-2.
  For every n>=1024 the full mixed width K_n obeys K_n/Pi_n<=8/9.
  This is not an actual integer orbit at Y: at its second anchor
  t=5, R=294914 has actual odd depth 1, while the word prescribes 2.
  Thus formal H1 and the full real-source envelope alone force neither
  bounded price nor width ratio tending to one.
status: proved
tier: 0
depends_on: ["L3371"]
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# theory/g1_tower/L3375_balanced_formal_h1

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3375_balanced_formal_h1/_proof|_proof]]: A complete formal positive-three H1 word has quadratic price and width bounded away from one, with an explicit actual-bank mismatch.

[[theory/g1_tower/L3375_balanced_formal_h1/evidence/_index|evidence/]]: Exact author evidence for L3375, with full-prefix arithmetic and explicit limitations.

***

Author-recorded, tier 0. The [argument](_proof.md) and
[executable author checks](evidence/_index.md) have not been
independently reviewed. No proof of L527 is asserted.

## Roadmap

The formal full-word counterexample is complete, with its integer-bank mismatch explicit. A proof for one actual H1 orbit must use its exact valuations, beyond the real envelope and complete source allocation.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The causal-selection sketch states the role of this result and the remaining actual-H1 arithmetic estimate]].
