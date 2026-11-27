---
name: theory/g2_divergence/L4523_depth_weighted_source_minimum/_proof
title: "Proof of the depth-weighted source minimum"
desc: "The ternary growth bound makes a height minimizer pd; a finite source bank extracts one literal divergent H2 orbit."
tags: []
sources: []
created: 2026-10-27T08:00:00Z
updated: 2026-10-27T08:00:00Z
---

# Proof of the depth-weighted source minimum

***

Let $T(n)=n/2$ for even $n$ and $(3n+1)/2$ for odd $n$. Write

\[
n+1=2^{d(n)}u(n),\qquad u(n)\text{ odd},\qquad
J_p(n)=2^{d(n)}u(n)^p
      =\frac{(n+1)^p}{2^{(p-1)d(n)}}.
\]

Throughout, $p$ is an integer at least nine. Since $u(n)\ge1$,
$J_p(n)\ge n+1$. Thus every sublevel contains finitely many ordinary
positive integers, and $J_p$ attains a minimum on any nonempty set of
them. Divergence and H2 are invariant under deleting or adjoining a
finite literal orbit prefix. In particular the set $S$ in the statement
is forward invariant and closed under positive integer predecessors.

## Why a minimum is pd

Every positive shortcut step satisfies
$T(n)+1\le(3/2)(n+1)$. Consequently

\[
2^{3d(T^h n)-2h}
\le(n+1)^3(27/32)^h.
\]

The right side tends to zero. The maximum defining $D(n)$ is finite
and attained. If $h$ attains it and $x=T^h(n)$, then $x$ is pd:
any subsequent improvement of the score at $x$ would improve the score
at $n$. Also

\[
3d(x)=D(n)+2h.
\]

Set $\Delta=D(n)-3d(n)\ge0$. From the step bound,

\[
\left(\frac{J_p(x)}{J_p(n)}\right)^3
\le
2^{-(p-1)\Delta}
\left(\frac{3^{3p}}{2^{5p-2}}\right)^h.
\]

Here $3^{27}<2^{43}$ gives a factor below one at $p=9$;
increasing $p$ multiplies it by $27/32<1$. If $n$ is not pd,
$\Delta>0$ and $h>0$, so $J_p(x)<J_p(n)$. Since $x\in S$
whenever $n\in S$, a minimum on $S$ must be pd. The argument makes
no assumption about the original value of $d(n)$ being uniformly small.

If $n$ is even, $d(n)=0$ and

\[
J_p(Tn)\le(n/2+1)^p<(n+1)^p=J_p(n).
\]

Thus the minimum is odd. If $n\equiv1\pmod4$ and $n>1$, then
$T^2(n)=(3n+1)/4<n$. Follow any subsequent even steps to an odd
integer $y<n$. Since $d(y)\ge1=d(n)$,

\[
J_p(y)\le\frac{(y+1)^p}{2^{p-1}}
       <\frac{(n+1)^p}{2^{p-1}}=J_p(n).
\]

The remaining value $n=1$ is not divergent. Thus the minimum is
$3\pmod4$. If $n\equiv2\pmod3$, its positive odd
predecessor $m=(2n-1)/3$ has
$m+1=2^{d(n)+1}u(n)/3$. Therefore

\[
\frac{J_p(m)}{J_p(n)}=\frac2{3^p}<1,
\]

which is again impossible for a minimum on $S$.

## The finite bank consumer

For the fixed original integer $n$, the strict bank is exactly

\[
\mathcal B_p(n)=
\{2^a v-1>0:\ a\ge0,\ v\ge1\text{ odd},\ 2^a v^p<J_p(n)\}.
\]

It is finite. Some $m\in\mathcal B_p(n)$ therefore occurs along
an infinite subsequence of the supplied $m_j$. Along this subsequence
$T^{r_j}(m)\to\infty$. An ordinary positive integer orbit with an
unbounded subsequence tends to infinity: otherwise it visits a fixed
finite interval infinitely often, repeats an integer, and is eventually
periodic, hence bounded. The times $r_j$ tend to infinity on this
subsequence, since finitely many times have finitely many values.
So do the times $s_j\ge r_j$.

The same literal orbit has $D(T^{s_j}m)\le W$ at these cofinal times.
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|The full-envelope equivalence of L4506]]
then makes it H2. This proves the consumer. There is no claim that
finite observed windows establish the required full future envelopes.

The bank may contain sources larger than $n$ and sources with a larger
completed height. Its finiteness is supplied directly by $J_p$, so no
normalized completion or inverse-price bound is needed. Constructing
members with the stated future behavior remains a separate obligation.

## Controls and integrality

The pd argument uses $27<32$ and $3^{27}<2^{43}$. Replacing the
ternary map by $5x+1$ gives $125>32$ and $5^{27}>2^{43}$, so this
proof does not carry over. A minimum argument alone excludes no signed
cycle: the $3x-1$ cycle $5,7,10$ simply has a minimum of $J_p$ on
its finite vertex set. No signed height-decreasing output is supplied.

Both the minimum and the extraction range over ordinary positive
integers and their literal deterministic orbits. A family of changing
finite lifts or a formal real contraction supplies neither the finite
bank membership nor the future-exit hypotheses. No common endpoint
between the original orbit and the extracted orbit is required.
