---
name: theory/g2_divergence/L4329_common_exit_square_residual
title: Common exit squares with exact residual content
desc: |
  Common exit squares with exact residual content.
tags: []
sources: []
id: L4329
statement: |
  Fix one ordinary positive ternary source z>=2 and three actual odd
  exits T_0<T_1<T_2 after nonempty one-runs. Put f_i=a_i*Z+b_i,
  a_i=3^O_(T_i), b_i=E_(T_i)-2^T_i, f_i(z)=2^u_i*q_i with q_i odd.
  Write a=a_0,b=b_0,u=u_0,v=2^u,d=v2(z),s=b/2^d,M=2^(u-d),
  C_i=a_i/a,D_i=(b_i-C_i*b)/v, and assume u-d>=2.
  Let J_i=2s*C_i*D_i+M*D_i^2 for i=1,2,
  2g0=gcd(J_1,J_2), Delta=D_1*D_2*(C_1*D_2-C_2*D_1), G=u_1-u.
  Then g0 is positive, coprime to 6, and divides Delta; v2(Delta)=G.
  For the raw square rows S_i=(a_i^2*z+2a_i*b_i,b_i^2), choose
  integer w* with sum w_i* C_i^2=0 and sum w_i* J_i=2g0, where J_0=0.
  Put B*=sum w_i* C_i*D_i, tau=Delta/g0,
  v*=(-C_1^2*J_2/(2g0)+C_2^2*J_1/(2g0),J_2/(2g0),-J_1/(2g0)).
  All integer weights killing sum w_i*C_i^2 are uniquely ell*w*+theta*v*.
  Their row is 2v*(a*(B*ell+(M/2)*tau*theta),2^d*g0*ell), with value
  v^2*(epsilon*ell+eta*theta), where epsilon is odd and coprime to 3,
  eta=a*(z/2^d)*tau, and v2(eta)=G. If ell!=0 and v2(ell)<G,
  primitive precision is exactly u-1 for every theta.
  At ell=2^G put tau_o=tau/2^G,eta_o=eta/2^G and
  B_theta=B*+(M/2)*tau_o*theta. Removing 2v*2^G leaves the affine
  polynomial R_theta=(a*B_theta,2^d*g0). Its full numerical content is
  g_theta=gcd(B_theta,g0), its value is nonzero modulo 3, and its
  primitive precision and height are exactly u-1+v2(epsilon+eta_o*theta)
  and (a*|B_theta|+2^d*g0)/g_theta. Arbitrary requested extra dyadic
  precision is attainable by a congruence on theta. Distinct theta
  yield polynomials with no common nonconstant factor over Q[Z].
  Each raw mixture has an explicit realization in the disjoint original
  prefix pairs (T_i,T_i+1); its coefficient cost can be minimized exactly
  within this family, including after a congruence on theta, by testing
  floors and ceilings of the three affine coefficient zeros. No useful
  cofinal height estimate on DIV+H2 histories is asserted.
status: proved
tier: 0
depends_on: [L4324]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T04:06:46Z
---

# Common exit squares with exact residual content

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4329_common_exit_square_residual/_proof|_proof]]: An integer normal form, its valuation threshold, full residual content and priced nonvanishing lifts.

***

**Standing.** Author-recorded complete argument, tier 0. No independent
review, grading or Lean verification is asserted.

**Dependency role.** [[theory/g2_divergence/L4324_moving_exit_square_content/_index|L4324 supplies the primitive exit forms and the growth of their odd suffixes under divergence]].

**How to verify.** Read [the proof](_proof.md) and run
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/evidence/_index|the exact original-source replay]].
The computations check finite identities and counterexamples; the proof
carries the universal and conditional asymptotic conclusions.

## Roadmap

The statement is closed at author standing. It does not prove
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|L528]].
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/relation_cosets/balanced_forks/costed_completion/joint_banks/charged_transport/_index|The charged transport sketch]] states the remaining
same-source height selector and the scopes of the failed repairs.
