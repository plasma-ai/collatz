---
name: theory/models_computation/source_elimination/L5512_word_constant_compiler
desc: "An exact finite grammar compiles all affine pure-exponent companions at a fixed terminal clock."
tags: []
sources: []
id: L5512
statement: "Let A>=3,Y=3^A and a native word of length t from Y-10 have o odd letters and endpoint(3^o*Y+c)/2^t. Define P_0(-1)={0}, P_0(c)=empty otherwise, and P_t(c)=P_(t-1)(c) union {p+1:p in P_(t-1)((c-2^(t-1))/3)}, omitting the second set unless its argument is integral. Each p in P_t(c), with d=o-p and A+d>=1, supplies a positive companion b_d=2*3^(A+d-1)-1 of rank2^(A+d) and a native merger T^t(Y-10)=T^(t+1)(b_d). It is eligible relative to an unchanged original rank R precisely when2^(A+d)<R. Conversely every affine cylinder merger between Y-10 and such a post-first-O companion has equal head lengths and arises from this grammar. This is finite-clock completeness for this companion class, not fixed-source coverage."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:50:25Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/source_elimination/L5512_word_constant_compiler

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5512_word_constant_compiler/_proof|_proof]]: An exact finite grammar compiles all affine pure-exponent companions at a fixed terminal clock.

[[theory/models_computation/source_elimination/L5512_word_constant_compiler/evidence/_index|evidence/]]: Exact native words, rank inequalities, original labels and complete positive control cycles.

***

Let A>=3,Y=3^A and a native word of length t from Y-10 have o odd letters and endpoint(3^o*Y+c)/2^t. Define P_0(-1)={0}, P_0(c)=empty otherwise, and P_t(c)=P_(t-1)(c) union {p+1:p in P_(t-1)((c-2^(t-1))/3)}, omitting the second set unless its argument is integral. Each p in P_t(c), with d=o-p and A+d>=1, supplies a positive companion b_d=2*3^(A+d-1)-1 of rank2^(A+d) and a native merger T^t(Y-10)=T^(t+1)(b_d). It is eligible relative to an unchanged original rank R precisely when2^(A+d)<R. Conversely every affine cylinder merger between Y-10 and such a post-first-O companion has equal head lengths and arises from this grammar. This is finite-clock completeness for this companion class, not fixed-source coverage.

The [proof](_proof.md) gives the complete argument; [executable evidence](evidence/_index.md) checks exact affine coefficients, guards and stated finite witnesses. Standing is author-recorded only.

The [[research/models_computation/recursive_source_guards/_coverage_compiler|whole-source coverage sketch]] states the remaining global input and the scopes of the failed repairs.

## Roadmap

The stated finite-clock pure-exponent companion grammar is closed at author standing (tier 0; no independent review or Lean formalization). Extending finite-clock completeness to fixed-source coverage in [[research/models_computation/recursive_source_guards/_coverage_compiler|the whole-source coverage sketch]] remains open.
