---
name: theory/models_computation/pair_trace/L7779_laplace_predecessor_domination
desc: "Positive odd predecessors dominate the residue-two realizer Laplace sum and give a uniform sign above an explicit scale threshold."
tags: []
sources: []
id: L7779
statement: |
  For the positive shortcut Collatz map T, let x_n(m)=T^n(m),
  lambda_n(m)=3^{o_n(m)}/2^n, theta_n(m)=x_n(m)/lambda_n(m), and
  f_n(m)=lambda_n(m)^{1/4}, where o_n counts odd inputs before time n.
  For every integer n>=0 and real z>0 the sums
  E_n(z)=sum_{m>=1}f_n(m)exp(-z theta_n(m)) and
  Z_n(z)=sum_{m>=1, m=2 mod 3}f_n(m)exp(-z theta_n(m)) are finite,
  and Z_n(z)<=exp(-2z/3)E_n(z).
  Consequently d_n(z)=Z_n(z)-E_n(z)/3<=0 for every n>=0
  whenever z>=(3/2)log 3.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:50:46Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7779_laplace_predecessor_domination

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7779_laplace_predecessor_domination/_proof|_proof]]: An injective positive predecessor comparison proves the uniform high-scale Laplace sign.

***

The [proof](_proof.md) uses the injective positive odd predecessor of each
source congruent to two modulo three. Its realizer comparison uses the
positive additive carry. No all-horizon bound for the total Laplace sum is
asserted, and no carry-bound premise is needed for this inequality.

The [[research/spine_potential/fixed_source_phase_discrepancy/laplace_residue|scale-dependent residue argument]]
retains the exact feedback and the boundary term left by the resulting
high-scale recursion. Its separate universal integrated sign is
[[theory/models_computation/pair_trace/L7780_integrated_residue_sign/_index|refuted]],
without changing the predecessor comparison.

## Verification

Author-recorded, tier 0; no independent review is asserted. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence]]
checks the predecessor comparisons on the named finite sources and horizons.
It also certifies a positive small-scale defect at depth nine, so the
high-scale conclusion cannot be extended to every positive scale.
The written proof establishes the universal inequality.

## Roadmap

The stated inequality is closed. Its use toward L529 still needs the
compact-band boundary payment or a bound for the signed accumulation.
The [[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|coalesced ordered-window construction]]
is a separate open sufficient route.
