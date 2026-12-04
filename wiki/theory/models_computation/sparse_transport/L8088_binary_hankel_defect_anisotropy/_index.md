---
name: theory/models_computation/sparse_transport/L8088_binary_hankel_defect_anisotropy
title: "L8088: Exponential last-direction cost with a bounded determinant root"
desc: "Exponential last-direction cost with a bounded determinant root."
tags: []
sources: []
id: "L8088"
statement: "Let w be sufficiently large and even, k=w/2, D=3w, and let a binary word repeat the length-w block with polynomial 1+X+X^3, with only digit s=D+w-k flipped. For its w by (D+1) Hankel contact matrix, the last k coordinates of the integer kernel project onto a lattice Lambda_k of index D_w=|Norm(alpha^w-1)|, where alpha is the real root of 1+X+X^3. Writing R^2=1/|alpha|, every full integer rational-kernel span contains a vector of l1 norm at least (1/2)R^(2(w-k+1)/3), whereas D_w^(1/k) stays bounded. Thus a fixed polynomial in w times that determinant root cannot bound the full-span price."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# L8088: Exponential last-direction cost with a bounded determinant root

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L8088_binary_hankel_defect_anisotropy/_proof|_proof]]: Complete author argument and exact limitations.

***

Let w be sufficiently large and even, k=w/2, D=3w, and let a binary word repeat the length-w block with polynomial 1+X+X^3, with only digit s=D+w-k flipped. For its w by (D+1) Hankel contact matrix, the last k coordinates of the integer kernel project onto a lattice Lambda_k of index D_w=|Norm(alpha^w-1)|, where alpha is the real root of 1+X+X^3. Writing R^2=1/|alpha|, every full integer rational-kernel span contains a vector of l1 norm at least (1/2)R^(2(w-k+1)/3), whereas D_w^(1/k) stays bounded. Thus a fixed polynomial in w times that determinant root cannot bound the full-span price.

## Scope and significance

The obstruction is anisotropy: an index controls a product of directional
costs and need not control the last one. It does not refute the much weaker
exponential rate required by the native convergence sketch.

## Standing and verification

Complete author-recorded argument, tier 0. No independent review or formal
verification is asserted. The [proof](_proof.md) states every consumed
algebraic and arithmetic input. No external source theorem is imported.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/kernel_lifts/_index|The exact finite evidence checks the constructions, complete original-source inputs and controls]].
Run its documented entry point from the repository root. The finite checks
do not prove an all-width coefficient estimate.

## Roadmap

No obligation remains for the stated proposition.
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/kernel_lifts|The contact-kernel sketch retains the native supply, coefficient-price and full positive residual gaps]].
