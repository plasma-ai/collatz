---
name: theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_proof
desc: |
  Attain an optimal unit in each missed component. Moving to a
  preceding optimum decreases an integer weight unless the step
  selects the prescribed pair.
tags: []
sources: []
created: 2026-12-15T08:22:07Z
updated: 2026-12-15T08:22:07Z
---

# theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_proof

[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|..]]

***

Use the notation of the
[[theory/models_computation/tao_power_rate/L13888_paired_unit_criterion/_index|statement]].
Number the assertions as there and write
$$
 q=12n+1,\qquad
 p=\begin{cases}16n+1& n\equiv1\pmod3,\\
                 64n+5& n\equiv2\pmod3.
   \end{cases}                                                     \tag{1}
$$
Here $n$ is positive and prime to three.

## Order and attainment

Use the odd return $Sx=(3x+1)/2^{g(x)}$, $g(x)=v_2(3x+1)$, and let $H_j(x)$
be the sum of the first $j$ gaps $g$. Define
$$
 P_j(x)=\frac{2^{H_j(x)}S^jx}{3^j x}
       =\prod_{i<j}\left(1+\frac1{3S^i x}\right).
$$
A unit $u$ improves $v$ exactly when $S^ju=S^jv$ and $P_j(u)>P_j(v)$ for
some $j$. Indeed a synchronized meeting continues to a common odd site after
both initial delays. Conversely align the two shortcut times by initial
halvings. Comparisons persist at larger odd depths and therefore compose.

We give the attainment argument to make the proof independent of a table of
maxima. The uniform comparison at lag zero also follows from
[[theory/models_computation/tao_power_rate/L13876_uniform_odd_meetings/_index|L13876]].
On any finite list of distinct consecutive odd departures the sum of their
reciprocals is bounded uniformly, with a uniformly vanishing tail above a
growing cutoff. To see this, count departures in $[2^k,2^{k+1})$, first
omitting the last $k$ odd departures of the list. The remaining starts in
that interval have distinct images after $k$ shortcuts. Otherwise continuing
from a repeated image to the first odd site at or after that image would
repeat an odd departure in the list. Their length $k$ parity words are
distinct since a word fixes the start modulo $2^k$. Indeed, for odd
departures at $0\le i_1<\cdots<i_s<k$ the affine identity gives
$$
 2^k T^k x=3^s x+\sum_{d=1}^s 3^{s-d}2^{i_d}.
$$
The image is less than $3\cdot3^s$, since the homogeneous term is
less than $2\cdot3^s$ and the correction is at most $(3^s-1)/4$. Thus for
$A$ remaining starts, summing the square roots of the images gives
$$
 \tfrac23 A^{3/2}\le\sqrt3(1+\sqrt3)^k .
$$
The reciprocal sum over this interval is at most $(A+k)/2^k$, summable since
$(1+\sqrt3)^{2/3}<2$. This also bounds the products $P_j$ on distinct lists,
and they approach one uniformly if all departures are large.

Fix a unit $v$ missing one. Every improving $u$ meets it at a common odd
depth bounded in terms of $v$ alone. Let $j$ be the first such depth. In the
nonrepeating case the departures from $u$ through depth $j-1$ are distinct
and $P_j(u)>P_j(v)\ge P_1(v)>1$. Hence they contain a site in a fixed finite
set. For each such site $w$ that occurs, choose $A,B$ with $S^A w=S^Bv$. If
$S^i u=w$ before the meeting, then $i+A=B$ by nonrepetition on the common
tail. In particular $j\le B$. In the eventually periodic case, if $j$
exceeds the cycle entry depth of $v$, the path from $u$ first enters that
cycle at $j$. Earlier entry would give an earlier aligned meeting by
injectivity on the cycle. Its first $j$ departures are therefore distinct.
Their bounded product cannot exceed $P_j(v)$ for large $j$, since $P_j(v)$
grows without bound.

Consequently all improvements meet $v$ by one depth $D$. At a fixed terminal
$S^Dv$ consider the offset
$$
 S^Dv-\frac{3^D u}{2^{H_D(u)}}=
 \sum_{i=0}^{D-1}3^{D-1-i}2^{-(H_D(u)-H_i(u))}.
$$
For the members of any improving chain from $v$, every pairwise comparison
holds already at depth $D$, since products acquire the same factors after a
meeting. The offset increases strictly with $P_D(u)$. An infinite chain
would give a strictly increasing sequence of these sums, by transitivity.
Extract a subsequence with each of the finitely many positive integer
exponents $H_D-H_i$ nondecreasing, successively using the fact that every
sequence of natural numbers has such a subsequence. The sums cannot then
increase. Thus every missed unit is optimal or has an optimal improvement in
its component. Each missed component contains units, by taking the next odd
return.

## A single decreasing weight

For each optimal missed unit $q$ take its first unit predecessor $p$, so
$3p+1=2^g q$ with $g$ least positive giving a unit. In order of residues
$1,2,4,5,7,8$ of $q$ modulo nine these gaps are $2,1,2,3,4,1$, by reducing
the numerator modulo nine. Take $u=p$ if it is optimal and otherwise an
optimal improvement of $p$. For units $x>1$ put
$$
 W(x)=\begin{cases}
 x & x\equiv2\pmod3,\\
 (3x-1)/2 & x\equiv7\pmod{12},\\
 \operatorname{odd}(x-1)&x\equiv1\pmod{12},
 \end{cases}
$$
where $\operatorname{odd}$ removes all factors of two. All weights are
positive integers less than $3x/2$.

First suppose $u\ne p$. For some $a,b\ge0$ the synchronized pair satisfies
$$
 2^a u<2^b p,\qquad 2^a(3u+1)\ge 2^b(3p+1).                    \tag{2}
$$
For the second inequality, continue the original meeting to a time at least
$\max(a,b)+1$. The two expressions in the second comparison synchronize at
this time. Indeed replacing $2^a u$ by $2^a(3u+1)$ gives the same path after
$a+1$ steps with one fewer odd departure, and likewise on the other side.
The right expression is a dilation of $q$, and the odd part on the left is a
unit. A strict reverse inequality would improve $q$.

Set $h=b+g-a$. Then $3u<2^h q\le3u+1$. If $h\ge0$, integrality forces
equality on the right. As $q$ is odd, $h>0$. By (2), $a>b$, so $h<g$,
contrary to the first unit predecessor rule. Hence $h=-k$ with $k>0$, and
$$
 q=3\cdot2^k u+D,\qquad 0<D<2^k .
$$
The upper endpoint is excluded by oddness. If $D=1$, the odd part of $q-1$
is $3u$. Otherwise $v_2(q-1)<k$ and the odd part exceeds $3u$. Thus
$W(q)\ge3u>W(u)$ in all three cases.

Now suppose $u=p$. For $q\equiv2,5,8\pmod9$ the values of $W(p)$ are
respectively $q-1,(2q-1)/3,(2q-1)/3$, all less than $W(q)=q$. For
$q\equiv1\pmod9$ the weight is $\operatorname{odd}(q-1)/3<W(q)$. For
$q\equiv4,7\pmod9$ write $q=1+6m$. Then $W(p)=1+8m$ in either case. For odd
$m$, $W(q)=1+9m$. For even $m$ we have exactly (1), with $n=m/2$ prime to
three.

Thus the operation $q\mapsto u$ strictly decreases a positive integer unless
the two adjacent optimal units have form (1). Iterating proves existence in
each missed component. On a nonrepeating component no unit can recur in this
iteration. Indeed each step takes one odd predecessor followed by an
equal-depth meeting, so $S^{j+1}u=S^j q$ for some $j$. These lags add by
continuing to common depths, and any recurrence would give a periodic tail.
Continuing past each selected pair forces infinitely many distinct pairs
there.

## The tests

If every positive integer reaches one then $w=T^2q=9n+1$ witnesses
assertion 2. The first two steps from $q$ and the two steps from one both have one odd
departure, and the latter return to one. Thus at any arrival time of $q$ at
one the two paths synchronize. Taking the odd part of any witness in 2 gives
an improvement of $q$, so 3 follows. A component missing one contradicts 3
by the optimal pair just proved.

The argument selects a pair in each missed component. It does not show that
a specific site on an arbitrary given orbit is optimal. The open step is to
force one improvement for each $n$ in (1).
