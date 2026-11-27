---
name: theory/models_computation/source_elimination/L5486_finite_clock_stages
desc: "Finite clock caps make guarded affine normalization summable without a uniform cost bound on an unbounded certificate selector."
tags: []
sources: []
id: L5486
statement: "In the positive quotient Q, rank rho and killed pushforward L of L5250, start with a(j,v)=2^(-j)v^(-2). At cap K repeatedly apply, in any fixed deterministic order, all literal word-pair mergers of lengths at most K from the current least odd representative, with slope ratio delta<1 and intercept beta<=0, until no rule applies or the source is absorbed. Let b_0=a and b_K=N_K b_(K-1), preserving original labels and weights. Every finite stage is defined and a-b_J=(I-L)H_J for some H_J in ell1. The sequence b_J converges in ell1, and its limiting total mass equals the original mass on nonterminating Q sources. The signed terminal-flux identity and the fixed-J occupation bound of L5250 hold. The same finite-stage conclusions hold upon adding finitely many delta<1, beta>0 word pairs per cap, accepted only at actual strict rank decreases. No uniform bound on the correction norms or on cap-dependent contraction constants is asserted."
status: proved
tier: 0
depends_on: [L5250, L5485]
created: 2026-10-26T23:20:00Z
updated: 2026-10-27T02:29:44Z
---

# theory/models_computation/source_elimination/L5486_finite_clock_stages

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5486_finite_clock_stages/_proof|_proof]]: Finite catalogues contract rank uniformly within a cap; integer rank and original-atom domination give the residual limit across caps.

***

The [proof](_proof.md) has author standing at tier 0. It uses the exact
quotient and finite original log-square moment of
[[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250]],
and the conditional completeness of
[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/_index|L5485]].

This removes a uniform arbitrary-suffix cost bound from the
[[research/models_computation/recursive_source_guards/_index|recursive guard sketch]].
It does not prove that residual mass vanishes. That assertion remains
equivalent to termination of every positive integer. There is no exchange
of the infinite cap sum with the occupation limit and no bound on that
infinite sum of cochain norms.

The proof is noncomputational. Finite exact lifted mergers and their signed
quotient boundaries are checked with
[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/evidence/_index|the binary-carry evidence]].

## Roadmap

Finite-stage cost and the residual-limit identification are closed at
author standing. Residual extinction remains open and equivalent to the
target. The linked recursive-guard research must supply its arithmetic
coverage input; no uniform arbitrary-suffix cost estimate is required by
this finite-cap consumer.
