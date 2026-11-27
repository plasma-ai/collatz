---
name: theory/g0_cycles/unit_support/L7883_balanced_coset_mean
desc: |
  Full cyclic prime-incidence rank forces every balanced family of accepted source products to retain the source mean exponent.
tags: []
sources: []
id: L7883
statement: |
  Let a positive odd cyclic source m*n_i+c=2^a_i*n_(i+1)
  have k distinct states prime to the odd prime m and A=sum a_i.
  For primes p other than 2,m put B_(p,i)=v_p(n_(i+1))-v_p(n_i),
  and assume rank_Q B=k-1. Consider any nonempty multiset of actual
  unit rows m*u_j+epsilon_j=2^E_j*v_j, epsilon_j in {-1,1}, represented
  by integer weight-one source products h^(j), with E_j=a dot h^(j).
  If their endpoint products agree, then the number of rows is k*t
  and their exponent total is A*t for some positive integer t.
  Pairwise-coprime distinct source states satisfy the rank hypothesis.
  Thus a negative-unit source cannot generate an all-positive balanced
  family this way, and a positive-unit source cannot generate an
  all-negative balanced family, under the stated rank hypothesis.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:20:35Z
---

# theory/g0_cycles/unit_support/L7883_balanced_coset_mean

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7883_balanced_coset_mean/_proof|_proof]]: Exact argument, literal controls and limits of the conclusion.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is
self-contained at its stated scope and has no independent verification
warrant. No cycle-exclusion result for an unknown positive source follows.



**How to verify.** Read the proof and run the shared [exact evidence](../L7880_simultaneous_inverse_lifting/evidence/_index.md)
from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence/main.py

The executable checks the stated literal witnesses and finite domains.
Its separate full-support census is conditional on L7856's finite Pell
reduction; that premise is not used to prove this statement.

## Roadmap

The stated proposition is complete at author standing. Its role and the
remaining positive-source supplier are explained in
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/support_graph_repairs|the support-graph and normalization analysis]].
