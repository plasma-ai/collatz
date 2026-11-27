---
name: theory/models_computation/growing_burst_arithmetic/L11611_binary_zero_scale_scope/_proof
title: "Proof of L11611"
desc: "Complete author argument at the stated scope."
tags: []
sources: []
created: 2026-10-29T12:10:00Z
updated: 2026-10-29T12:10:00Z
---

# Proof of L11611

***

If f_N vanishes on K_N, the whole source row belongs to the rational row space of the digit matrix. The gluing and binary-state argument in L11600's proof uses exactly this row-space conclusion; the preceding small-height hypothesis there is only one way to obtain it. On a chain with L_next<=N, that argument produces one rational recurrence with fixed degree bounded by the first L and the finite inequality

    (p/q)^(N_last+1-h) <= 2 h^(2+h/2).

This cannot hold on an unbounded zero chain. If an arbitrary gluing chain had only finitely many nonzero scales, its remaining tail would be such a zero chain; hence it has infinitely many nonzero scales.

Suppose, contrary to the interval assertion, that every sufficiently large interval (N,4N/3] contained a zero scale. Starting at any sufficiently large zero scale, choose a new zero scale in that interval repeatedly. The chain is strictly increasing and unbounded, and each next L is at most the previous N. This contradicts the preceding conclusion. Therefore zero-free intervals of the stated form occur arbitrarily far out. This argument does not say every interval is zero-free or even contains a nonzero scale.

If every scale in [N0,M] is zero, the consecutive chain satisfies L_next<=N. L11600's finite inequality applies with initial h=floor(3N0/4), yielding the displayed bound. It only limits zero intervals to a constant times N0 log N0 for fixed p/q, not to a multiplicative interval of ratio 4/3.

For a general fixed carry c'!=0, the recurrence and digit annihilation still imply q^L|s(a), and

    |y_j| <= (|y0|+|c'|/(p-q)) (p/q)^j.

A universal word-only last-minimum bound with a strict exponential margin below q^L/(p/q)^b would eventually annihilate the source functional on every required chain. The gluing argument still applies. Its binary states bound the represented source values, contradicting positive exponential growth. Positive c' gives that growth from y0>0. For c'<0, any unbounded positive path can be restarted at a value greater than |c'|/(p-q); the recurrence then gives a positive exponential lower bound. Bounded positive cycles are not excluded by this argument.

Clearing one fixed rational denominator scales both source and carry to integers without changing the ratio or word, giving the rational-source consequence. No converse preserving carry 115 and the proper GE coset is proved; there is no strict implication classification here.

Finally, a theorem about the word-defined kernel may assume that the word arises from the specified positive integer source, carry and coset. The formula defining the kernel does not require that its theorem have word-only hypotheses. The universal all-carry conclusion is therefore not a requirement on every source-conditioned GE argument. The native task remains the integer/coset problem.
