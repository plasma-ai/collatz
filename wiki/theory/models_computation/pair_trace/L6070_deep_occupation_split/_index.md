---
name: theory/models_computation/pair_trace/L6070_deep_occupation_split
desc: "Summing by odd count pays the shallow entry errors and isolates a positive all-depth occupation sum."
tags: []
sources: []
id: L6070
statement: |
  For the shortcut 3x+1 map let x_t(m)=T^t(m), O_t(m) count odd
  inputs, A_t(m)=3^O_t(m)/2^t, and G_s(x)=sum_{m,t:x_t(m)=x}A_t(m)^s.
  Fix 1<s<2 and an integer B>=1. Set K=floor(log_3 B),
  a_s=2^s/(2^s-1), rho=3^s/(2^s-1), sigma=rho/3,
  kappa=log_3 rho<1, and m_3(s)=2^(-s)(1+3^(s-1))<1.
  Then S(B)=sum_{x<=B}G_s(x) is finite and equals
  B(1-sigma^(K+1))/(1-m_3(s))+R_sh(B)+Delta(B), where
  |R_sh(B)|<=a_s*rho/(rho-1)*B^kappa and
  Delta(B)=sum_{m,t:x_t(m)<=B<3^O_t(m)}A_t(m)^s>=0.
  Thus S(B)=O(B) iff Delta(B)=O(B), and S(B)=o(B^s) iff
  Delta(B)=o(B^s). With z=2^(-s), let mu_0 be concentrated at zero
  and let mu_P be the law modulo 3^P of
  q_P=(3*q_(P-1)+1)*2^(-(1+e_P)), where the e_P are independent
  with probability (1-z)*z^e for e>=0. Then exactly
  Delta(B)=a_s*sum_{P>K}rho^P*mu_P({1,...,B}).
  These identities do not assert a uniform upper bound for Delta.
status: proved
tier: 0
depends_on: [L6066]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:36:44Z
---

# theory/models_computation/pair_trace/L6070_deep_occupation_split

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6070_deep_occupation_split/_proof|_proof]]: Canonical endpoint residues, the shallow conductor sum, and the exact geometric-gap law.

[[theory/models_computation/pair_trace/L6070_deep_occupation_split/consumer_strength|consumer_strength]]: Conditional height consequences, dyadic occupation equivalences, and the unavoidable first-exit source tail.

[[theory/models_computation/pair_trace/L6070_deep_occupation_split/evidence/_index|evidence/]]: Exact canonical endpoints, finite conductor partitions, and original-source collision controls.

***

The remaining sum is positive and counts actual integer heads. The
conductor split removes the unsummable absolute error caused by grouping
all words at a fixed length. It localizes the unknown estimate rather
than proving it.

**Dependency role.** [[theory/models_computation/pair_trace/L6066_green_source_flux/_index|L6066 supplies pointwise finiteness of the full actual-source Green function]],
at a=0, including repeated visits at cycle endpoints. No convergence of
all positive orbits is assumed.

## Verification

Author-recorded, tier 0. [_proof.md](_proof.md) proves the all-depth
identities and their control-map scope. [consumer_strength.md](consumer_strength.md)
separates their conditional quantitative and qualitative consequences;
those consequences additionally use L6000--L6001 as indicated there.
The [executable evidence](evidence/_index.md) checks exact finite
identities, full source guards and collision counterexamples. These
checks do not establish the missing uniform occupation bound.

## Roadmap

[[theory/models_computation/pair_trace/L6071_one_count_occupation_contraction/_index|L6071 refutes monotone one-count contraction]] of this exact all-length
law. A cumulative renewal estimate allowing positive increments remains
open. The [Green boundary sketch](../../../../research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/green_boundary.md)
keeps this supplier and the separate cycle obligation explicit.
