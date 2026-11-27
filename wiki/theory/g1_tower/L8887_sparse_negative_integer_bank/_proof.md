---
name: theory/g1_tower/L8887_sparse_negative_integer_bank/_proof
title: "Proof: A sparse positive source with dyadic bank minus seven"
desc: "A nonnegative source with growing support gaps and subexponential coefficients preserves a negative integer bank despite a positive finite real value."
tags: []
sources: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:39:35Z
---

# Proof: A sparse positive source with dyadic bank minus seven

***

Set $s_1=3$, $u_1=-27$, $h_j=j+3$, and recursively define

$$c_j=u_j\bmod 2^{h_j},\quad 0\le c_j<2^{h_j},\qquad
s_{j+1}=s_j+h_j,\qquad
u_{j+1}=3^{h_j}(u_j-c_j)/2^{h_j}.$$

All states are integers.
Put $f(x)=1+\sum_{j\ge1}c_jx^{s_j}$. Then
$s_j=(j^2+5j)/2$ and direct induction gives, for $q=2/3$,

$$-7=1+\sum_{i<j}c_iq^{s_i}+q^{s_j}u_j.$$

The last term tends to zero dyadically because $u_j\in\mathbb Z$.
The support gaps are at least $h_j\to\infty$, and
$c_j<2^{j+3}=2^{O(\sqrt{s_j})}$. There must be infinitely many nonzero
$c_j$: otherwise the identity would express $-7$ as a finite sum of
nonnegative rational numbers. The same coefficient bound proves ordinary
absolute convergence at $q$, with sum at least one.

Its weighted finite sums are bounded, so if this source satisfied the
cofinal relation hypothesis, [[theory/g1_tower/L8884_paid_short_relation_consumer/_index|L8884]] would rule out its actual
dyadic bank $-7$. Therefore the listed generic source properties alone
cannot imply that hypothesis.

## Verification record

Author-recorded proof. Finite author checks supplement the derivation;
no independent verification or external value theorem is asserted.
