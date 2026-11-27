---
name: theory/g1_tower/L12067_coarse_growth_common_positivity
desc: "Superexponential coefficient growth, increasing ratio and asymptotically equal logarithms do not force a common positive Hankel extension from index zero."
tags: []
sources: []
id: L12067
statement: |
  For t>=0 define f(t)=sum_(k>=0)min(max((t-16^k)/16^k,0),1) and g(t)=sum_(k>=0)min(max((t-4*16^k)/(4*16^k),0),1). Put U_j=floor(j f(j)), V_j=floor(j(g(j)+6)), a_j=(3/2)^U_j and b_j=3^V_j/2^U_j for integers j>=0. Then a_0=b_0=1; a_j,b_j and b_j/a_j are positive and nondecreasing; log a_j/j and log b_j/j tend to infinity; and log b_j/log a_j tends to 1. For every integer j>=1 at least one of the Hankel matrices (a_(u+v))_(u,v in {0,j}) and (b_(u+v))_(u,v in {0,j}) fails to be positive definite. This is an abstract sequence counterexample, not a realized shortcut word or a counterexample to L527. [map: abstract rational sequences; shortcut T positivity-extension control]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:22:04Z
---

# theory/g1_tower/L12067_coarse_growth_common_positivity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12067_coarse_growth_common_positivity/_proof|_proof]]: Author proof: Superexponential coefficient growth, increasing ratio and asymptotically equal logarithms do not force a common positive Hankel extension from index zero.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/growth_counterexample|The research argument]] explains the exact scope and remaining supplier. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/evidence/_index|The portable evidence]] replays the finite controls; it does not replace the proof.

## Roadmap

The coarse-growth implication is false. A complete-word positivity theorem using the actual toll recurrence remains open, as does a different quantitative use of scalar nonvanishing.
