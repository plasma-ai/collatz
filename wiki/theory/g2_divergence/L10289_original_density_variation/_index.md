---
name: theory/g2_divergence/L10289_original_density_variation
title: "Original density variation and cycle payment obstructions"
desc: "A fixed positive cycle defeats unsigned normalization action, weakened integrated curvature charges and absolute cubic-skew payment; full signed amortization stays open."
tags: []
sources: []
id: L10289
statement: |
  For the original source1 orbit 1,2,1,2,..., put
  b_N=1+|sum_(t<N)s^t u^(x_t)|^2+|sum_(t<N)s^t|^2 and
  W_N=integral_(T^2) log b_N. For b=b_A,b'=b_B,r=b'/b define
  C=(b-1)(b'^(-1/2)-b^(-1/2))^2, H=r-1-log r, G=r-1,
  D=sqrt r+1/sqrt r-2+(b'^(-1/2)-b^(-1/2))^2 and
  a(r)=1/r-r+sqrt r-1/sqrt r+log r. For arbitrary b,b'>0,
  H=C+D-a(r), D>=0, and a(1/r)=-a(r).
  On the fixed source1 even windows A=2K,B=2K+2,
  lim integral(C-H)=-Delta and lim integral(G-C)=Delta
  for some Delta>=1/5184, although W_N<=log24 for every N.
  Also lim integral|a(b_(2K+2)/b_(2K))|>=7/157464.
  Thus both the residual G-C charges and the absolute skew charges
  accumulate linearly on an allowed H2 cycle.
  At full-pd cuts A=4,B=6, certified original-torus integrals satisfy
  integral(C-H)<-1/5 and integral a(r)>1/25.
  At s=(3+4i)/5,u=1, the same complete window has C-H>2/5,
  with b_4=1277/125 and b_6=6997/3125.
  For any b,b'>0, |A|^2<=b, complex R and epsilon>0,
  2|Re[(b'^(-1/2)-b^(-1/2)) A conjugate(R)/sqrt b']|
  <=epsilon h(b'/b)+epsilon^-1 b|R|^2/b'^2.
  On the source1 cycle, for |R|=1 at every unit step,
  integral b_N|R|^2/b_(N+1)^2>=1/2700.
  These statements exclude only the specified unsigned or weakened
  payments. The general integrated comparison C<=H after integration
  and the original-source joint signed bound remain open.
status: proved
tier: 0
depends_on: [L10287]
created: 2026-10-28T10:53:46Z
updated: 2026-10-28T10:53:46Z
---

# Original density variation and cycle payment obstructions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10289_original_density_variation/_proof|_proof]]: Exact density identities, certified finite signs, and fixed-source cycle limits rule out specified unsigned payments while retaining the open signed joint estimate.

[[theory/g2_divergence/L10289_original_density_variation/evidence/_index|evidence/]]: Portable exact finite controls and certified original-torus signs; all infinite statements retain separate mathematical proofs.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or formal verification is asserted. Numerical clauses use explicit strip
and arithmetic error allowances; the infinite cycle limits have analytic proofs.

**Dependency role.**
[[theory/g2_divergence/L10287_anchored_source_transport/_index|L10287 supplies the bounded comparison W_N-M_N and the reset construction whose weight variation motivates this test]].

Read [_proof.md](_proof.md) for the exact statement's definitions and proof.
The counterexample is one fixed positive integer source through all cuts.
It permits cycles and does not refute a divergence-specific signed estimate.

## How to verify

From the repository root run:

    uv run --no-sync python -O wiki/theory/g2_divergence/L10289_original_density_variation/evidence/main.py

The driver rebuilds the rational pointwise sign, two certified Haar signs,
and the finite source and formal-word controls used in the linked research.
It does not infer the infinite limits from a grid. Expected runtime is
under a minute; --quick keeps the full coverage.

## Roadmap

The stated cycle obstruction and finite signs are proved at author standing.
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/source_scope|The source-scope analysis preserves the lift and horizon controls]].
The open joint estimate remains in
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source|the complete anchored proof sketch]];
no bound follows merely by decomposing its logarithmic increment.
