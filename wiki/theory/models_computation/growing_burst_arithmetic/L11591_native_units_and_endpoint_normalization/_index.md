---
name: theory/models_computation/growing_burst_arithmetic/L11591_native_units_and_endpoint_normalization
title: "L11591: Native units and endpoint normalization"
desc: "L11591: Native units and endpoint normalization."
tags: []
sources: []
id: "L11591"
statement: "Let a positive finite shortcut orbit have odd integer multiplier m>1, nonzero integer carry c, actual parities epsilon_j, g_j=m^(j-S_j), Y_j=g_j*n_j and d_j=c*epsilon_j*g_j, where S_j counts odd steps before j. Fix b=N+1 and L>=1 within the given orbit, and K={a=(a_0,...,a_N): sum_i a_i*d_(b+t-i)=0 for 0<=t<L}. Put Gamma=sum_i a_i*g_(b-i) and B_Y=sum_i |a_i|*Y_(b-i). For Gamma nonzero on K, let p_act=min_(a in K_R,Gamma=1) B_Y. The norm of the endpoint functional sum_i a_i*g_(b+L-i) on {a in K_R: B_Y<=1} is D_act=m^L/p_act. Reweighting z_i=a_i*g_(b-i) and clearing its whole diagonal lattice leaves the integer infimum of B_Y/|Gamma| equal to this rational and real minimum. For the positive constant-unit affine replay of the same word, with nonzero constant functional and minimum p_twin, its endpoint norm is D_twin=1/p_twin; hence D_act/D_twin=m^L*p_twin/p_act. For any fixed kernel and functional, positive weights with l*w_i<=v_i<=h*w_i give l*p(w)<=p(v)<=h*p(w)."
status: "proved"
tier: 0
depends_on: ["L8202"]
created: "2026-10-29T02:55:57Z"
updated: 2026-10-29T03:01:49Z
---

# L11591: Native units and endpoint normalization

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11591_native_units_and_endpoint_normalization/_proof|_proof]]: Complete author argument for native units and endpoint normalization.

***

Let a positive finite shortcut orbit have odd integer multiplier m>1, nonzero integer carry c, actual parities epsilon_j, g_j=m^(j-S_j), Y_j=g_j*n_j and d_j=c*epsilon_j*g_j, where S_j counts odd steps before j. Fix b=N+1 and L>=1 within the given orbit, and K={a=(a_0,...,a_N): sum_i a_i*d_(b+t-i)=0 for 0<=t<L}. Put Gamma=sum_i a_i*g_(b-i) and B_Y=sum_i |a_i|*Y_(b-i). For Gamma nonzero on K, let p_act=min_(a in K_R,Gamma=1) B_Y. The norm of the endpoint functional sum_i a_i*g_(b+L-i) on {a in K_R: B_Y<=1} is D_act=m^L/p_act. Reweighting z_i=a_i*g_(b-i) and clearing its whole diagonal lattice leaves the integer infimum of B_Y/|Gamma| equal to this rational and real minimum. For the positive constant-unit affine replay of the same word, with nonzero constant functional and minimum p_twin, its endpoint norm is D_twin=1/p_twin; hence D_act/D_twin=m^L*p_twin/p_act. For any fixed kernel and functional, positive weights with l*w_i<=v_i<=h*w_i give l*p(w)<=p(v)<=h*p(w).

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11591_native_units_and_endpoint_normalization/_proof|complete argument]] has no independent review or Lean warrant.

## How to verify

Dependency role: [[theory/models_computation/growing_burst_arithmetic/L8202_normalized_directional_optimum/_index|L8202 supplies the finite rational/integer equality for the native homogeneous quotient]].

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/evidence/_index|exact finite evidence with its declared domain]]. Numerical tests support only their stated finite claims.

## Roadmap

This result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/_index|source-conditioned construction]] retains the open primitive height and native Gamma-price estimates.
