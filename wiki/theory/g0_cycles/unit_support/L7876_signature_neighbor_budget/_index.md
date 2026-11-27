---
name: theory/g0_cycles/unit_support/L7876_signature_neighbor_budget
desc: |
  A conditional all-coefficient integer-neighbor count in source rank and prime-signature classes.
tags: []
sources: []
id: L7876
statement: |
  Assume the canonical ternary-label injection for positive integer
  neighbors in L7856. Let rho_1,...,rho_k be positive rational numbers
  with v_m(rho_i)=-1 for one fixed odd prime m, and v_2(rho_i)=a_i>0.
  Let r be their rational valuation-matrix rank and b the number of
  rational proportionality classes of nonzero prime-signature rows.
  Suppose the classes containing 2 and m are distinct. Among all h in
  Z^k with sum h_i=1 and E=sum a_i*h_i>0, at most
  C(r,b)=sum_(d=0)^min(r-1,b-2) binom(b-2,d)*2^(r-d-1) distinct
  reduced products P/Q satisfy |P-Q|=1. Both signs are counted jointly.
  For a nontrivial positive ordinary unit-3 cycle of length k with q
  primes shared by distinct states, this is at most
  sum_(d=0)^(k-1) binom(k+q,d)*2^(k-d-1).
status: proved
tier: 0
depends_on: [L7856, L7870]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7876_signature_neighbor_budget

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/_proof|_proof]]: Author argument with exact hypotheses, controls and limits.

[[theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/_index|evidence/]]: Exact finite signatures, signed coset reconstructions, counterexamples and inverse-period checks.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
been independently reviewed. Every stated conditional premise remains an
explicit assumption; no cycle-exclusion result or independent tier follows.

**Dependency roles.**

- [[theory/g0_cycles/unit_support/L7856_integer_neighbor_count/_index|L7856]]: The canonical ternary-label injection is an explicit conditional premise.
- [[theory/g0_cycles/unit_support/L7870_signature_pair_rank/_index|L7870]]: Its source-rank and signature-class estimates give the cycle specialization.

**How to verify.** Read the proof and run the shared
[exact evidence](../L7876_signature_neighbor_budget/evidence/_index.md) from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7876_signature_neighbor_budget/evidence/main.py

The executable checks literal witnesses and its declared finite domains.
Universal statements rest on the written argument. All-product completeness
and label counts remain conditional on L7856 wherever named.

## Roadmap

The role of this statement, controls, and remaining source-forced generation
gap are in [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/joint_neighbor_budget|the joint-neighbor analysis]].
