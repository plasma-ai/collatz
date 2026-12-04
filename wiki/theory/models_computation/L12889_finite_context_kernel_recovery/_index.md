---
name: theory/models_computation/L12889_finite_context_kernel_recovery
title: "L12889: Smooth recovery of finite-context kernels"
desc: "Full P/Q context consistency forces smooth affine coefficients; identity pure interiors force the identity code."
tags: []
sources: []
id: "L12889"
statement: "Let P=12122 and Q=1212122. On the full binary context graph with states of length ell>=1, process the edge letter at any fixed index 0<=c<ell. If rational K and state offsets rho satisfy T_e=K C_L+2^E_L rho_next-3^N_L rho_prev for integer edge loads T_e, then K and every offset belong to Z[1/6]. On a positive ordinary periodic source, consistent within-edge loads 2^d with d>=0 and positive b_i=a_i-d_i+d_(i+1) therefore recover a positive ordinary same-type target. If both pure-state interior patterns have d=0, every digit is zero and the code is the identity. No existence or strict-height assertion is made for suitable nonidentity loads."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# L12889: Smooth recovery of finite-context kernels

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12889_finite_context_kernel_recovery/_proof|_proof]]: Pure-state elimination proves smooth recovery and the nonnegative-load rigidity lemma; localized repairs retain their conductor obligation.

[[theory/models_computation/L12889_finite_context_kernel_recovery/evidence/_index|evidence/]]: Exact rerunnable author checks for L12889, with the finite scope separated from its mathematical reduction.

***

Let P=12122 and Q=1212122. On the full binary context graph with states of length ell>=1, process the edge letter at any fixed index 0<=c<ell. If rational K and state offsets rho satisfy T_e=K C_L+2^E_L rho_next-3^N_L rho_prev for integer edge loads T_e, then K and every offset belong to Z[1/6]. On a positive ordinary periodic source, consistent within-edge loads 2^d with d>=0 and positive b_i=a_i-d_i+d_(i+1) therefore recover a positive ordinary same-type target. If both pure-state interior patterns have d=0, every digit is zero and the code is the identity. No existence or strict-height assertion is made for suitable nonidentity loads.

This is an author-recorded result, tier 0. No independent review or formal verification is asserted. The [_proof.md](_proof.md) gives the argument; the [evidence description](evidence/_index.md) specifies exact checks and their limits.

**Context.** [[theory/models_computation/L9732_coupled_exponent_transfers/_index|L9732 gives the coupled-transfer and rational-flattening interface]]. The proof here is self-contained and does not consume a stronger ordinary-source selector.

## Roadmap

The stated result is proved at author scope. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|The source-selector analysis records the remaining coverage gap and the tested repairs]].
