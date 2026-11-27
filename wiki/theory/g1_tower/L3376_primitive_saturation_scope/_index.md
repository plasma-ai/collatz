---
name: theory/g1_tower/L3376_primitive_saturation_scope
desc: "All-order primitive saturation with future-certified precision and a distinct causal optimum with unchanged primitive precision."
tags: []
sources: []
id: L3376
statement: |
  For k=6+4096l, l>=1, the actual positive-three seed 2^k-1
  has a qualifying anchor at k+6 and a rank-two full-source mixed
  window on cuts 0,k+3,k+6. At independently future-certified E=3k
  it admits a primitive unit-value certificate with paid ratio r
  satisfying 1/r<=1+33*(3/4)^k. Hence no fixed later gain c>1 is
  forced for every such old certificate or best containing family.
  At causal E=k+9 the same window's complete optimum is instead
  plus or minus (512,0), whose primitive effective precision is k
  and paid ratio tends to 16/79. In the extended window including
  cut k+10, a primitive image of effective e>k and ratio>=epsilon
  requires e>=k+k*log2(3)+log2(epsilon)-log2(3077/243).
  These are varying-bank, fixed-window statements; they do not
  refute a causal growing-window H1 selector.
status: proved
tier: 0
depends_on: ["L3360", "L3370", "L3371", "L3372"]
created: 2026-10-27T23:30:00Z
updated: 2026-10-27T23:34:58Z
---

# theory/g1_tower/L3376_primitive_saturation_scope

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3376_primitive_saturation_scope/_proof|_proof]]: All-order primitive saturation with future-certified precision and a distinct causal optimum with unchanged primitive precision.

[[theory/g1_tower/L3376_primitive_saturation_scope/evidence/_index|evidence/]]: Exact author evidence for L3376, with full-prefix arithmetic and explicit limitations.

***

Author-recorded, tier 0. The [argument](_proof.md) and
[executable author checks](evidence/_index.md) have not been
independently reviewed. No proof of L527 is asserted.

## Roadmap

The future-precision gain claim and the causal precision delay are settled for this family. Source-window growth and the explicitly primitive selector of L3372 remain available; their H1 size gain is open.

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/current_rows/ordered_blocks/block_values/causal_selection/_index|The causal-selection sketch states the role of this result and the remaining actual-H1 arithmetic estimate]].
