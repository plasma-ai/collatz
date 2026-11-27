---
name: theory/g2_divergence/L4408_phase_corrected_graph_projection
title: Phase-corrected Hardy graph projection
desc: Two outer factors give a unit-energy graph projection with a positive explicit origin, a positive Schur defect, and a uniform origin bound on every fixed periodic basin.
tags: []
sources: []
id: L4408
statement: |
  Let F be a polynomial in two variables with nonnegative exponents,
  H=H^2(D^2), A=I+M_F^*M_F, w=1+|F|^2, m(u)=integral_Ts log w,
  W=exp(m/2), and M=integral_Tu m, with normalized circle measures.
  Let b be the time outer function with |b|^2=1/w and positive b(0,u),
  and f the spatial outer function with |f|^2=1/W^2 and positive f(0).
  The orthogonal projection of fW(b,bF) onto the graph {(h,Fh):h in H}
  is (h,Fh), where h=exp(M/2)A^(-1)1. If E=inf_{q in H,q(0,0)=1}
  (||q||^2+||Fq||^2), then E=1/<1,A^(-1)1>, E>=exp(M),
  h(0,0)=exp(M/2)/E>0, and ||h||^2+||Fh||^2=exp(M)/E<=1.
  The time-zero Schur complement S of A satisfies S=T_(W^2)+Delta,
  with <v,Delta v>=inf_{q(0,u)=v(u)} integral w|q-vb/b(0,u)|^2>=0.
  For F_N=sum_(t<N)s^t u^(x_t) from any fixed positive integer sequence
  periodic after K terms with period p, E_N<=2+(2K+2p)^2 and the
  constructed h_N(0,0)>=1/[2+(2K+2p)^2] for every N>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:20:00Z
updated: 2026-10-26T22:36:25Z
---

# Phase-corrected Hardy graph projection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4408_phase_corrected_graph_projection/_proof|_proof]]: The adjoint graph source becomes constant after a spatial outer phase, and weighted time prediction gives the positive defect.

***

**Standing.** Author-recorded proof, tier 0. The finite-cut
construction and the periodic-basin control are proved. A uniform
origin bound on an arbitrary actual H2 orbit remains open.

The [proof](_proof.md) uses two explicit outer factors and an
orthogonal projection in a Hilbert space. It retains every
coefficient of Fq, including terminal ones. On an actual orbit,
the original forcing monomial is unchanged.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/graph_projection|source-dependent
construction]] uses this operator to attack the uniform estimate.
The existing L4404/L4405 consumers apply only after a fixed
coefficient survives; this theorem supplies no such general estimate.

**How to verify.** Read the Hilbert-space and outer-factor proof.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|finite
controls]] check two-row formulas and complete-basin products.
They are not a substitute for the infinite-dimensional proof.

## Roadmap

The stated construction is proved. Its uniform source-dependent
origin estimate is the open link of the linked research sketch.
