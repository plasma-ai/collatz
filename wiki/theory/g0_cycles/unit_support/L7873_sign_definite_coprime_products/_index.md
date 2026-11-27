---
name: theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products
desc: |
  Sign-definite products and endpoint-gcd chords cannot generate new rows from pairwise-coprime sources.
tags: []
sources: []
id: L7873
statement: |
  Fix an odd integer m>=3 and c in {-1,1}. Let distinct positive odd
  states, prime to m and pairwise coprime, form a literal cycle or a literal
  path including its last successor. For rho_i=(m*n_i+c)/(m*n_i), a nonzero
  integer coefficient vector of one sign has reduced product P/Q with
  |P-Q|=1 only when it is a signed coordinate vector, or is the constant
  vector of all 1 or all -1 on a cycle with |2^A-m^k|=1. On a positive
  unit-3 cycle the latter exception is the trivial cycle. Between distinct
  pairwise-coprime source states an accepted endpoint-gcd equation is
  necessarily the literal successor equation, so there is no proper chord.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T18:46:24Z
---

# theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7873_sign_definite_coprime_products/_proof|_proof]]: Author argument with exact hypotheses, controls and limits.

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
