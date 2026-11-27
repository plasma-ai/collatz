---
name: theory/g1_tower/L3518_complete_evaluation_kernel_refinement/_proof
title: "Proof: Complete evaluation-kernel refinement"
desc: Exact binary kernel updates retain all polynomial corrections and separate an affine target from a covering bound.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Proof: Complete evaluation-kernel refinement

***

The map from integer coefficient vectors to Z/2^n times Z/h, given by evaluations at r and 1, is onto: constants alone realize each pair by the Chinese remainder theorem. Its kernel is the stated lattice, proving its index.

Consistency rprime=r modulo 2^n makes the displayed quotient integral for every old kernel element. The constant 2^n h maps to h modulo 2^s, a unit, proving surjectivity. Its zero class is exactly the finer evaluation kernel with the unchanged odd congruence.

For one bit, the listed new rows are in the finer kernel. Express an old lattice element as sum a_i B_i. Membership in the finer kernel says a_p+sum_(i!=p) epsilon_i a_i is even. Substitute the listed rows to express it with integral coefficients. Their independence follows from that of the old basis, so they form the whole finer kernel. The same residual-bit calculation updates an inhomogeneous target.

For the covering statement, express any real coefficient vector as sum t_i C_i and subtract sum round(t_i) C_i. Its remainder has norm at most sum |t_i-round(t_i)| W_b(C_i), hence at most the displayed half-sum. If the starting vector is integral, subtraction preserves integrality and the coset.

A determinant or index gives no such basis-sum estimate by itself. In particular an evaluation kernel at a fixed integer has many short root directions and can retain an expensive final direction. Nor may full kernel corrections be restricted to coefficientwise multiples of the old modulus: (z-r) is already an old evaluation-kernel element when h=1, although its z coefficient is one.

## Verification record

Author-recorded proof; the finite evidence is an internal check and confers no independent tier. No external value theorem is imported.
