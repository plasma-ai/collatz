---
name: theory/models_computation/sparse_transport/L5177_sparse_affine_defects
title: "L5177: A lower bound on defects from an affine code"
desc: "A positive integer code below an affine envelope needs logarithmically many defects; infinitely sparse changes only at powers of seven are excluded."
tags: []
sources: []
id: L5177
statement: "Suppose a positive integer realizes an infinite guarded closed-return code with 19<=k_i<=b+d(i-1)+e, where b>=19,d>=1,e>=0 are fixed integers. Call i a defect when k_i differs from b+d(i-1). Then the number of defects up to N is at least log(N)/log(6)-O(1), with constant depending on the source and b,d,e. Specifically, a clean window of 5t+1 macros after t>=1 macros forces log2(Z_0+100)>(d/8)t^2+[66+(287d-28b-47e)/80]t+b-19. Consequently k_i=20+(i-1)+1_(i is a power of 7) cannot be the infinite code of a positive integer."
status: proved
tier: 0
depends_on: ["L5176"]
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:53:05Z
---

# L5177: A lower bound on defects from an affine code

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5177_sparse_affine_defects/_proof|_proof]]: A positive integer code below an affine envelope needs logarithmically many defects; infinitely sparse changes only at powers of seven are excluded.

***

Suppose a positive integer realizes an infinite guarded closed-return code with 19<=k_i<=b+d(i-1)+e, where b>=19,d>=1,e>=0 are fixed integers. Call i a defect when k_i differs from b+d(i-1). Then the number of defects up to N is at least log(N)/log(6)-O(1), with constant depending on the source and b,d,e. Specifically, a clean window of 5t+1 macros after t>=1 macros forces log2(Z_0+100)>(d/8)t^2+[66+(287d-28b-47e)/80]t+b-19. Consequently k_i=20+(i-1)+1_(i is a power of 7) cannot be the infinite code of a positive integer.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5176_transported_affine_windows/_index|L5176 supplies the window inequality with the actual preceding exponent retained]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The mathematical argument and its exact
scope are retained in that proof. Finite checks are supplied by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|the return-code evidence]], whose checks do not
establish the universal statements by themselves. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its use and the
unresolved all-code and occupation estimates are set out in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]].
No convergence theorem or all-source occupation bound is claimed here.
