---
name: theory/g2_divergence/L8774_lossless_odd_spine_graph/_proof
title: "Lossless odd-spine quotient and finite inverse contours: argument"
desc: "Author-recorded argument, with exact hypotheses and controls."
tags: []
sources: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:20:09Z
---

# Lossless odd-spine quotient and finite inverse contours: argument

***

Every $p_h$ is a positive integer, $p_h$ is odd for $h<D$, and
$T(p_h)=p_{h+1}$ there. The last point $p_D$ is even. Every positive integer
belongs to exactly one such spine, by its factorization $x+1=2^a3^bU$.
The canonical point $p_0$ has ordinary order $(u,d)=(U,D)$; this is the
normalization also used in L4547.

An even predecessor of $p_h$ is uniquely $2p_h$. Its center is
$R_h=2p_h+1$, an odd positive integer. Write $R_h=3^{b_h}V_h$. Its canonical
representative $z_h=2^{b_h}V_h-1$ is positive and obeys

$$T^{b_h+1}(z_h)=p_h,$$

with literal word $1^{b_h}0$. These are exactly the $D+1$ incoming even
ports. Their children are distinct: equal child spines would have the same
last even point, hence the same $p_h$. For $h\geq1$, $R_h\equiv-1\pmod3$,
so $b_h=0$. The forward even edge from the last point goes to
$(3^DU-1)/2$, giving the stated $P$. Every ordinary odd edge stays in its
spine and every even edge has appeared. Thus this is a lossless graph
quotient. A positive grand orbit is a connected component of the underlying
undirected graph. Inverse paths retain all partial odd normalizations and
all even gap lengths, by retaining the ports and repeating one-even edges.

For the depth bound use induction. The starting depth is at most $H$.
A non-top port has new depth zero. At the top port, if $D\leq H$ and
$U\leq K$,

$$3^{b_0}\leq2^{D+1}U-1<3^{H+1},$$

so $b_0\leq H$. Only finitely many integer pairs with $U\leq K,D\leq H$
are possible. Such an $H$ exists since $(3/2)^{H+1}$ tends to infinity.
This bounds paths confined to the contour, not the excursion needed to find
a cheaper source.

## Keeping the original clock

Suppose a current representative $z$ satisfies $T^A z=T^B n$, and a new
representative satisfies $T^a z'=T^b z$. Then

$$A'=a+\max(A-b,0),\qquad B'=B+\max(b-A,0)$$

gives $T^{A'}z'=T^{B'}n$. This is obtained by advancing the shorter of the
two clocks on $z$ to the longer. It applies to both inverse and forward
quotient edges, so a path never silently replaces its original source.

## A branch that must be retained

For $n=723$, the point $Tn=1085$ normalizes maximally back to 723. Exploring
only predecessors of this representative stays in pure doublings, since it
is divisible by three. Yet the port path

$$(181,2)\to(2171,0)\to(1447,1)\to(8681,0)\to(643,3)\to(127,4)$$

gives $m=2031$ and $T^{12}m=Tn$ along $111101110000$, with cheaper original
odd part 127. Normalization with discarded ports is therefore not lossless.

## Controls

For $3x-1$, center at $x-1$, separate its zero-centered fixed point 1, and
replace the final $-1$ in $R_h$ by $+1$. Its positive $5,7,10$ cycle is one
spine with a self-loop. For $5x+1$, center at $3x+1$, replace three by five,
and keep the required center congruence modulo three. The analogous port
identities hold and are checked on ordinary points. These graph identities
do not rule out cycles or divergence in either control.
