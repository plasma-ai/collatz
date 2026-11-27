---
name: theory/models_computation/source_elimination/L5502_uniform_palette_exception
desc: "An explicit binary branching set defeats every constant-minus-one affine companion palette at a negative-cycle exit."
tags: []
sources: []
id: L5502
statement: "Let T(x)=x/2 for even 2-adic x and T(x)=(3x+1)/2 for odd 2-adic x. For s=0,1,2 put S(Z)=2^s Z-7, with Z odd. Let C_s be the set whose S(Z) parity sequence is respectively EOOO, OOO, or OEEOOOO, followed by an arbitrary infinite concatenation of OEO and OOE. Then C_s is a nonempty compact subset of the odd 2-adic integers with Hausdorff dimension 1/3. For every Z in C_s and every finite prefix w of its source parity sequence, the constant term of T_w(2^s Z-7) is strictly below -1. For every finite E/O word v the constant term of T_v(aZ-1) is at least -1, for any coefficient a. Consequently no such source prefix and companion word are identical affine functions of Z. In particular no native affine-cylinder merger to any P_c=3^c Z-1, c an integer, covers a point of C_s. This does not exclude isolated equalities at individual Z or assert that C_s contains a positive integer."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:30:08Z
---

# theory/models_computation/source_elimination/L5502_uniform_palette_exception

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5502_uniform_palette_exception/_proof|_proof]]: An invariant interval for formal constants and a binary block construction prove the restricted palette obstruction.

[[theory/models_computation/source_elimination/L5502_uniform_palette_exception/evidence/_index|evidence/]]: Exact affine constants, native residue lifts and block counts for the palette obstruction.

***

The [proof](_proof.md) and [exact checks](evidence/_index.md) are
author-recorded only. The obstruction concerns equality of affine word
maps on a cylinder, not all literal mergers of individual integers.

The [recursive source construction](../../../../research/models_computation/recursive_source_guards/_uniform_palettes.md)
uses this theorem to replace finite survivor counts with an exact
obstruction to an isolated-point description of this restricted palette.
It does not supply a positive original that remains unresolved forever.

## Roadmap

The stated palette obstruction is proved. The integer intersection and
the effect of companions with other constant terms are separate questions.
