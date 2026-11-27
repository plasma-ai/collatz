---
name: theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget
desc: |
  A sharper conditional joint-orientation count from coprime cyclic incidence and integer block weights.
tags: []
sources: []
id: L7877
statement: |
  Assume L7856's canonical ternary-label injection. Fix a literal
  unit-offset cycle m*n_i+c=2^a_i*n_(i+1), where m is an odd prime,
  c in {-1,1}, and the k>=2 states are distinct, positive, odd, greater
  than one, prime to m, and pairwise coprime. Let A=sum a_i. Among
  all integer source products with coefficient weight one and positive
  dyadic weight, the number of distinct reduced ratios with unit gap
  of either sign jointly is at most F_k/2 if k or A is odd, and F_k/4
  if both are even, where F_k=sum_(d|k) mu(d)*d*(3^(k/d)-1).
  For a fixed nonempty jump set with J elements the bound is respectively
  2^(J-1) or 2^(J-2); its cyclic block lengths must have gcd one.
status: proved
tier: 0
depends_on: [L7856, L7876]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7877_coprime_cyclic_neighbor_budget/_proof|_proof]]: Author argument with exact hypotheses, controls and limits.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. Every stated conditional premise remains an
explicit assumption; no cycle-exclusion result or independent tier follows.

**Dependency roles.**

- [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]]: The label injection is an explicit conditional premise.
- [[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_index|L7876]]: Even numerator fixes the orientation when both signs are counted.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7876_signature_neighbor_budget/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/main.py

The executable checks literal witnesses and its declared finite domains.
Universal statements rest on the written argument. All-product completeness
and label counts remain conditional on L7856 wherever named.

## Roadmap

The role of this statement, controls, and remaining source-forced generation
gap are in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget|the joint-neighbor analysis]].
