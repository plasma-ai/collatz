---
name: theory/g0_cycles/L2065_constant_height_local_cost_potential
desc: "The proposed endpoint-power cost bounds fail on open integer blocks with actual positive odd ordinary lifts."
tags: []
sources: []
id: L2065
statement: |
  For every integer H>=1 and j in {0,1,2}, consider every finite block of actual
  positive odd ordinary pairs (X,Y), X=2^H Y+U and Y<X<2^(2H)Y throughout,
  whose normalized letters e_i are normal except for one final reversal
  e_last>H and whose difference input u and output v are positive odd integers.
  Define kappa(1)=1/2, kappa(2)=1, kappa(e)=(2^e-1)/3 for e>=3.
  The proposed universal inequality is product_i kappa(e_i)>=(v/u)^j.
  The block need not be part of a closed ordinary orbit.
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:29:55Z
---

# theory/g0_cycles/L2065_constant_height_local_cost_potential

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2065_constant_height_local_cost_potential/_refutation|_refutation]]: Refutation of L2065: The proposed endpoint-power cost bounds fail on open integer blocks with actual positive odd ordinary lifts.

***

The [refutation](_refutation.md)
establishes the stated failure.



**Verification.** Author-recorded, tier 0. No independent adversarial review
or formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/_index|shared exact evidence]] states the finite checks,
their inputs and limitations. It does not certify an arbitrary-height exclusion.

## Roadmap

The statement is refuted at its stated local scope.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum research sketch]] states the missing global
inputs for constant-height ordinary-source exclusion. Neither that supplier
nor a whole cycle pillar is proved here.
