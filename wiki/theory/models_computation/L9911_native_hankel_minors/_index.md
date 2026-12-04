---
name: theory/models_computation/L9911_native_hankel_minors
title: "Carry Hankel minors have superexponential native examples"
desc: "Finite-field binary words produce large exact difference minors on literal positive finite block paths."
tags: []
sources: []
id: "L9911"
statement: "For every integer k>=2, let N=2^k-1, let g generate the multiplicative group of F_(2^k), and let epsilon_j=Tr(g^j) periodically modulo N. Put delta_j=epsilon_(j+1)-epsilon_j. Then abs(det(delta_(i+j)) for 0<=i,j<N-1)=((N+1)/4)^((N-1)/2). A finite prefix of length 2N of d_j=9-epsilon_j is realized by one positive integer under 128t'=243t-d, and by its literal 3x+1 block path n=36t-5. Consequently no bound C^m with fixed C controls all size-m difference Hankel minors of native finite paths. This does not refute a bound conditioned on a small actual source relative to the prefix length."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T21:45:32Z
---

# Carry Hankel minors have superexponential native examples

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9911_native_hankel_minors/_proof|_proof]]: Finite-field binary words produce large exact difference minors on literal positive finite block paths.

***

**Statement.** For every integer k>=2, let N=2^k-1, let g generate the multiplicative group of F_(2^k), and let epsilon_j=Tr(g^j) periodically modulo N. Put delta_j=epsilon_(j+1)-epsilon_j. Then abs(det(delta_(i+j)) for 0<=i,j<N-1)=((N+1)/4)^((N-1)/2). A finite prefix of length 2N of d_j=9-epsilon_j is realized by one positive integer under 128t'=243t-d, and by its literal 3x+1 block path n=36t-5. Consequently no bound C^m with fixed C controls all size-m difference Hankel minors of native finite paths. This does not refute a bound conditioned on a small actual source relative to the prefix length.

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent examination or Lean verification. The stated scope
does not establish a global Collatz rank.

**How to verify.** Read the proof. From the repository root run
`uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/main.py --part hankel`.
The [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/evidence/_index|evidence contract specifies the finite coverage and exact retained inputs]].

## Roadmap

The stated result is closed at author standing. Its role and the remaining
payment obligations are in the [[research/models_computation/nonlinear_divisibility_reserves/inverse_history/_index|inverse-history research sketch]].
