---
name: theory/models_computation/L9587_two_phase_divisor_selector
title: "L9587: complete finite two-phase divisor selection"
desc: "Every positive two-monomial height transport has a finite exact power-closure search, followed by divisibility of one actual source phase difference."
id: L9587
statement: "In the notation and primitive native source hypotheses of L9586, normalize C_0=1. For each nonzero phase shift nu modulo k choose its basis monomial T_nu, and put V=T_nu C/(T_nu C)_0 and W=T_nu U/(T_nu C)_0. Up to monomial and positive scalar normalization, every positive combination of two distinct monomial phase shifts is C'(t)=(1-t)C+tV, U'(t)=(1-t)U+tW for one nu and 0<t<1. One has V!=C. At any changed coordinate r with C_r=2^a and V_r=2^b, all possible dyadic power closures belong to the finite set t=(2^h-C_r)/(V_r-C_r), where h is an integer strictly between a and b. Checking the other coordinates is necessary and sufficient for power closure; the decoded cycle is native if and only if the reduced denominator B of t divides n_(-nu)-n_0. Every accepted output is positive, has complete maximum strictly below the source maximum, and has type (p,k); at a nonterminal unit 3x+1 source it is nonterminal. In particular |a-b|=1 at any changed coordinate excludes that direction, and a native candidate satisfies B<=|n_(-nu)-n_0|."
status: proved
tier: 0
depends_on: [L9586]
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# L9587: complete finite two-phase divisor selection

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9587_two_phase_divisor_selector/_proof|_proof]]: Monomial normalization leaves k-1 directions; a changed power coordinate fixes finitely many weights, and the actual phase difference supplies the full native test.

***

**Standing.** Author-recorded finite selector and conditional construction.
It proves completeness for this operator class, not existence for every
unit source.

**Dependency roles.**
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]]
supplies the full word decoder, the native one-phase criterion, and the
complete cap once the selector passes. The [proof](_proof.md) determines
every parameter that needs testing.

The [[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/certificates|exact certificates]]
include weights 2/3 and 6/7, native divisor failures in the 5x+1 control,
and complete empty candidate sets at other offsets.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py

The evidence checks the entire finite class for each specified fixture,
including all rejected power closures and native phase quotients.

## Roadmap

- [x] Complete projective directions and finite exponent range.
- [x] Necessary and sufficient source-phase divisor.
- [ ] Prove a unit-source existence implication or replace this class;
  offset-uniform existence is false.
