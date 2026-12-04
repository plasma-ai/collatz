---
name: theory/models_computation/L10954_payer_periodic_growth
title: "Payer-conditioned periodic and uniform matrix growth"
desc: "Literal inverse lifts transfer periodic growth to the uniform exponent and force a constant-spectral-radius productive component."
tags: []
sources: []
id: L10954
statement: "Let f have a finite natural binary matrix representation, f(1)=0, and f(n)>=f(S(n))+1 for every odd unit n>1, where S(n)=oddpart(3n+1). Gate the representation to canonical odd units greater than one and trim it, obtaining dimension d and matrices A_0,A_1. For the sum-of-entries norm set gamma=lim_b (b 2^b)^(-1) sum_{|w|=b} log ||A_w||. All products are nonzero and gamma>=0 exists. Every ultimately periodic accepted family has exponential growth per bit at most gamma on each accepted matrix phase. There is C with ||A_w||<=C(|w|+1)^(d-1) exp(gamma |w|) for every word, and some productive strongly connected component J satisfies rho(A_w restricted to J)=exp(gamma |w|) for every nonempty word. Thus exp(gamma) is an algebraic integer, and gamma=0 forces uniform polynomial growth in word length. The periodic-rate lemma also has the explicitly stated ungated weak-payment version in the proof."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T02:33:44Z
---

# Payer-conditioned periodic and uniform matrix growth

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10954_payer_periodic_growth/_proof|_proof]]: The complete conditional proof, including the order of limits, ordinary guards and exact sparse-case gap.

[[theory/models_computation/L10954_payer_periodic_growth/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

The proof orders its limits: first the length of a periodic target family
with the lift depth fixed, then the lift depth, then the window width. Its
equidistribution calculation is for complete rational periods of denominator
d_0*3^E with fixed d_0 prime to 3. It assumes no normality of powers of 3 and
no general arithmetic-progression mean theorem.

This is a necessary condition on a putative payer, not a construction of one.
Even a scalar length-exponential reader satisfies the growth conclusions
while failing the ordinary edge 7 -> 11.

**Standing.** Author-recorded, tier 0. The argument and exact checks have not
received independent adversarial review or formal verification. No whole-target
solution or exclusion of all finite natural readers is asserted.

## Roadmap

The stated proposition is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|correlated-readout construction]]
records its role and the remaining all-unit payment and complete terminal-cone
obligations. The [proof](_proof.md) states the scope in full; the
[evidence page](evidence/_index.md) describes replay and its limits.
