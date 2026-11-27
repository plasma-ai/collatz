---
name: theory/g2_divergence/L10294_joint_endpoint_reset_kernel
title: "Joint endpoint reset and failure of displacement compression"
desc: "A two-endpoint kernel retains the exact native reset and source; an actual full-pd source defeats compression to displacement and endpoint parity."
tags: []
sources: []
id: L10294
statement: |
  For one native shortcut orbit x_t=T_(a,c)^t(n), define for N>=l>=1
  K_(l,N)(z,w)=sum_(t<N-l)z^(x_t)w^(x_(t+l)). Let R2 reset each endpoint
  by T_(a,c), and Delta K(u)=K(u^(-1),u). Then
  K_(l,N+1)=R2 K_(l,N)+z^n w^(x_l).
  Writing K=E00(z^2,w^2)+z E10(z^2,w^2)+w E01(z^2,w^2)+zw E11(z^2,w^2)
  and k=(a+c)/2, its reset diagonal is
  Delta R2 K=E00(u^-1,u)+u^-k E10(u^-a,u)+u^k E01(u^-1,u^a)+E11(u^-a,u^a).
  For the actual ternary source 19, time 0 is full pd of depth 2.
  At lag 3 the pairs at times 0 and 5 are (19,22) and (17,20), with
  identical displacement 3 and endpoint parities (odd,even), but their
  reset displacements are -18 and -16. Thus those compressed data alone
  do not determine the reset image, even on an original full-pd source.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T20:04:18Z
---

# Joint endpoint reset and failure of displacement compression

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10294_joint_endpoint_reset_kernel/_proof|_proof]]: A two-endpoint kernel retains the exact native reset and source; an actual full-pd source defeats compression to displacement and endpoint parity.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or formal verification is asserted.

Read the [argument](_proof.md) for definitions, quantifiers and limits.



## How to verify

Read the argument. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]]
recomputes the stated finite controls with rational coefficients and native
integer orbits. It does not infer an infinite bound from sampled prefixes.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/_index|signed transport sketch]] locates its role and the remaining
quantitative supplier. No result here proves L528 or an ordinary-source
block exclusion.
