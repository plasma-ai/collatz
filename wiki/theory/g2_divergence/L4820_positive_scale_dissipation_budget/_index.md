---
name: theory/g2_divergence/L4820_positive_scale_dissipation_budget
title: "A positive scale dissipation budget with its final boundary paid"
desc: "Closing retained phase banks under earlier scales yields an exact nonnegative dissipation identity and a finite first-moment criterion for the full original mass."
tags: []
sources: []
id: L4820
statement: |
  Fix one positive shortcut integer history and increasing cuts N_j>=1. Let
  V_(j,r) be the retained phase banks of L4816 and put
  Vhat_(j,r)=span_(0<=k<=r)V_(j,k). At a fixed cut N=N_j set
  Q_N=s L F_N and w_r=min_(q in Vhat_(j,r))
  (||1-q||_2^2+4^(-r)||Q_N q||_2^2). Then 0<=w_r<=N/(N+4^r).
  For r>=1 put lambda=4^(-r), and let q_prev minimize at 4lambda in
  Vhat_(j,r-1), q_old at lambda in that same space, and q_new at
  lambda in Vhat_(j,r). With ||h||_G^2=||h||_2^2+lambda||Q_N h||_2^2,
  Delta_r=w_(r-1)-w_r
  =3lambda||Q_N q_prev||_2^2+||q_prev-q_old||_G^2
  +||q_old-q_new||_G^2>=0.
  For integer J>=1, sum_(r<J)w_r=Jw_(J-1)+sum_(1<=r<J)r Delta_r.
  For N>=1 set L=ceil(log_4 N), J=L+ceil(log_4(L+1))+2, and
  T_N=sum_(1<=r<J)r Delta_r. Then Jw_(J-1)<=1,
  sum_(r>=J)w_r<=1/(12(L+1)), and
  M_N<=log(4)*(T_N+13/3)+1/(16(L+1)).
  If the history is bounded with minimal preperiod K and period p and
  has cofinally many full pd times of depth at most V, then
  w_r<=(2K+2p+8)2^(-r) uniformly in cuts and scales. This bounded
  converse also holds for positive signed-three and quinary histories.
status: proved
tier: 0
depends_on: [L4816, L4819]
created: 2026-10-27T17:05:33Z
updated: 2026-10-27T17:05:33Z
---

# A positive scale dissipation budget with its final boundary paid

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4820_positive_scale_dissipation_budget/_proof|_proof]]: Author proof of L4820: Closing retained phase banks under earlier scales yields an exact nonnegative dissipation identity and a finite first-moment criterion for the full original mass.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

**Dependency roles.** [[theory/g2_divergence/L4816_retained_phase_bank_budget/_index|L4816 supplies the original retained banks and their bounded-history trial]]. [[theory/g2_divergence/L4819_two_endpoint_variational_payment/_index|L4819 pays both endpoints in the full mass estimate]].

Scale closure is an enlargement with every old column and coefficient retained. It does not assert that the original banks were already nested in scale. The dissipation identity combines all four predecessor-parity terms before taking a squared norm; it assigns no positive sign to their individual cross terms.

A uniformly bounded total dissipation is automatic and insufficient. The open input is a uniform bound on its first scale moment T_N along unbounded cuts of one fixed source.

The [proof](_proof.md) is complete at author standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/evidence/_index|shared exact evidence]] checks the stated finite witnesses and algebraic identities; it does not establish an infinite conclusion by extrapolation.

## Roadmap

The stated proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/_index|The same-source budget sketch]] identifies the remaining arithmetic estimate needed for L528.
