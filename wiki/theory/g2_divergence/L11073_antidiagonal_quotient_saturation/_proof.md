---
name: theory/g2_divergence/L11073_antidiagonal_quotient_saturation/_proof
title: "Primitive saturation split between the source image and its kernel \u2014 proof"
desc: "Complete author argument with its hypotheses, contents and scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Primitive saturation split between the source image and its kernel — proof

***

This establishes [[theory/g2_divergence/L11073_antidiagonal_quotient_saturation/_index|L11073 the stated result]] (author standing).


## Rank-two image and its missing lift cost

The evaluation-kernel calculation in L11071 also covers $K=0$ here.
Indeed $q=0$ implies $B=(aX-b)C$ over $\mathbb Z[X]$, since
$\gcd(a,b)=1$. Put $T_j=\sum_i\gamma_i e_{j-i}$ for
$C=\sum\gamma_iX^i$. Contact gives
$aT_{h+j-1}=bT_{h+j}$ for $1\leq j\leq K$, hence
$b^K\mid T_h$ (vacuously for $K=0$). The actual state recurrence
gives $S_{h+1}(B)=-MT_h$, so $u=-Mt$ with
$t=T_h/b^K\in\mathbb Z$. This argument needs no restriction $K<h$.
Thus the vertical image of $\Lambda\cap\ker q$ is
$(0,Mt_0\mathbb Z)$. Projection onto the first coordinate has image
$g_q\mathbb Z$. A lift of $g_q$ and a vertical generator form a basis,
so $[\mathbb Z^2:I]=Mt_0g_q$. Rank zero and rank one images have no
finite index in $\mathbb Z^2$ and are excluded from this formula.

Let $Z_2=\Lambda\cap\ker q\cap\ker S$. The actual price of a point
$(q,u)\in I$ is

$$
\frac{\xi a|q|}{b^\ell}
+\frac{c}{a^K}\min_{B\text{ in its }Z_2\text{ coset}}Q(B).
$$

The minimum exists, since $Q$ is a norm on integer coefficient vectors.
Neither the rank nor the image index bounds this minimum. Writing
$A=(BF)_{\leq h}$, expansion of the finite state recurrence gives

$$
b^{h+1}S_{h+1}=ay_0q+Ma^hA(b/a),\qquad
b^\ell u=ay_0q+Ma^hA(b/a).
$$

To see the first equality, substitute each
$y_n=r^ny_0+(M/b)\sum_{j<n}r^{n-1-j}e_j$ into $S_{h+1}$;
the remaining finite convolution is exactly $A$. The second equality
uses $\ell=h+K+1$. Since $M$ is odd, this gives the necessary congruence
$u\equiv ay_0b^{-\ell}q\pmod M$. It also does not pay the lift.

## A genuine pair and all its shifts

Put $F(X)=\sum e_jX^j$ and let $A_i$ be the truncation of $B_iF$ at
the degree bound of $B_i$. Suppose the pairs have bounds $h,h+1$
and contact at least $2h+1$. Degree and contact imply

$$
A_1B_2-A_2B_1=\kappa X^{2h+1}.
$$

Assume $\kappa\ne0$. The module of pairs $(A,B)$ with
$BF-A\equiv0\pmod {X^{2h+1}}$ has the standard basis
$(X^{2h+1},0),(F\bmod X^{2h+1},1)$ over $\mathbb Q[X]$.
The displayed determinant says the new pairs are also a basis: the
transition matrix has nonzero constant determinant. Cramer's rule bounds
the multipliers at degree $h+m$ by $m,m-1$, respectively. Consequently
their shifts form a rational basis of dimension $2m+1$ for
$\Lambda_m$, whose contact length remains $2h+1$ and $K=h-m$.

Set $q_1=a^hB_1(b/a)$, $u_1=S_{h+1}(B_1)/b^h$ and
$q_2=a^{h+1}B_2(b/a)$, $u_2=S_{h+2}(B_2)/b^{h-1}$.
Substituting the original-source evaluation identity into the polynomial
determinant gives $q_1u_2-q_2u_1=-M\kappa$; the $y_0$ terms cancel.
Let $T_m$ be the integer span of $X^jB_1$ for $0\leq j\leq m$
and $X^jB_2$ for $0\leq j<m$. At their common contact, the first
family's images are $a^{m-j}b^j(q_1,u_1)$ and the second family's
images are $a^{m-1-j}b^j(q_2,u_2)$. Their scalar gcds are one.
Thus $I(T_m)=\mathbb Z(q_1,u_1)+\mathbb Z(q_2,u_2)$ and
$[\mathbb Z^2:I(T_m)]=M|\kappa|$.

Projection from the finite group $\Lambda_m/T_m$ onto its image
quotient has kernel $Z_{2,m}/(Z_{2,m}\cap T_m)$. Therefore

$$
[\Lambda_m:T_m]
=\frac{|\kappa|}{t_{0,m}g_{q,m}}
[Z_{2,m}:Z_{2,m}\cap T_m].
$$

Since $\Lambda_m$ is saturated, its full bank index is exactly the gcd
of every maximal minor of the bank. No principal-minor or partial-content
substitute is used. The quotient factor is an integer at most $|\kappa|$;
later content can lie wholly in the double-zero kernel.

The condition $\kappa\ne0$ is essential. For the actual complete-digit
source $2y_{n+1}=3y_n+e_n$, $y_0=1$, take $h=1$,
$(A_1,B_1)=(X,X)$ and $(A_2,B_2)=(X^2,X^2)$.
The first digits are $10110$ and both contacts hold, but $\kappa=0$;
the purported three-vector bank has rank two. This refutes arbitrary
pair selection, not the genuine-pair construction.
