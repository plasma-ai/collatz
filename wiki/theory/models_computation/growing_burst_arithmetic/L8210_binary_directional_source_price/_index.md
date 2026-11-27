---
name: theory/models_computation/growing_burst_arithmetic/L8210_binary_directional_source_price
title: "L8210: A finite source price from a nonresonant binary row"
desc: "A finite source price from a nonresonant binary row."
tags: []
sources: []
id: "L8210"
statement: "Let p>q>=2 be coprime integers, R=p-q, r=p/q, beta=q/p, and b,K,m be integers with b>=0, K>=1 and m>=b+K. Let qy_(j+1)=py_j+R epsilon_j be a positive integer path through m, with binary epsilon. Let A=sum a_i X^i be an integer polynomial of degree at most b whose digit convolution vanishes for k=b,...,b+K-1. Put Gamma_beta=A(beta), H_beta=sum |a_i|beta^i, W_plus=sum max(a_i,0), W_minus=sum max(-a_i,0). If Gamma_beta>0 and y_0 r^b Gamma_beta>W_plus, or Gamma_beta<0 and y_0 r^b |Gamma_beta|>W_minus, then z_b=sum a_i y_(b-i) is nonzero and q^K<=|z_b|<=(y_0+1)r^b H_beta."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T20:43:07Z"
updated: 2026-10-28T23:26:11Z
---

# L8210: A finite source price from a nonresonant binary row

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8210_binary_directional_source_price/_proof|_proof]]: The proof at the stated finite or conditional scope.

***

Let p>q>=2 be coprime integers, R=p-q, r=p/q, beta=q/p, and b,K,m be integers with b>=0, K>=1 and m>=b+K. Let qy_(j+1)=py_j+R epsilon_j be a positive integer path through m, with binary epsilon. Let A=sum a_i X^i be an integer polynomial of degree at most b whose digit convolution vanishes for k=b,...,b+K-1. Put Gamma_beta=A(beta), H_beta=sum |a_i|beta^i, W_plus=sum max(a_i,0), W_minus=sum max(-a_i,0). If Gamma_beta>0 and y_0 r^b Gamma_beta>W_plus, or Gamma_beta<0 and y_0 r^b |Gamma_beta|>W_minus, then z_b=sum a_i y_(b-i) is nonzero and q^K<=|z_b|<=(y_0+1)r^b H_beta.



This is author-recorded, tier 0. The [proof](_proof.md) has no independent verification or Lean warrant.

## How to verify

Read the argument and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/evidence/_index|exact finite replay]]. The replay checks the stated finite witnesses and identities; it proves no unbounded source estimate.

## Roadmap

The stated proved result has no remaining obligation at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/_index|source-price repair sketch]] retains the open estimates needed for the infinite targets.

[[theory/models_computation/growing_burst_arithmetic/L8215_reversed_jet_constructor/_index|L8215 gives a sufficient reversed-jet construction for this sign hypothesis]], conditional on a short vector in its exact congruence lattice. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/jets|actual index and geometric price]] remain unpaid on cofinal prefixes of one source.
