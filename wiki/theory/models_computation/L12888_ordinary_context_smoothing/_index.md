---
name: theory/models_computation/L12888_ordinary_context_smoothing
title: "L12888: Ordinary scalar and context smoothing"
desc: "Guarded two-level smoothing and recurring context rules supply strict ordinary descent on precise source languages."
tags: []
sources: []
id: "L12888"
statement: "Let x be a positive ordinary 3x+1 cycle of odd type (n,E), E<2n. For a cyclic exponent alphabet {1,m+1}, m>=2, the scalar map in the proof with 1<=k<m gives a strict same-type ordinary nonterminal target exactly when J=(2^m-1)/(2^gcd(m,k)-1) divides x_i+1. This guard is automatic if gcd(J,2^n-3^n)=1, in particular for {1,3} and {1,7}. Independently of that guard, the displayed context maps give strict same-type ordinary nonterminal targets for {1,5} words with no consecutive fives, and for cyclic concatenations 1^s5^r with s>=4 and r in {1,2}. Every target unhalved production is below the original complete maximum. These suppliers exclude their source classes for a globally least-maximum nonterminal cycle; no unrestricted source coverage is asserted."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# L12888: Ordinary scalar and context smoothing

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12888_ordinary_context_smoothing/_proof|_proof]]: Exact scalar guards, context recurrences, ordinary recovery and every intermediate height.

[[theory/models_computation/L12888_ordinary_context_smoothing/evidence/_index|evidence/]]: Exact rerunnable author checks for L12888, with the finite scope separated from its mathematical reduction.

***

Let x be a positive ordinary 3x+1 cycle of odd type (n,E), E<2n. For a cyclic exponent alphabet {1,m+1}, m>=2, the scalar map in the proof with 1<=k<m gives a strict same-type ordinary nonterminal target exactly when J=(2^m-1)/(2^gcd(m,k)-1) divides x_i+1. This guard is automatic if gcd(J,2^n-3^n)=1, in particular for {1,3} and {1,7}. Independently of that guard, the displayed context maps give strict same-type ordinary nonterminal targets for {1,5} words with no consecutive fives, and for cyclic concatenations 1^s5^r with s>=4 and r in {1,2}. Every target unhalved production is below the original complete maximum. These suppliers exclude their source classes for a globally least-maximum nonterminal cycle; no unrestricted source coverage is asserted.

This is an author-recorded result, tier 0. No independent review or formal verification is asserted. The [_proof.md](_proof.md) gives the argument; the [evidence description](evidence/_index.md) specifies exact checks and their limits.

**Context.** [[theory/models_computation/L9732_coupled_exponent_transfers/_index|L9732 gives the coupled-transfer and rational-flattening interface]]. The proof here is self-contained and does not consume a stronger ordinary-source selector.

## Roadmap

The stated result is proved at author scope. [[research/models_computation/native_offset_descent/closed_decoders/ordinary_constructors/cut_packing/kernel_smoothing|The source-selector analysis records the remaining coverage gap and the tested repairs]].
