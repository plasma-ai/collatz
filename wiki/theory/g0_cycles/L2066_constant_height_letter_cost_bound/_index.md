---
name: theory/g0_cycles/L2066_constant_height_letter_cost_bound
desc: "A positive cyclic mean with all phases at least one obeys an exact letter-cost and large-letter count bound."
tags: []
sources: []
id: L2066
statement: |
  Let t>=1 and e_0,...,e_(t-1)>=1 be integers, a=sum e_i, and sigma_i>=1 be real
  numbers satisfying 2^e_i sigma_(i+1)=3 sigma_i+1 cyclically. Define
  kappa(1)=1/2, kappa(2)=1 and kappa(e)=(2^e-1)/3 for e>=3.
  Writing K=product kappa(e_i) and b_3=#{i:e_i>=3}, one has
  2^(a-2t)(7/6)^b_3<=K<=1. If b_3>0, then b_3<5(2t-a).
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:29:55Z
---

# theory/g0_cycles/L2066_constant_height_letter_cost_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2066_constant_height_letter_cost_bound/_proof|_proof]]: Proof of L2066: A positive cyclic mean with all phases at least one obeys an exact letter-cost and large-letter count bound.

***

The [proof](_proof.md)
establishes the stated conclusion.



**Verification.** Author-recorded, tier 0. No independent adversarial review
or formal verification is asserted. The
[[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/evidence/_index|shared exact evidence]] states the finite checks,
their inputs and limitations. It does not certify an arbitrary-height exclusion.

## Roadmap

The statement is proved under its stated hypotheses.
The [[research/g0_cycles/global_large_reversal_returns/signed_sum_lattice/_index|signed-sum research sketch]] states the missing global
inputs for constant-height ordinary-source exclusion. Neither that supplier
nor a whole cycle pillar is proved here.
