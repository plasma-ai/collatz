---
name: theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary
title: "Arithmetic densities with literal height boundary"
desc: "Compatible affine residue laws with an explicit precision residual and literal ordinary-height boundary."
id: "L8129"
statement: "For m=3 or 5 and sigma=+1 or -1, the k independent affine digits z -> (mz+sigma)/2^a with probabilities 2/3^a define compatible residue laws mu_k and h_k=m^k mu_k. For plus three and beta>0, G_K=sum_{j=0}^K beta^(-j)h_j satisfies P G_K=beta(G_K-1)+beta^(-K)h_(K+1). If P_H keeps literal predecessors in U_H={odd n: N<=n<=H, 3 does not divide n} and B_(K,H)=(P-P_H)G_K, then B_(K,H)-B_(K,2H+1) is exactly the inverse-branch sum over new sources H<n<=2H+1, with at most one new source for each old target."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Arithmetic densities with literal height boundary

[[theory/models_computation/unit_return_trace/_index|..]]

[[theory/models_computation/unit_return_trace/L8129_arithmetic_density_boundary/_proof|_proof]]: Argument, exact scope and controls for the stated proposition.

***

For m=3 or 5 and sigma=+1 or -1, the k independent affine digits z -> (mz+sigma)/2^a with probabilities 2/3^a define compatible residue laws mu_k and h_k=m^k mu_k. For plus three and beta>0, G_K=sum_{j=0}^K beta^(-j)h_j satisfies P G_K=beta(G_K-1)+beta^(-K)h_(K+1). If P_H keeps literal predecessors in U_H={odd n: N<=n<=H, 3 does not divide n} and B_(K,H)=(P-P_H)G_K, then B_(K,H)-B_(K,2H+1) is exactly the inverse-branch sum over new sources H<n<=2H+1, with at most one new source for each old target.

The construction uses affine residues and a cyclic geometric convolution. Literal predecessor heights are kept in P_H; reducing a state modulo 3^k does not reduce its ordinary height.

**Standing.** Author-recorded tier 0. No independent verification or Lean proof is claimed.

## How to verify

Read the accompanying argument and [[research/models_computation/unit_return_trace/arithmetic_boundary/evidence/_index|Shared evidence gives the exact finite scope and replay command]].

## Roadmap

The stated result is complete at author level. [[theory/models_computation/unit_return_trace/L8133_integer_word_exponential_moment/_index|The remaining exponential-moment assertion stays open]].
