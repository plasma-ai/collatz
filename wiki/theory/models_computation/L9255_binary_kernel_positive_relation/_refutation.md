---
name: theory/models_computation/L9255_binary_kernel_positive_relation/_refutation
title: "Nonnegative relations in every binary kernel \u2014 argument"
desc: "An explicit binary word has a strictly positive row-space witness and no nonzero nonnegative kernel vector."
tags: []
sources: []
created: 2026-10-28T18:13:52Z
updated: 2026-10-28T18:13:52Z
---

# Nonnegative relations in every binary kernel — argument

A possible way to avoid small G was to select gamma>=0. That is false for
arbitrary binary words, even without a coefficient bound. At m=7 take

~~~text
eps = 0000001001010111011111,
c = (-29,-4,-3,19,25,12).
~~~

The 16 entries of c^T M are

~~~text
12,25,19,9,21,2,2,27,5,32,12,4,1,3,4,29.
~~~

They are strictly positive. Hence M gamma=0 and gamma>=0 imply gamma=0.
This is a complete Farkas certificate. The word was found by searching for
a strictly increasing linear potential on successive six-bit windows,
with weights (20,49,53,56,37,12).

The signed polynomial gamma(X)=-1+X^3+X^13 is nevertheless in this kernel,
has H=3, and passes 106|G|>H rho^(-7). Thus this repair failure specifically
requires keeping signed relations; it supplies no counterexample to useful
relation selection. Finite positive ordinary realizers exist for this word,
as for every finite code; none is an infinite counterexample.
All checks use only the displayed finite binary word and ordinary integer arithmetic.
The signed repair does not establish a universal signed-selection bound.
