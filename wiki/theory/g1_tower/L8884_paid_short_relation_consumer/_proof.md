---
name: theory/g1_tower/L8884_paid_short_relation_consumer/_proof
title: "Proof: Paid short relations exclude negative integer banks"
desc: "A finite positive-sign guard converts a cofinal integer contact relation with a paid nonzero constant into an original-bank contradiction."
tags: []
sources: []
created: 2026-10-28T02:39:35Z
updated: 2026-10-28T02:39:35Z
---

# Proof: Paid short relations exclude negative integer banks

***

Write $c=A_0>0$, $J=\lfloor\theta L\rfloor$ and
$N=\lfloor\rho L\rfloor$. Finite convolution gives

$$A(q)\ge c(1-E),\qquad
 B(q)=cF_L+\sum_{j=1}^L A_jq^jF_{L-j}\ge c(1-E)F_L.$$

Here $0\le F_{L-j}\le F_L$, so the sign proof uses finite sums only.
The triangle inequality in the complete convolution gives

$$W=3^L\sum_{i=0}^L(|A_i|+|B_i|)q^i
 \le c(1+E)3^L(1+F_L). \tag{1}$$

For the cofinal hypothesis, $c\ge1$ and the missing low coefficients imply

$$E\le(L-J)2^{\sigma L}q^{J+1}/c=o(1).$$

Also $c\le2^{\sigma L}$, so (1) yields
$\log_2W\le(\log_23+\sigma)L+o(L)$. The two strict inequalities on
$\sigma$ respectively supply the decay of $E$ and a positive linear
surplus $N+1-\log_2W$.

Let $a=3^LA(q)$ and $b=3^LB(q)$. These are positive integers for large
$L$. If the original dyadic bank were $\eta=f(q)=-x_0$ for one positive
integer $x_0$, then $a\eta-b=-ax_0-b$ would be a nonzero ordinary
integer. Integer coefficients make the formal contact residual converge
in $\mathbb Z_2$, with valuation at least $N+1$. Since $3^L$ is odd,

$$2^{N+1}\le|a\eta-b|\le\max(1,x_0)W.$$

This contradicts the unbounded surplus. A finite row alone only excludes
banks within its corresponding finite height range. Denominator clearing
must occur before the height bound on $A$, including its constant, is
claimed.

## Verification record

Author-recorded proof. Finite author checks supplement the derivation;
no independent verification or external value theorem is asserted.
