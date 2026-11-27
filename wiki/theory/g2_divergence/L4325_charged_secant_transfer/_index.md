---
name: theory/g2_divergence/L4325_charged_secant_transfer
title: Charged secant transfer for distinct first and zero rows
desc: |
  Charged secant transfer for distinct first and zero rows.
tags: []
sources: []
id: L4325
statement: |
  Fix one positive integer source z>=2. Write P_t=3^O_t/2^t and
  C_t=z+E_t/3^O_t. For distinct values at u<v define
  h(u,v)=(P_u-P_v)/(z_u-z_v). It equals
  1/C_u+z_v*(C_v-C_u)/(C_u*C_v*(z_u-z_v)). For canonical first/zero
  banks F_i,K_i=kappa_i*(1,-z), set e_i=F_i(z) and let h_i1,h_i2 be
  their two depth-one secants. Every charged mixture J=sum(u_iF_i+t_iK_i)
  with e=sum(u_i e_i)!=0 obeys
  J_A/e=sum e_i*((3u_i+t_i)h_i1-(u_i+t_i)h_i2)/(2e).
  For L>=z, delta=max|h_ij-1/L| and
  W=sum |e_i|*(|3u_i+t_i|+|u_i+t_i|)/(2|e|), its error from 1/L is
  at most delta*W. With R=L/(L-z+1), Q(J)<=R/(1-(z+1)R*delta*W)
  when the denominator is positive. If C_t tends to finite L and all
  endpoints are at least N, delta<=(L-C_N)/(zL)+(L-C_N)*B_N/z^2,
  where B_N=max z_v/|z_u-z_v| over these secants. Hence delta*W tending
  to zero implies limsup Q<=R. H2 alone is not asserted to force this condition.
status: proved
tier: 0
depends_on: [L4316, L683]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:10:56Z
---

# Charged secant transfer for distinct first and zero rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4325_charged_secant_transfer/_proof|_proof]]: Charged secant transfer for distinct first and zero rows.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted. The exact hypotheses and
conclusions are those in the statement and [the proof](_proof.md).

**Dependency roles.**
[[theory/g2_divergence/L4316_two_failure_fork_precision/_index|L4316 supplies
the exact first-failure and zero-row decomposition]].
[[theory/spine_potential/L683_garcia_tal_floor/_index|L683 supplies the
reciprocal-sum premise for the finite-limit application]]; the displayed
conditional estimate also makes sense with finite L assumed explicitly.

**How to verify.** Read the proof and run the command documented by
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/evidence/_index|the shared exact evidence]]. Its checks are finite;
the asymptotic conclusions use the displayed mathematical arguments.

## Roadmap

This statement is closed at author standing. It does not prove L528.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/_index|The joint-bank sketch identifies the remaining fixed-source
occurrence and height obligation]].
