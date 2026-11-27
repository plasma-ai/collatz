---
name: theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample
desc: |
  A primitive simple accepted loop passes every run-height guard but has nonintegral unit normalization.
tags: []
sources: []
id: L7881
statement: |
  There exists a primitive simple positive odd raw loop with
  g_i=gcd(N_i,N_(i+1))>1 on every edge, satisfying
  3*N_i+g_i=2^a_i*N_(i+1), for which every unchanged-run height guard
  holds but the positive unit normalization is nonintegral. Explicitly,
  N=(1001,1505,2261,3395,5335), g=(7,7,7,485,11), and
  a=(1,1,1,1,4); gcd(N)=1, all vertices are distinct, all unchanged
  runs have exponent sum zero and target height greater than two,
  while normalization is (211,323,491,743,1121)/13.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:20:35Z
---

# theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7881_proper_loop_height_counterexample/_proof|_proof]]: Exact argument, literal controls and limits of the conclusion.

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
