---
name: theory/g1_tower/L8890_cofinal_contact_normality/_proof
title: "Proof: Cofinal normality of a nonrational contact module"
desc: "A two-vector discrepancy construction gives cofinally full evaluation rank, without a height or waiting-time estimate."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# Proof: Cofinal normality of a nonrational contact module

***

Give a vector $(A,B)$ the degree $\max(\deg A,\deg B)$. A basis is
reduced when its two leading coefficient vectors are independent over
$K$. Such a basis has predictable degree: a polynomial combination has
degree equal to the maximum of the degrees of its nonzero summands.

Start $M_{-1}=K[X]^2$ with $(1,0),(0,1)$. Suppose a reduced basis
$e_i=(A_i,B_i)$ of $M_{n-1}$ has determinant $cX^n$, $c\ne0$.
Let $d_i=[A_if-B_i]_n$. At least one $d_i$ is nonzero: otherwise
both residuals would be divisible by $X^{n+1}$, and subtracting the
two products with $A_i$ would make their determinant divisible by
$X^{n+1}$ as well.

Choose a nonzero-discrepancy pivot $p$ of least degree and let $o$ be
the other index. Replace the basis by

$$
 e'_o=e_o-(d_o/d_p)e_p,\qquad e'_p=Xe_p.
$$

These vectors generate $M_n$. Indeed in a combination $u e_p+v e_o$
the extra contact equation is $u(0)d_p+v(0)d_o=0$, so after the
subtraction its pivot coefficient is divisible by $X$. The determinant
is multiplied by $X$.

The basis remains reduced. If the pivot has smaller degree, the
subtraction preserves the other leading vector. If it has larger
degree, $d_o=0$ by minimality, so there is no subtraction. At equal
degrees the subtraction is an invertible elementary operation on the
leading vectors. Multiplication of the pivot by $X$ leaves its leading
vector unchanged. Thus one reduced degree increases by one, and

$$
 \mu_1(n)+\mu_2(n)=n+1.
$$

At an unbalanced stage, consider the smaller vector $e$. Its residual
is not identically zero: a nonzero vector with $Af=B$ would make $f$
rational (and $A=0$ would force $B=0$). Until the first nonzero
coefficient of this residual is reached, $e$ stays fixed and the larger
vector is the pivot. At that first coefficient the smaller vector is
the pivot. Multiplication by $X$ shifts its nonzero discrepancy to the
next equation, so it remains the pivot at every subsequent step until
the degrees meet. The larger degree is fixed during that interval.

The degrees therefore reach equality after every unbalanced stage.
After an equal stage one step is unbalanced, so there are unbounded
$m$ with $\mu_1(2m-1)=\mu_2(2m-1)=m$.

Set $L=\lceil(2m-1)/\rho\rceil$. Since $1<\rho<2$,
$N=\lfloor\rho L\rfloor$ is $2m-1$ or $2m$, and its larger
reduced degree is at most $m+1$. For large $m$, $L\ge m+1$.
Both generators fit the degree bound. Their determinant at $q\ne0$
is $cq^{N+1}\ne0$, proving surjectivity of evaluation.

This construction gives neither bounded gaps between its normal
scales nor any bound on the ordinary coefficient sizes of the basis.
The complete-word application and the finite-rank pitfall are explained
on the [[research/spine_potential/g1_tower_kill_l527/branching_specialization/contact_normality|contact-normality page]].

## Verification record

Author-recorded proof. Finite arithmetic checks supplement the stated
derivation; no independent verification or external value theorem is
asserted.
