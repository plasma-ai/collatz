---
name: theory/models_computation/growing_burst_arithmetic/L8193_binary_toeplitz_height_obstruction/_proof
title: "Proof of L8193"
desc: "The expanding conjugate and two contracting conjugates give an integral-norm height lower bound."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T08:30:00Z
---

# Proof of L8193

The ones in row h of T are exactly at h,h+2,h+3. Thus its first t+3
columns impose

    a_h+a_(h+2)+a_(h+3)=0,       0<=h<t,

and its remaining columns are zero. The first three coordinates determine
the recurrence component; if they vanish, the entire component vanishes.

Let p(x)=x^3+x^2+1. Neither possible rational root, 1 or -1, is a root,
so p is irreducible over Q. Its critical points are -2/3 and 0, at both
of which p is positive. It therefore has one real root alpha. Direct
substitution at -7/5 and -3/2 gives

    7/5<|alpha|<3/2.

The other roots beta and conjugate beta have modulus |alpha|^(-1/2)<1,
since the product of the roots is -1.

For s_j=(a_j,a_(j+1),a_(j+2)) and any root r define

    L_r(s_j)=r a_j+a_(j+1)-r^2 a_(j+2).

The recurrence and r^3+r^2+1=0 give L_r(s_(j+1))=r L_r(s_j).
When the component is nonzero, L_alpha(s_0) is a nonzero algebraic
integer: a nonzero polynomial of degree at most two cannot vanish at
alpha. Its norm is a nonzero ordinary integer.

Estimate the real embedding using s_t and the other two embeddings using
s_0. All these coordinates have absolute value at most H. Hence

    1 <= |Norm L_alpha(s_0)|
      <= (1+|alpha|+|alpha|^2)(1+|beta|+|beta|^2)^2 H^3 |alpha|^(-t)
      < 43 H^3 (7/5)^(-t).

The last constant is valid because its first factor is less than
1+3/2+9/4=19/4 and each of the other factors is less than 3; their
product is less than 171/4<43. This proves the claimed strict bound.

The recurrence component has rational dimension three. Any integral
family spanning the full real kernel must contain a vector with nonzero
component there. Its height exceeds 43^(-1/3)(7/5)^(t/3), which is
exponential in N=5(t+1). No polynomial uniform height bound can hold for
such spanning families.

This argument does not bound the shortest nonzero vector of the full
kernel: its zero columns give unit coordinate vectors. It also makes no
claim that these finite words occur cofinally on one positive integer
orbit. Those distinctions are needed in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/digit_series/separation|useful-direction repair]].
