---
name: theory/models_computation/L9686_compressed_native_carry_prefix/_proof
title: "Proof of L9686"
desc: "Induction on the synchronized prefix, its complete production maximum, and the exact next exponent."
tags: []
sources: []
created: 2026-10-28T02:58:53Z
updated: 2026-10-28T02:58:53Z
---

# Proof of L9686

***

Let $J=\lfloor(L-1)/2\rfloor$. For $j<J$ the claimed source phase
has

$$
3x_j+1=2\bigl(3^{j+1}2^{L-j}t-1\bigr),
$$

whose parenthesis is odd. The target phase has

$$
3y_j+1=4\bigl(3^{j+1}2^{L-2j-2}t+1\bigr).
$$

Here $L-2j-2\geq1$, so the parenthesis is odd as well. These are the
exact native valuations one and two, and induction proves the formulas
through $j=J$. Substitution gives
$y_j=(x_j+2^{j+1}+1)/2^{j+1}$. Every label is a positive odd integer
and every target label exceeds one.

The target sequence is decreasing over these steps, since $y_j>1$ and
$y_{j+1}=(3y_j+1)/4<y_j$. Its largest unhalved production is therefore

$$
3y_0+1=3\cdot2^Lt+4
<3\cdot2^{L+1}t-2=3x_0+1.
$$

All the halvings and the final target endpoint are below a target production,
so this is a whole-prefix bound.

If $L=2h+1$, then $J=h$ and $y_J=2\cdot3^h t+1$; hence
$3y_J+1=2(3^{h+1}t+2)$ has exact valuation one. If $L=2h$, then
$J=h-1$ and $y_J=4\cdot3^{h-1}t+1$; hence
$3y_J+1=4(3^h t+1)$ has the stated valuation.

For the surrounding construction, a synchronized relation
$y=(x+d)/2^w$ updates under source and target exponents $a,b$ to

$$
w'=w+b-a,\qquad d'=\frac{3d+2^w-1}{2^a}.
$$

This follows by substituting the two native equations. The proved prefix
has $w_j=j+1$ and $d_j=2^{j+1}+1$. The update is an affine identity;
it does not assert that arbitrary states give positive integer paths or
cyclic returns. Those are additional obligations.
