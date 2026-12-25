---
name: theory/models_computation/tao_power_rate/L14564_linear_independence_of_late_parities/_proof
desc: |
  A prefix exposing a singleton reduces any relation on one
  date to two remaining maps. Their relative affine map has
  an iterate reversing the observed parity. Taking the
  difference at the last date separates the dates.
tags: []
sources: []
created: 2026-12-24T09:48:43Z
updated: 2026-12-24T09:48:43Z
---

# theory/models_computation/tao_power_rate/L14564_linear_independence_of_late_parities/_proof

***

For [[theory/models_computation/tao_power_rate/L14564_linear_independence_of_late_parities/_index|L14564]]
we use the singleton property of
[[theory/models_computation/tao_power_rate/L14563_a_measure_of_splits_on_the_affine_group/_index|L14563]] and a calculation on binary residues.

For every $x\in\mathbb Z[1/3]$, the value $e_l(x)$ depends only
on $x$ modulo $2^{l+1}$ and flips under translation by $2^l$.
Indeed each step divides a difference of same-parity inputs
by two or multiplies it by $3/2$. Every starting map permutes
residues and sends a difference of valuation $l$ to another
difference of valuation $l$. In particular every parity function
in the statement is nonconstant.

## Two remaining maps

For distinct $\beta,\beta'$ in the group set
$R=\beta'\circ\beta^{-1}$, $P=R\circ R$. If $e_l\circ\beta$
and $e_l\circ\beta'$ agree everywhere or are complementary,
then $e_l$ is invariant under $P$ modulo $2^{l+1}$. The positive
integers cover every residue class there. The slope of $P$
is a square of an odd unit, so is one modulo four. Moreover
$P$ is not the identity. An increasing affine map with square
the identity is itself the identity.

Choose $x\in\{0,1\}$ with $P(x)\ne x$. Write
$v=\nu_2(P(x)-x)$. For slope $a$ we have
$P^2(x)-x=(1+a)(P(x)-x)$ with $\nu_2(1+a)=1$. Squaring
preserves the slope condition. For $l\ge v$ the iterate
$P^{2^{l-v}}$ therefore takes $x$ to $x+2^l$ modulo
$2^{l+1}$. This rules out invariance.

## One date and many dates

First take real constant coefficients and exact equality.
Fix any sublist with at least two members and take a prefix
of length $m$ isolating one of them by L14563. The remaining
maps on the higher bits then consist of two distinct maps.
In a relation at date $j$ with precisely that sublist of
nonzero coefficients, restriction to the prefix leaves a
linear combination of their parities at date $j-m$ and a
constant. The coefficient on the isolated map is nonzero.
The higher bits can still take every residue. Since both
parities take both values, they must be equal or complementary.
For $j\ge m+v$ this is impossible. There are only finitely many
sublists and a relation involving just one map is impossible
by nonconstancy. Choose the maximum of these thresholds and zero.

In a finite relation involving several dates, translate by
$2^j$ for the latest date $j$ and subtract. The parities at
$j$ flip and those at every earlier date remain unchanged.
This produces a relation involving a constant and only the
latest date, contradicting the one-date conclusion.

Finally clear denominators in a putative rational function
relation holding outside a set of density zero. For latest
date $j$ all the parity functions in this finite relation
are constant on each residue class modulo $2^{j+1}$. After
discarding the exceptions and any poles, infinitely many
arguments remain in each class. Hence each resulting polynomial
vanishes identically. Compare coefficients of each power of
$n$ across all classes and apply the independence for constant
coefficients just proved.
