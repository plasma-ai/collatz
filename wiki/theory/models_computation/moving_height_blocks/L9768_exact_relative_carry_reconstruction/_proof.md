---
name: theory/models_computation/moving_height_blocks/L9768_exact_relative_carry_reconstruction/_proof
desc: |
  Recovering count, carry, endpoint and native valuations from an exact relative carry.
tags: []
sources: []
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:30:00Z
---

# theory/models_computation/moving_height_blocks/L9768_exact_relative_carry_reconstruction/_proof

***

The native carry is

\[
C=\sum_{i=0}^{T-1}3^{T-1-i}2^{A_i},\qquad A_0=0.
\]

Its residue modulo 3 is 2^(A_(T-1)), so gcd(C,3)=1. The reduced
denominator of the known rational xR=C/3^T is therefore exactly 3^T.
It recovers T and C. Because the endpoint is odd,

\[
A=v_2(3^T x+C),\qquad n=(3^T x+C)/2^A.
\]

The carry parser recovers the first T-1 valuations; subtracting their
sum from A gives the last one. The initial state is distinguished by
R=0. Thus no two different native prefixes of x have the same exact R.

For a block from z with a=h+1+e valuations, t odd edges and
phi=log2(z)-h, the exact rewritten coefficient is

\[
P_{\rm new}=\frac{3^t2^{\phi-1-e}}{x(1+R)}.
\]

Equivalently P_new*2^a*x*(1+R)=3^t*z. This identity is a
substitution in the affine transfer. It neither prevents exact panels
from composing nor proves that every numerical potential must fail.
Any loss of history must be established for the particular quantization,
interval or representative-substitution rule being proposed.

For the native controls the analogous carry's last term is c*2^A
modulo the odd multiplier, again coprime to it for c=1 or -1.
The denominator argument therefore persists. It supplies no convergence
distinction by itself.
