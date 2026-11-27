---
name: theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_proof
title: "The complete birth and boundary-return identity"
desc: "Classify each new source at its first band departure, then close the finite old-boundary graph without dropping mergers or absorption."
created: 2026-10-27T22:27:07Z
updated: 2026-10-27T22:27:07Z
---

# The complete birth and boundary-return identity

For an integer \(A\), let \(e_A(n)\) be the first value at least \(A\)
on the orbit of \(1\le n<A\), and put \(e_A(n)=0\) if no such value
exists. The latter case is decided by a repeated vertex below \(A\).
Every source is resolved after at most \(A-1\) transitions. Define
\(\operatorname{Atom}_A(e)=\{n:e_A(n)=e\}\) for \(e\ne0\), and
\(v_A(e)=|\operatorname{Atom}_A(e)|\).

## Departure from the new band

For \(q=3\), an even \(n\in[A,2A)\) halves below \(A\).
An odd source has first image \((3n+c)/2\ge A\). If that image is
still below \(2A\), an even image halves below \(A\), whereas an odd
image has next value at least \((9A-5)/4\ge2A\). Thus every source
leaves in at most two steps when \(A\ge8\).

The possible low landings at \(u<A\) come from exactly these sources:

\[
 n=2u,\quad 2u\ge A;
 \qquad n=(4u-c)/3,\quad 4u\ge3A+c,\quad u\equiv c\pmod3.
\]

The second expression is an odd positive integer; its first image is
\(2u\in[A,2A)\). Its upper bound \(n<2A\) follows from \(u<A\).
Conversely, every two-step low landing has this form. The two types are
disjoint, giving the stated \(k_A(u)\).

Direct upper exits arise either after one odd step,
\(f=(3n+c)/2\), or after two odd steps,
\(f=(9n+5c)/4\). Each formula is injective in its source, so
\(d_A(f)\le2\). For \(q=5,c=1\), every odd band source exits in one
step and every even source halves below \(A\). Hence only the first low
landing type occurs, and \(d_A(f)\le1\).

## The completed return graph

Take the finite set of nonzero old exit labels as nodes. For an old label
\(e\ge2A\), declare \(e\) terminal; this case allows quinary overshoot.
Otherwise follow \(e\in[A,2A)\) to its band departure just described.
An upper departure \(f\ge2A\) is terminal. A low departure \(u<A\)
is killed when \(e_A(u)=0\), and otherwise gives the directed edge
\(e\longrightarrow e_A(u)\).

Every internal edge consists of positive actual forward time, with all
intervening vertices below \(2A\). A cycle of this finite graph therefore
certifies an actual periodic orbit below \(2A\). Following each node until
a terminal, a killed node or a cycle defines the completed map \(G_A\).
As an operator on masses, it sums masses at each upper terminal and discards
only the completed trapped cases.

Every old source below \(A\) either was already trapped or reaches its
old exit and then follows this graph. A new source in \([A,2A)\) either
exits directly, lands in an old trapped component, or lands in a unique old
atom. The last alternative contributes exactly
\(c_A(e)=\sum_{u\in\operatorname{Atom}_A(e)}k_A(u)\).
Old and new sources have disjoint initial ranges. Each new source has one
first band departure. Consequently no source or visit is counted twice, and

\[
 v_{2A}=G_A(v_A+c_A)+d_A.                               \tag{1}
\]

## The direct quadratic price

Put \(H=G_A(v_A+c_A)\) and let \(1\le h(f)\le4\). Equation (1) gives

\[
 \sum_f h(f)(v_{2A}(f)^2-H(f)^2)
   =\sum_f h(f)d_A(f)(2H(f)+d_A(f)).
\]

This is nonnegative. Since \(d_A(f)\le d_0\),
\(d_A(f)(2H(f)+d_A(f))\le2d_0(H(f)+d_A(f))\).
The total surviving source mass is at most \(2A-1\), so the last sum is
at most \(8d_0(2A-1)\le16d_0A\). In the unweighted case the corresponding
bound is \(4d_0A\). The cross term with reinforced old mass is included.

This structural argument holds on all three native maps. It supplies no
bound on \(\sum hH^2\); that arithmetic upper estimate is the open term
in the [[research/models_computation/moving_scale_hubs/exit_returns|scale-return sketch]].
