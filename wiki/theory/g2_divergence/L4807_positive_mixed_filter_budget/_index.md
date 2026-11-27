---
name: theory/g2_divergence/L4807_positive_mixed_filter_budget
title: "Positive mixed filters retain the full mass and window debt"
desc: "A variational identity, a dyadic regularization budget and an exact Gram-matrix window formula retain the signed source correction, curvature and every scale boundary."
tags: []
sources: []
id: L4807
statement: |
  For one positive integer shortcut 3x+1 history x_t=T^t(n), with T the
  shortcut 3x+1 map, and N>=1 set
  F_N=sum_(0<=t<N)s^t*u^x_t, M_N=integral log(1+|F_N|^2), and Y_N=|F_N|^2,
  kappa_N(lambda)=integral lambda*Y_N/(1+lambda*Y_N), and
  Lambda_N,lambda(q)=||1-q||_2^2+lambda*||F_N*q||_2^2 for lambda>0 and
  any trigonometric polynomial q. All measures are normalized torus measures.
  Then Lambda=kappa+integral (1+lambda*Y_N)*|q-(1+lambda*Y_N)^(-1)|^2.
  For lambda_r=4^(-r), arbitrary trials q_N,r and every integer J>=0,
  M_N<=log(4)*sum_(r<J)Lambda_N,lambda_r(q_N,r)+N*4^(-J).
  Put d_t=v2(x_t+1); a time k is full pd if d_(k+h)<=d_k+floor(2h/3) for
  every h>=0, and its depth is d_k.
  Fix an integer V>=0 and define H_N,r=min(N-1,max(ceil(log_2(N+1)),2^r))
  for integers r>=0. Let S_N,r
  consist of (0,0) and plus/minus every (h,delta), 1<=h<=H_N,r, occurring as
  (h,x_(t+h)-x_t) at at least two full pd starts t<N-h of depth at most V.
  Let a_N(h,delta) count all pairs 0<=i,j<N with (j-i,x_j-x_i)=(h,delta).
  Index by alpha,beta in S_N,r, with (h,delta) standing for the monomial
  s^h*u^delta and e_0 the coordinate of (0,0).
  The matrix G_N,r(alpha,beta)=I_alpha,beta+lambda_r*a_N(alpha-beta) is at least I;
  the trigonometric polynomial q_N,r with coefficient vector G_N,r^(-1)e_0
  minimizes Lambda_N,lambda_r over trigonometric polynomials supported on
  S_N,r, with minimum b_N,r=1-(G_N,r^(-1))_00. For fixed r the supports
  are nested. If A<B,
  H=F_B-F_A, and q_A is embedded by zeros into the later support, then
  b_B,r-b_A,r=lambda_r*(||H*q_A||^2+2*Re integral F_A*conj(H)*|q_A|^2)
  minus ||q_A-q_B||_(G_B,r)^2. These identities retain the full original graph.
status: proved
tier: 0
depends_on: [L4805]
created: 2026-10-27T11:50:00Z
updated: 2026-10-31T20:50:13Z
---

# Positive mixed filters retain the full mass and window debt

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4807_positive_mixed_filter_budget/_proof|_proof]]: A variational identity, a dyadic regularization budget and an exact Gram-matrix window formula retain the signed source correction, curvature and every scale boundary.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/source_phase_filters|source-phase filter argument]] explains how this proposition enters the logarithmic mass supplier and identifies the remaining arithmetic gap. It does not settle L528.

The [proof](_proof.md) gives the mathematical deductions. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|shared evidence]] recomputes the finite witnesses and exact certificates; finite checks do not prove the uniform or asymptotic assertions.

## Roadmap

The stated proposition is complete at author standing. The uniform actual-source estimate remains open in L4812.
