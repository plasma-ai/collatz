---
name: theory/models_computation/burst_compression/L12753_native_unit_equation_minor/_proof
title: "Native unit minor proof"
desc: "A tridiagonal native reduction has no opposite pair of unit edges."
tags: []
sources: []
created: 2026-10-30T06:30:00Z
updated: 2026-10-30T06:30:00Z
---

# Native unit minor proof

***

For native prime b=3 or 5, h=b^2, the FULL equation image I(A) is a b-adic
unit. Reorder rows by a=n-i (0<=a<n) and select the even columns k=2c,
0<=c<n. Set H_a=9n-3a (an index, independent of native base). The upper
normalization maximum occurs at k=2a. Relative to this maximum, the exponent
of h in entry (a,c) is

    e_(a,c)=(c-a)(c-a-1)+C_(H_a)-C_(H_a-2(c-a)).

It is zero on the diagonal and positive for |c-a|>1. A right adjacent
entry can be a unit only when epsilon_(H_a-2)=epsilon_(H_a-1)=0. Its
opposite left adjacent entry in row a+1 can be a unit only when
epsilon_(H_a-3)=epsilon_(H_a-2)=1. These conditions conflict. Modulo b the
selected square matrix is therefore tridiagonal, has unit diagonal, and
has no opposite pair of nonzero off-diagonal entries. A tridiagonal
permutation other than the identity contains an adjacent transposition;
every such product vanishes. Its determinant is the product of its unit
diagonal entries modulo b. Consequently b does not divide I(A).
