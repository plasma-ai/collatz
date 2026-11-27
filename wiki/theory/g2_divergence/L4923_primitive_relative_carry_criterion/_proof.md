---
name: theory/g2_divergence/L4923_primitive_relative_carry_criterion/_proof
title: "Proof of L4923"
desc: "At actual integer cuts the reduced slope fixes the full affine denominator; on unit-gap input returns a bounded relative carry is exactly a summable source-deposit budget."
tags: []
sources: []
created: 2026-10-28T18:20:16Z
updated: 2026-10-28T21:00:46Z
---

# Proof of L4923

***

## Primitive affine state

At an actual integer pair, $b=Y-aX=(NY-AX)/N$. Thus the denominator
of $b$ divides $N$. Since the reduced denominator of $a$ is exactly $N$,
the least joint denominator is exactly $N$, and

$$
(A,B,N)=(A,NY-AX,N),\qquad \gcd(A,N)=\gcd(A,B,N)=1.
$$

This removes denominators introduced by representing $b=c-aq$ using two
separate rational centres. It does not supply integrality for an offered
state: the two coordinates must already be actual ordinary integers.
For example, if $a_0=292/3^{11}$ and synchronous transport has input and
output odd counts $O_x\ge O_y$, the reduced denominator is
$3^{11+O_x-O_y}$, irrespective of separate dyadic centre denominators.

For literal input and output bits $i,o\in\{0,1\}$,

$$
X'=\frac{3^iX+1-i}{2},\quad
Y'=\frac{3^oY+1-o}{2},\quad a'=a3^{o-i}.
$$

Substitution gives

$$
b'=\frac{3^o b+1-o-a'(1-i)}2.
$$

If $a'=A/N'$ with $A$ unchanged, multiplication by $N'=N3^{i-o}$
gives the stated integer carry update. A power of three that crosses from
denominator to numerator requires reducing the full state, not retaining
an artificial denominator. Both actual parities and original row guards
remain part of the state.

## Input and source completions

The input return map is

$$
R_d(X)=g_dX+\frac12,\qquad g_d=\frac{3^d}{2^{d+1}}\ge\frac98.
$$

With $P_0=Q_0=1$ and $P_j=\prod_{i<j}g_{d_i}$,

$$
\frac{X_j}{P_j}=X_0+\sum_{k=1}^j\frac1{2P_k},\qquad
X_0\le\frac{X_j}{P_j}<X_0+4.
$$

The geometric upper bound uses
$\frac12\sum_{k\ge1}(8/9)^k=4$.
Transported affine slopes obey $a_j=a_0Q_j/P_j$, including unequal
source and input clocks. The actual identity is therefore

$$
\frac{Y_j}{Q_j}
 =a_0\frac{X_j}{P_j}(1+\rho_j),\qquad
\rho_j=\frac{b_j}{a_jX_j}>-1.
$$

For each literal positive source word, its map is $G_j(Y+A_j)$ with
$A_j\ge0$. Writing $\alpha_j=A_j/Y_j$ gives

$$
\frac{Y_{j+1}/Q_{j+1}}{Y_j/Q_j}=1+\alpha_j.
$$

A bounded product of $1+\alpha_j$, with $\alpha_j\ge0$, is equivalent
to a finite sum of the $\alpha_j$. One direction is $1+x\le e^x$;
for the other, bounded partial products give
$1+\sum_{j<K}\alpha_j\le\prod_{j<K}(1+\alpha_j)$.
The two-sided input completion bound proves the claimed equivalence with
bounded $\rho_j$. The same product inequality yields

$$
\sum_{j<K}\alpha_j
 \le \frac{X_0+4}{X_0}\frac{1+R}{1+\rho_0}-1.
$$

Source completion is nondecreasing. A bound on a cofinal set of cuts
therefore bounds it everywhere and suffices for summability. One cannot
erase earlier deposits when changing the cut at which the bound is read.

## Divergence and the finite bank

If a positive ordinary source does not diverge, some state repeats, and
its future is periodic. A positive cycle must include an even step; an
all-odd word has gain greater than one and cannot fix a positive value.
For the cycle map $Y\mapsto GY+B$ the even step gives $B>0$, so
$G=1-B/Y<1$. Completion is multiplied by $G^{-1}>1$ on each period,
contradicting bounded completion. Hence the bounded carry condition forces
divergence of that same ordinary source.

For a fixed finite original bank, a cofinal selection with a common bound
on its actual source completions has an infinite subsequence using one
original. Its source clocks must tend to infinity; then monotonicity
bounds that original's completion. To conclude H2, a cofinal bound on the
**complete** future D must hold for the same selected original. No part
of the carry identity supplies that independent condition.

Outside the stated unit-gap input continuation, the identity $Y/Q=
 a_0(X/P)(1+\rho)$ remains true but the elementary upper bound on $X/P$
is not available from this argument. No reciprocal theorem for an
unproved divergent source is used.

## Controls and scope

Primitive denominator cancellation and affine completion are generic
bookkeeping. The input inequality uses the literal positive ternary
recurrence $g_dX+1/2$. In the signed native coordinate $z=x-1$, the
positive cycle through 5 has $X=4$ at an $I$ cut, but
$X/(9/8)=32/9<4$; the positive-deposit inequality fails. The 73/81 state's
$I$ commutator is $8/81$ for the signed map in $z=x-1$ and $26/27$
for native $5x+1$ in $z=x+1$, rather than zero. In the latter coordinate
the odd branch is $(5z-2)/2$; using $5z/2$ instead would test $5x+3$.
The alternative native coordinate $z=x+1/3$ gives commutator $200/243$.
All six native control cycles remain admitted.

The criterion is a sharper instrument for the
[[theory/g2_divergence/L4699_relative_source_deposit_budget/_index|relative-deposit consumer]],
not a supply of bounded carry or a weaker keystone. Under the complete
J9-minimum premise that supply, arbitrary-H2 acquisition, and cofinal
full-D coverage remain open.
