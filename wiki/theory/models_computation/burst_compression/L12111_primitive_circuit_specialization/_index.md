---
name: theory/models_computation/burst_compression/L12111_primitive_circuit_specialization
title: "Primitive circuits span the evaluated kernel"
desc: "Fundamental polynomial circuits span a full-rank specialization and have a coefficient bound in terms of their spans."
tags: []
sources: []
id: L12111
statement: |
  Let 1<=n<m, let T(Y) be an n by m matrix over Z[Y], and let q be a nonzero rational with rank T(q)=n. Choose n column indices J with det T_J(q) nonzero. For each k outside J, form the signed cofactor kernel vector Delta^k on J union {k}, extended by zero elsewhere, and divide its coordinates by their gcd g_k in Z[Y] to obtain b^k. Then every b^k is integral, Tb^k=0, g_k(q) is nonzero, and the m-n vectors b^k(q) form a rational basis of ker T(q). If every entry of T is zero or a monomial of the form +Y^e or -Y^e with e>=0, then each nonzero coordinate satisfies ||b^k_j||_1 <= 2^(deg b^k_j-ord b^k_j) n!. No degree bound or integral-module generation assertion is included.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:35:00Z
updated: 2026-10-29T09:43:29Z
---

# Primitive circuits span the evaluated kernel

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L12111_primitive_circuit_specialization/_proof|_proof]]: A fixed nonsingular minor gives the point basis; polynomial division and Mahler measure give its conditional height bound.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent review is
asserted. The coefficient l1 norm is the sum of the absolute values of the
integer coefficients; order and degree are used only for nonzero coordinates.
The gcd is normalized to have positive leading coefficient, so every division
takes place in Z[Y].

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/circuits|The profile application]] records the remaining paid degree bound and exact
finite checks. A nonsingular pivot set at q suffices; there is no additional
requirement that every point-kernel circuit preserve its support rank over
Q(Y). The result does not turn an arbitrary short field basis into a short
point basis.

## Roadmap

The stated algebraic result is closed at its recorded scope. The cofinal
profile cutoff and the price of saturation or integral degree reduction remain
open in the linked application.
