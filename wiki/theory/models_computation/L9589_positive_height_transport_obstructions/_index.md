---
name: theory/models_computation/L9589_positive_height_transport_obstructions
title: "L9589: exact limits of positive height transport"
desc: "Positive multiplication without scalar division is rigid in coprime type; two native offset sources admit no strictly smaller native target through any nonnegative height-algebra multiplier."
id: L9589
statement: "First, let H in Z[x] have exactly one monomial of coefficient one in each residue modulo k and minimum exponent zero. If F in Z[x] has nonnegative coefficients and every coefficient of FH reduced modulo x^k-2 is a power of two, then F reduced modulo x^k-2 is a power-of-two scalar times a monomial. Second, for the native 3x+13 cycle through 131 of primitive type (24,15) and maximum 2786, and for the native 3x+10289 cycle through 19615 of primitive type (17,10) and maximum 141100, no nonnegative rational Laurent-polynomial multiplier in the full height algebra of L9586 transports the source to a native word of the same displayed type with strictly smaller complete maximum. These second assertions include arbitrary finite degrees and scalar divisions. They concern the stated nonunit offsets, not hypothetical unit 3x+1 sources."
status: proved
tier: 0
depends_on: [L9586]
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# L9589: exact limits of positive height transport

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9589_positive_height_transport_obstructions/_proof|_proof]]: A residue-zero parity argument excludes nontrivial scalar-free products; complete bounded graphs and unique negative quotient coordinates exclude all positive multipliers on two exact sources.

***

**Standing.** Author-recorded algebraic obstruction and finite exhaustive
certificates with their reduction to all multipliers. The
[proof](_proof.md) states both scopes exactly.

**Dependency roles.**
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]]
defines the full algebra and its positive monomial permutations. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/certificates|signed certificates]]
reach smaller cycles from both sources after abandoning positivity and
paying all phase inequalities explicitly. Thus these obstructions do
not exclude signed arithmetic transport.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py

The entry point reconstructs the complete bounded native graphs, every
compatible smaller target, the nonsingular source multiplication matrices,
and their unique signed quotients. This is author evidence, not an
independent whole-statement examination.

## Roadmap

- [x] Scope the scalar-free obstruction and exhaust the two positive cones.
- [x] Retain signed repairs with actual source-phase divisibility and caps.
- [ ] Supply a unit-specific arithmetic choice; these examples do not
  decide that implication.
