---
name: theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting
desc: |
  A full-period residue condition gives every intermediate integer inverse; true inverse moves preserve the eventual orbit.
tags: []
sources: []
id: L7880
statement: |
  Let m be an odd prime and m*n_i+c=2^a_i*n_(i+1) a cyclic
  positive odd integer source of length k, with a_i>=1. Fix phase j and
  let B_l=a_(j-1)+...+a_(j-l), with cyclic indices and 0<=l<=k.
  Applying the l inverse affine rows to an integer seed t gives
  u_l=n_(j-l)+2^B_l*(t-n_j)/m^l. The full-period value is integral iff
  m^k divides t-n_j; this condition implies integrality of every u_l.
  Under this congruence, if c is 1 or -1 and t is positive odd,
  every u_l for 0<=l<=k is positive odd.
  Under the same congruence, when the source states are prime to m,
  u_l is prime to m for l<k;
  an m-divisible final state has no integer predecessor under a unit row.
  For a fixed unit sign, every positive integral inverse chain has the
  seed's eventual forward orbit and cannot create a second eventual cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:20:35Z
---

# theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/_proof|_proof]]: Exact argument, literal controls and limits of the conclusion.

[[theory/g0_cycles/unit_support/L7880_simultaneous_inverse_lifting/evidence/_index|evidence/]]: Exact supported seed searches, conditional full graphs, primitive loop witnesses, balance certificates and source-incidence checks.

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
