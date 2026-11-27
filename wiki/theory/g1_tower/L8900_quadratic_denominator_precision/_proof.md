---
name: theory/g1_tower/L8900_quadratic_denominator_precision/_proof
title: "Proof: Quadratic root denominators and dyadic clustering"
desc: "The nonzero integral discriminant bounds simultaneous dyadic root proximity only after every algebraic root denominator and the complex root separation are paid."
tags: []
sources: []
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:15:00Z
---

# Proof: Quadratic root denominators and dyadic clustering

***

Both scaled roots are algebraic integers if and only if

$$
 {Ab\over a}\in\mathbb Z,\qquad {A^2c\over a}\in\mathbb Z.
$$

Sufficiency follows from their monic quadratic polynomial. Necessity
follows because their rational sum and product must be algebraic
integers and therefore ordinary integers. Taking prime valuations
proves the formula for the least $A$.

The scaled monic polynomial has nonzero integer discriminant

$$
 D_A={A^2\Delta\over a^2}.
$$

Dyadic clustering gives $v_2(\alpha_1-\alpha_2)\ge K$, hence
$v_2(D_A)\ge2v_2(A)+2K$. In the complex embedding,
$|D_A|=A^2|\alpha_1-\alpha_2|_{\mathbb C}^2$.
The size of a nonzero integer dominates its dyadic divisor, so

$$
 2^{2v_2(A)+2K}\le |D_A|
             =A^2|\alpha_1-\alpha_2|_{\mathbb C}^2.
$$

Taking square roots and removing the dyadic part of $A$ proves the
claim. When $\Delta=0$ this integer is zero and the argument gives
no inequality. Such images must remain in a specialization calculation.

The same reasoning gives a useful higher-degree comparison. If a
squarefree degree-$d$ polynomial has a common root denominator $A$,
all its dyadic roots are $K$-close to one value, and all its complex
roots have modulus at most $R$, its scaled monic discriminant gives
$2^K\le2A_{\rm odd}R$. This comparison also requires every conjugate
and a nonzero discriminant, not just one accurate branch.


## Verification record

Author-recorded argument. No external value theorem, independent review, or
whole-target proof is asserted. Finite exact evidence supplements the proof.
