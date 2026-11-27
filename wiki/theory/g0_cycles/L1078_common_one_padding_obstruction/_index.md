---
name: theory/g0_cycles/L1078_common_one_padding_obstruction
desc: "Common exponent-one padding never makes the first adjacent excursion into a literal block, even with integral local averaged endpoints."
tags: []
sources: []
id: L1078
statement: |
  For n>=2 and any integer H let e=(1,2,1^(n-2)) and
  f=(2,1,1^(n-2)). Then (rho(e)+2^H rho(f))/(1+2^H)
  is not rho(v) for any positive exponent word v of length n and total n+1.
  There are actual local positive integer paired paths with H=3,n=4
  whose averaged start and endpoint are integers, but still have no such
  literal replacement. No global periodicity of those paths is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:09:27Z
updated: 2026-10-25T01:09:27Z
---

# theory/g0_cycles/L1078_common_one_padding_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1078_common_one_padding_obstruction/_proof|_proof]]: Common exponent-one padding never makes the first adjacent excursion into a literal block, even with integral local averaged endpoints. Argument and scope.

[[theory/g0_cycles/L1078_common_one_padding_obstruction/evidence/_index|evidence/]]: Exact evidence for L1078, with its declared finite domain and limits.

***

The [proof](_proof.md) gives the exact scope.
The [[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/_index|changing-height reconstruction argument]]
uses this result at its stated link; it does not obtain uniform cycle exclusion.

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

**Evidence.** From the repository root run
`uv run --no-sync python wiki/theory/g0_cycles/L1078_common_one_padding_obstruction/evidence/main.py`.
The [evidence specification](evidence/_index.md) distinguishes exact finite
checks from the universal argument.

## Roadmap

There is no open proof obligation in this scoped claim.
The application to arbitrary fully integral primitive cycle words remains
at the explicit gaps in the linked reconstruction argument.
