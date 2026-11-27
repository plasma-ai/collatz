---
name: theory/models_computation/burst_compression/L11433_complete_scalar_gluing/_proof
title: Proof of L11433
desc: The complete argument, its exact finite inputs where needed, and its scope.
tags: []
sources: []
created: '2026-10-29T11:17:03Z'
updated: '2026-10-29T11:17:03Z'
---

# Proof of L11433

***

Put $\Lambda=\ker A(q)\cap\mathbb Z^m$ and denote the degree-$L$
image in the statement by $J_L$. Fix $r\in\Lambda$. For a selected pivot
$B_i$, put $D_i=\det A_{B_i}$ and write $F_i$ for the complementary columns.
Define

$$T_i(r)_{F_i}=(D_i/f_i)r_{F_i},\qquad
T_i(r)_{B_i}=-(\operatorname{adj}(A_{B_i})A_{F_i}/f_i)r_{F_i}.$$

Each entry of the matrix quotient is a signed one-column replacement
minor divided by $f_i$. Thus $T_i(r)$ is integral polynomial of degree at
most $L_i$. The adjugate identity gives $AT_i(r)=0$.
The same identity and $A(q)r=0$ give

$$s^{L_i}T_i(r)(q)=d_i r.$$

This computation also works for a pivot whose determinant vanishes at $q$;
the nonzero common factor at $q$ is the required division condition. At
least one $d_i$ must be nonzero, as assumed. All $d_i$ are integers because
the polynomial quotients have degree at most $L_i$.

Choose integer Bezout coefficients $b_i$ with $\sum_i b_i d_i=g$. Put
$\ell(Y)=1-Y$ for $s=9$ and $\ell(Y)=1-3Y$ for $s=25$; then
$s\ell(q)=1$. Consequently

$$T(r)=\sum_i b_i\ell(Y)^{L-L_i}T_i(r),\qquad
s^L T(r)(q)=g r.$$

This proves the inclusion. The reverse inclusion $J_L\subseteq\Lambda$
is automatic, proving equality when $g=1$. For odd $g$, reduction modulo
two preserves each coordinate character. No primitive division of an
evaluated vector has been used.

The construction retains polynomial coefficient cost as well as actual
image cost. For a monomial matrix $A_{ik}=Y^{U_{ik}}$, and
$f_i=Y^{v_i}(1+Y)^{a_i}$, let $H(r)=\max_k|r_k|$. Every determinant
coefficient is bounded by $n!$. Dividing out the monomial changes no
coefficient height. The coefficients of $(1+Y)^{-a_i}$ have cumulative
absolute sum $\binom{L_i+a_i}{a_i}$ through degree $L_i$; for $a_i=0$
this factor is one. Therefore

$$H(T)\le(m-n)n!H(r)\sum_i |b_i|
\binom{L_i+a_i}{a_i}\,b_s^{L-L_i},\qquad b_9=2,\ b_{25}=4.$$

For other divided factors their quotient costs must be certified separately.
The exact evaluated height is $gH(r)$, even if the displayed coefficient
bound is large. Using this exact identity is justified cancellation inside
an integral polynomial preimage, not removal of an unpriced scalar.

The argument is sign-independent and also holds at $8/25$. It supplies no
ordinary-source exclusion until a separate simultaneous height estimate and
source consumer are proved.
