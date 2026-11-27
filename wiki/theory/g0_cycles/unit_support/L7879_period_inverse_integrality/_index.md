---
name: theory/g0_cycles/unit_support/L7879_period_inverse_integrality
desc: |
  An exact integrality budget for repeated inverse-period lifting of an ordinary integer seed.
tags: []
sources: []
id: L7879
statement: |
  Fix an odd prime m, an integer c and a literal positive integer
  cycle m*n_i+c=2^a_i*n_(i+1) of length k, with A=sum a_i and a fixed
  phase n. Let F be its full-period affine map. For any integer seed
  t!=n and any j>=1, F^(-j)(t)=n+2^(Aj)*(t-n)/m^(kj). This value is
  an integer exactly when m^(kj) divides t-n. Thus at most
  floor(v_m(t-n)/k) consecutive powers of this fixed inverse period
  can be integral. The seed n stays fixed. This asserts neither
  positive intermediate states nor preservation of prime support.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7879_period_inverse_integrality

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7879_period_inverse_integrality/_proof|_proof]]: Author argument with exact hypotheses, controls and limits.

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
