---
name: theory/g0_cycles/unit_support/L7874_equal_length_arc_pairs
desc: |
  An exact endpoint criterion for equal-length arc-pair neighbors.
tags: []
sources: []
id: L7874
statement: |
  In a literal path or cycle for m*n+c=2^a*n_next with odd m>=3,
  c in {-1,1}, and distinct pairwise-coprime positive odd states prime
  to m, take two different starting positions j,j' and arcs of the same
  positive length d, both within the path, or d<k on a k-cycle. Define
  2^A_(j,d)*n_(j+d)=m^d*n_j+c_(j,d). The quotient of the two arc
  ratio products has reduced numerator and denominator differing by
  one in absolute value exactly when
  |n_j'*c_(j,d)-n_j*c_(j',d)|=2^min(A_(j,d),A_(j',d)). For d=1 this
  is |n_j-n_j'|=2^min(a_j,a_j'). These products have coefficient weight
  zero and both reduced coordinates prime to m, so they are not eligible
  weight-one rows.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7874_equal_length_arc_pairs

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7874_equal_length_arc_pairs/_proof|_proof]]: Author argument with exact hypotheses, controls and limits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. Every stated conditional premise remains an
explicit assumption; no cycle-exclusion result or independent tier follows.

**Dependency roles.**

The proof uses no other claim as a premise.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7876_signature_neighbor_budget/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/main.py

The executable checks literal witnesses and its declared finite domains.
Universal statements rest on the written argument. All-product completeness
and label counts remain conditional on L7856 wherever named.

## Roadmap

The role of this statement, controls, and remaining source-forced generation
gap are in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget|the joint-neighbor analysis]].
