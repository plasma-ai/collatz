---
name: theory/models_computation/sparse_transport/L5187_cycle_head_saturation/_proof
title: "L5187: Cycle-head saturation at coupled climbing exits \u2014 proof"
desc: "Every native seventeen-cycle head at a specified climbing exit returns to a state already visited by the same source."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# L5187: Cycle-head saturation at coupled climbing exits — proof

***

Let $y=T^{67}n$, $b=2187/2048$ and let $z$ be the exit after
$DP^p$. Then $z+61=b^p(y+61)$ and $v_3(y+61)=0$.
The initial affine formula and D give $6R<y+61<7R$.
By L5184, $v_3(z+61)=7p$ and $v_3(z+1)=1$.

The canonical representative is $H=(2z-1)/3$, with $v_3(H-1)=1$.
Its two excursion rungs are exactly

$$ H,\qquad J=(8z-7)/9. $$

Their fiber exponents are $K+1$ and 4. Let $s=v_3(x+1)$ index
a fiber root $x$. The seven native phases are
$\mathcal C=\{17,25,37,55,41,61,91\}$.
A phase $c$ permits a cycle count $k\ge1$ exactly when
$7k\le v_3(x+c)$; its head is
$2^{11k}(x+c)/3^{7k}-c$, when positive.

For the first rung, $x=(3/2)^{s-1}(z+1)-1$.
The matching shifted center is $1+60(3/2)^{s-1}$.
For $s=0,1,2$, it equals 41, 61, 91 respectively. These give
$v_3(x+c)=7p-1,7p,7p+1$ and allowed counts
$1\le k\le p-1,p,p$, respectively.
At these three roots all nonmatching phase differences have valuation
below seven. For $s=3$ the center is 136 and every phase difference
has valuation at most four. For $s\ge4$, the other term is divisible
by a higher power of three than $c-1$, whose valuation is at most
three. Thus there are no further possibilities in this fiber.

For the second rung, its four roots $s=0,1,2,3$ have matching phases
17, 25, 37, 55 respectively. Their shifted valuations are
$7p+s-5$, giving $1\le k\le p-1$ in each case. Every other phase
difference has smaller valuation, including for $p=1$.
This exhausts both fibers without a depth cutoff. The total count is
$(p-1)+p+p+4(p-1)=7p-5$.

Substitute the head formula to identify the resulting quotient states.
The first rung gives $\pi(y)$ and $\pi(P^r y)$ for $1\le r<p$.
The second gives $\pi(T^5(P^{r-1}y))$ for $1\le r<p$.
These $2p-1$ states are distinct. Within either list the ranks
strictly increase. Since $v_2(y+61)=11p+2$, the ranks of $y$,
$P^r y$ and $T^5(P^{r-1}y)$ have binary valuations 2, 3 and 4,
respectively, which separates the lists.
Their ranks are

$$
y+1,\qquad \frac23b^r(y+61)-40,\qquad
\frac9{32}b^{r-1}(y+61)-16.
$$

For $p=1$ the minimum is $y+1$; for $p\ge2$ it is
$(9/32)(y+61)-16$. Both exceed $R$ since $6R<y+61$ and
$R\ge N_0+1$. These are already visited source states. No conclusion
is drawn about a different transient word, later exit or full inverse tree.

For completeness, a finite extra-burst repair can be exhaustively
checked. If a parent has rank $2^jv\le B_0$, let
$J_0=\lfloor\log_2B_0\rfloor$ and
$V=\lfloor B_0 3^{J_0}/2^{J_0}\rfloor$.
For every odd root $x$ in the target fiber, enumerate all $\ell\ge1$
with $2^\ell x+1\le V$. Factor this integer as $3^jv$ and retain
exactly those with $j\ge1$ and $2^jv\le B_0$.
The bound follows from $3^jv=(3/2)^j(2^jv)$ and $j\le J_0$,
so the enumeration is complete.

Use the least nonnegative original constructed by L5184 for
$DP^p$ and final $z\equiv2^K-1\pmod {2^{K+1}}$.
For $(p,K)=(1,15),(1,40),(2,15),(2,40),(14,15),(14,40)$, the
counts of incoming candidates over all distinct saturated states are
104, 133, 532, 653, 12532 and 14000. None passes rank $\le R-1$.
The exact evidence reconstructs the sources and exhausts each search;
this final statement covers those six originals only.


## Verification scope

This is an author-recorded proof. The linked evidence checks exact
finite identities and witnesses; no independent review, all-source
coverage or global positive occupation bound is asserted.
