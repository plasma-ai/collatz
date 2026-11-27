---
name: theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum
desc: |
  Balanced literal rows bound the minimum of every positive normalization by their largest input, giving all-length finite-support exclusions.
tags: []
sources: []
id: L7882
statement: |
  Fix odd m>=3 and c in {-1,1}. Let a nonempty multiset of
  literal positive odd unit rows m*u_i+c=2^a_i*v_i, a_i>=1, satisfy
  prod u_i=prod v_i. Every positive rational unit normalization of
  any permutation of its exponent word has minimum at most max u_i.
  For m=3,c=1, if every positive odd start through M reaches 1, then
  no such balanced multiset with u_i<=M and at least one u_i>1 has
  an integral unit normalization. Exact first descent verifies this
  convergence premise for every odd start through M=2083333.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:20:35Z
---

# theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/_proof|_proof]]: Exact argument, literal controls and limits of the conclusion.

[[theory/g0_cycles/unit_support/L7882_balanced_normalization_minimum/prime_balance_example|prime_balance_example]]: A sharp prime-valuation certificate excludes every balanced normalization on ten literal unit-3 rows.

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
