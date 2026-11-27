---
name: theory/models_computation/burst_compression/L12750_complete_projection_ideal/_proof
title: "Projection ideal proof"
desc: "The exact sequence identifies every integral completion obstruction."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Projection ideal proof

***

Let A have full row rank n, N columns, and Lambda=ker_Z A of rank r=N-n.
For any coordinate set I let J be its complement. When A_J has rank n,
write I(A)=[Z^n:A Z^N] and I(A_J)=[Z^n:A_J Z^J]. Then

    [Z^I: pi_I(Lambda)] = I(A_J)/I(A).                 (P1)

Proof: the homomorphism Z^I -> (A Z^N)/(A_J Z^J), induced by A_I, is
surjective. Its kernel is pi_I(Lambda), since membership of A_I y in A_J Z^J
is exactly the condition for an integral completion. The order of this
quotient is the displayed index ratio. Hence the I-coordinate of every
exterior product of cardinality(I) vectors from Lambda is divisible by this FULL integer, not merely by a
rational projected determinant.
