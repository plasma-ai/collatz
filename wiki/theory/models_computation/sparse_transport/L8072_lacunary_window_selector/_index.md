---
name: theory/models_computation/sparse_transport/L8072_lacunary_window_selector
title: "L8072: Lacunary window selection has a finite source ceiling"
desc: "Lacunary window selection has a finite source ceiling."
tags: []
sources: []
id: "L8072"
statement: "Let A=3^40, B=2^63, d=3^19, c0=8d+2^33, M=A-B, rho=A/B, q=B/A, and let positive integers y_i obey B y_(i+1)=A y_i+c0+d epsilon_i with epsilon_i in {0,1} for L steps. Put Y_i=M y_i+c0. For integers T,p,s,w>=1 with (T+1)B^p<A^p and (T+1)^s>(sT+1)^w, set D=p(s-1). If L>=D+w, then B^w(1-q^p)<=T rho^D(Y0+d). For a complete source with Y0+d<7MR, T=2,p=4,w=36028797018963968,s=1392829514098321040 excludes L>=D+w whenever R<=2^49000000000000000. For every admissible choice, the source-free coverage C=63w+log2(1-q^p)-log2(T)-D log2(rho) is less than 63*2^64+1. This is a finite-height result, not an all-height lifetime estimate."
status: "proved"
tier: 0
depends_on: ["L8064"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:00:37Z
---

# L8072: Lacunary window selection has a finite source ceiling

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8072_lacunary_window_selector/_proof|_proof]]: Proof of lacunary window selection has a finite source ceiling.

***

Let A=3^40, B=2^63, d=3^19, c0=8d+2^33, M=A-B, rho=A/B, q=B/A, and let positive integers y_i obey B y_(i+1)=A y_i+c0+d epsilon_i with epsilon_i in {0,1} for L steps. Put Y_i=M y_i+c0. For integers T,p,s,w>=1 with (T+1)B^p<A^p and (T+1)^s>(sT+1)^w, set D=p(s-1). If L>=D+w, then B^w(1-q^p)<=T rho^D(Y0+d). For a complete source with Y0+d<7MR, T=2,p=4,w=36028797018963968,s=1392829514098321040 excludes L>=D+w whenever R<=2^49000000000000000. For every admissible choice, the source-free coverage C=63w+log2(1-q^p)-log2(T)-D log2(rho) is less than 63*2^64+1. This is a finite-height result, not an all-height lifetime estimate.

**Dependency roles.** L8064 supplies the literal balanced recurrence and the complete-source inequality Y0+d<7MR. [[theory/models_computation/sparse_transport/L8064_balanced_pair_finite_height_bound/_index|L8064]]

## Standing and verification

The argument is complete at author-recorded tier 0. No independent review or formal verification is asserted. The [proof](_proof.md) states the scope. [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/windows/_index|The exact window evidence checks the numerical certificates, unchanged originals and controls]].

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/window_selection|The window-selection sketch states the remaining quantitative supplier and full positive exit gap]]. No further obligation remains for this stated lemma.
