---
name: theory/models_computation/L9588_threefold_height_carries
title: "L9588: a native family of threefold height carries"
desc: "A torsion average divided by three gives an exact parameterized family of native complete-maximum descents, including a source with inherited divisor 157."
id: L9588
statement: "Let p0,k0 be coprime positive integers with k0<p0<2k0 and 2^p0>3^k0. Set h_j=(-p0 j) mod k0 and q_j=(h_((j+1) mod k0)+p0-h_j)/k0. On three copies of these positions start with a_j=1. At a nonempty set of positions satisfying q_(j-1)=q_j=2, replace the three exponents by a permutation of (0,0,2). Suppose every ell_j=q_(j mod k0)+a_(j+1)-a_j is positive, with indices cyclic modulo 3k0. The gaps ell_j define a primitive word w of type (3p0,3k0). For every positive odd s with D=2^(3p0)-3^(3k0) dividing sS(w), its positive native cycle admits the height transport P=(1+y+y^2)/3. The transported vector is a dyadic power vector, the output is native at the same s, and its primitive type is (p0,k0) with strictly smaller complete maximum. The case (p0,k0)=(46,29), modified positions (1,6,11,18,23), and high-copy choices (1,2,3,2,3), has gcd(D,S)=157, native offset D/157 coprime to 157, and source minimum greater than five times that offset."
status: proved
tier: 0
depends_on: [L9586]
created: 2026-10-28T06:45:34Z
updated: 2026-10-28T06:45:34Z
---

# L9588: a native family of threefold height carries

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9588_threefold_height_carries/_proof|_proof]]: Three powers average to a power exactly in the equal or (a,a,a+2) cases; cyclic gap construction and invertibility modulo three pay the native transport.

***

**Standing.** Author-recorded parameterized construction and exact witness.
This is a family of ordinary offset cycles, not an existence or exclusion
theorem for nonterminal unit cycles.

**Dependency roles.**
[[theory/models_computation/L9586_positive_height_transport/_index|L9586]]
supplies the positive decoder and complete cap. The [proof](_proof.md)
establishes power closure, full-D divisibility and primitivity. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/certificates|exact witness specification]]
retains the large integers and the finite generator.

## Verification

From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/height_transports/evidence/main.py

The two compact parameter inputs reconstruct the entire source and target,
then check every ordinary phase, parity and cap. No saved output is read.

## Roadmap

- [x] Literal source family, arithmetic carries, full modulus and all caps.
- [x] Exact source inheriting a nontrivial part of D.
- [ ] Find a unit-source forcing argument beyond this offset construction.
