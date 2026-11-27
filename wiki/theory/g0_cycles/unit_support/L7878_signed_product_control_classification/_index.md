---
name: theory/g0_cycles/unit_support/L7878_signed_product_control_classification
desc: |
  Conditional complete signed cosets on controls, with unconditional orientation and decreasing-height witnesses.
tags: []
sources: []
id: L7878
statement: |
  Conditional on the finite Pell reduction in L7856, the complete
  weight-one, positive-dyadic-weight integer source-product cosets have
  the following numbers of positive-gap and negative-gap rows:
  T1 (1,0), M5 (0,2), M17 (2,11), F13 (3,0), F17 (3,0), R47 (0,0),
  P7 first three rows (4,0), P7 first four rows (5,1), P7 full six rows
  (7,2), P31 first three rows (3,0), P143 first five rows (6,0).
  Sources and literal words are specified in the proof. Independently
  of that completeness premise, exact supported products show that
  M17 generates the positive rows 121->91 and 4961->3721, a positive
  path from 7 generates a negative row, and a positive twelve-row path
  from 12317 generates 527->791 below every input of that path.
  Their next positive successors need not remain in the source support.
status: proved
tier: 0
depends_on: [L7856, L7857]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7878_signed_product_control_classification

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7878_signed_product_control_classification/_proof|_proof]]: Author argument with exact hypotheses, controls and limits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. Every stated conditional premise remains an
explicit assumption; no cycle-exclusion result or independent tier follows.

**Dependency roles.**

- [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]]: The finite Pell index reduction is the explicit completeness premise.
- [[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]]: The exact accepted-product identity interprets integral unit gaps as rows.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7876_signature_neighbor_budget/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/main.py

The executable checks literal witnesses and its declared finite domains.
Universal statements rest on the written argument. All-product completeness
and label counts remain conditional on L7856 wherever named.

## Roadmap

The role of this statement, controls, and remaining source-forced generation
gap are in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget|the joint-neighbor analysis]].
