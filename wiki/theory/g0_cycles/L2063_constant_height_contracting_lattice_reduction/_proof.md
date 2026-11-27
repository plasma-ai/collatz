---
name: theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_proof
desc: "Proof of L2063: A finite contracting difference component gives a finite ordinary-source lattice problem, including both signs of reversal output."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_proof

***

## The coupled coordinate

Write $U=X-BY$, $S=X+BY$, $\sigma=S/h$, and use $F$ for the new coordinate,
so it cannot be confused with a power-of-two block denominator. At a letter
of normalized exponent $e$,

$$\sigma'=(3\sigma+d)/2^e.$$

The normal difference rule is $U'=(3U-dc)/2^e$; at a reversal it changes
sign. Thus

$$F=c\sigma+U=\frac{2B(X-Y)}h,\qquad
F'=\frac3{2^e}F+\begin{cases}0&\text{normal},\\2U'&\text{reversal}.\end{cases}\tag{1}$$

These are the literal pair transitions: a normal edge divides both
$3X+d$ and $3Y+d$ by $2^e$; a reversal sends them to
$Y'=(3X+d)/2^{e+H}$ and $X'=(3Y+d)/2^{e-H}$.
The cone in the statement makes $F>0$. The formula retains a negative
additive term when the reversal output is negative.

For a block of $n$ letters with total $A_i$ and its only reversal last,
normal edges add zero, giving

$$F_{i+1}=\beta_iF_i+2U_{i+1},\qquad \beta_i=3^n/2^{A_i}.\tag{2}$$

At the actual integer vertex $u$, the allowed values are

$$F=\frac{2B}h(cY+u),\qquad Y\in\{1,3,5,\ldots\},\tag{3}$$

with lattice spacing $4Bc/h$. Replacing this lattice by positive real
values would discard the arithmetic needed by the conclusion.

## Uniform bound on every closed walk

Put $Z=F/w(U)$. On any edge $u\to v$, (1) and the weight hypothesis give
$Z'\le bZ+A$, since $Z>0$. Take a largest value $Z_*$ on a finite closed
source walk, and apply this inequality on its incoming edge. Then
$Z_*\le bZ_*+A$, hence $Z_*\le A/(1-b)$. This proves the claimed bound
at every visited vertex. If $A=0$ there is no positive closed source.

Each vertex has only finitely many lattice values (3) below its bound.
For each candidate pair check the valuations of $3X+d$ and $3Y+d$ and
the displayed literal transitions. Keep a transition only when its target
is also a candidate. Every closed source satisfies both endpoint bounds,
so none is lost. The resulting finite graph therefore includes every
closed source in the given component, independently of period and winding
count. It can retain cycles; the bound is a reduction, not an exclusion.

## When the weights exist

Multiplying the edge inequalities around a cycle of length $r$ gives its
gain product at most $b^r<1$. Conversely, suppose every directed cycle
contracts. Choose a rational $b<1$ greater than the geometric mean gain of
every simple directed cycle. There are finitely many such cycles; for an
acyclic graph any rational $b\in(0,1)$ works. Divide each edge gain by $b$.
Every closed walk now has product below one, by decomposition into simple
cycles. Define $w(v)$ as the maximum product along a directed path ending
at $v$, allowing any starting vertex with weight one and the empty path.
Deleting a repeated cycle increases this product. Thus the maximum is
attained on one of finitely many simple paths and is a positive rational.
Appending $u\to v$ to a maximizing path for $u$ shows
$w(v)\ge(3/2^e)w(u)/b$, as required.

## One return vertex

The same maximum argument applies directly to any finite cyclic sequence
$F_{i+1}=\beta_iF_i+2u$ with $u>0$ and $0<\beta_i\le b<1$, even when
the allowed family of blocks is infinite. It gives

$$2u<F_i\le\frac{2u}{1-b}.\tag{4}$$

There are finitely many ordinary lattice values in this interval. If its
width is below $4Bc/h$, there is at most one, so closure forces a constant
$F_i$ and a constant $\beta_i$. For a family
$\beta_m=\beta_0\alpha^m$ with $0<\alpha,\beta_0<1$, the positive
quantity $F_{i+1}-2u$ has denominator dividing $h$ and is at least $1/h$.
Thus $\beta_0\alpha^mF_{\max}\ge1/h$ bounds every allowed $m$. This
turns that infinite block family into a finite transition problem too.

The proof uses ordinary integer values only at (3) and the denominator
gap. It imposes no new inverse-conductor congruence. It also does not
establish finite reachability or gain contraction for a general height.


**Verification record.** Author-recorded argument and exact author checks; no independent review.
