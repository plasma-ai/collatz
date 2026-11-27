---
name: theory/g2_divergence/L4816_retained_phase_bank_budget
title: "Retained phase banks pay the complete nonlinear finite mass budget"
desc: "A nested bank of spatially separated correlation groups has an exact paid-window identity, a complete scale-tail mass bound and a uniform certificate on every bounded H2 history."
tags: []
sources: []
id: L4816
statement: |
  Fix one positive shortcut integer history and V, with F_N and
  S_(N,r), a_N, lambda_r=4^(-r), H_(N,r) as in L4807. For each spatial
  delta occurring at a positive lag in S_(N,r) and each cutoff L in
  {H_(N,r),min(H_(N,r),2^r)} union {2^k:2^k<=H_(N,r)}, form
  Phi_(N,delta,L)=sum_(1<=h<=L,(h,delta) in S_(N,r))
  a_N(h,delta)*(s^h*u^delta+s^(-h)*u^(-delta)).
  Along any increasing cuts N_j retain 1 and every such column from
  cuts N_i with i<=j, with its original coefficients; call their span
  V_(j,r). Let v_(j,r)=min_(q in V_(j,r)) Lambda_(N_j,lambda_r)(q).
  Then kappa<=b_(N_j,r)<=v_(j,r)<1 and for every finite J>=0,
  M_(N_j)<=log(4)*sum_(r<J)v_(j,r)+N_j*4^(-J).
  On a window A=N_(j-1)<B=N_j, let q_A be the previous minimizer,
  q_o its old-space reoptimization at B, q_B the enlarged-space minimizer,
  and H=F_B-F_A. Exactly v_B-v_A=T-K_old-Gamma, where
  T=lambda*(||H*q_A||^2+2 Re <F_A*q_A,H*q_A>),
  K_old=||q_A-q_o||_(G_B)^2 and Gamma=||q_o-q_B||_(G_B)^2>=0.
  G_B is the full original weighted Gram form. If the fixed history
  is bounded, with minimal preperiod K and period p, and has cofinally
  many full pd times of depth at most V, then uniformly in every cut
  and scale v_(j,r)<=(2K+2p+2)*2^(-r). This last assertion also holds
  for positive bounded signed-three and quinary histories with the same
  literal pd definition.
status: proved
tier: 0
depends_on: [L4807]
created: 2026-10-27T14:18:00Z
updated: 2026-10-27T14:29:14Z
---

# Retained phase banks pay the complete nonlinear finite mass budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4816_retained_phase_bank_budget/_proof|_proof]]: Author proof of L4816: A nested bank of spatially separated correlation groups has an exact paid-window identity, a complete scale-tail mass bound and a uniform certificate on every bounded H2 history.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/_index|The retained phase-bank argument]] explains this result's role in the open logarithmic mass supplier.

The [proof](_proof.md) gives the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/evidence/_index|shared exact evidence]] reconstructs the finite witnesses and controls; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source supplier remains open in L4817.
