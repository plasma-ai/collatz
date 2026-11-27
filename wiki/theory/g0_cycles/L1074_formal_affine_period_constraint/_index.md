---
name: theory/g0_cycles/L1074_formal_affine_period_constraint
desc: "A nonzero formally periodic affine weight forces matching average exponents; eligible shorter periods need not be half periods."
tags: []
sources: []
id: L1074
statement: |
  Let e_q be K-periodic positive exponents of total A, and v_k
  r-periodic positive exponents of total b. Suppose nonzero rational
  weights beta_(k,q), periodic in k with period r and in q with period K,
  satisfy beta_(k+1,q+1)=2^(e_q-v_k) beta_(k,q).
  Then K b=A r. Consequently a shorter formal affine target can have
  only r=jK/g, b=jA/g, 1<=j<g, where g=gcd(K,A).
  This necessity also holds when translations are added to the affine
  functionals. It does not restrict operations lacking the formal
  weight recurrence or its periodicity.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1074_formal_affine_period_constraint

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1074_formal_affine_period_constraint/_proof|_proof]]: A nonzero formally periodic affine weight forces matching average exponents; eligible shorter periods need not be half periods. Argument and scope.

[[theory/g0_cycles/L1074_formal_affine_period_constraint/evidence/_index|evidence/]]: Exact evidence for L1074, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1074_formal_affine_period_constraint/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
