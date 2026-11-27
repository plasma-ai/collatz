---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/source_conditioned_joins/costed_selection/first_clock
title: "A divisible-source first-clock reserve"
desc: "An all-length odd-budget obstruction at source time one and explicit signed ordinary paid families beyond it."
tags: []
sources: []
created: "2026-10-29T10:25:29Z"
updated: 2026-10-29T10:31:57Z
---

# A divisible-source first-clock reserve

***

This simpler reserve explains why source valuation must enter a cost rule.
The unit-source theorem strengthens the obstruction even when $3$ does
not divide the source. These are local cost results, not source acquisition
for a least divergent original.

Let $(q,c)$ be $(3,1),(3,-1)$ or $(5,1)$, and let $n$ be an odd positive
multiple of $q^v$, $v\ge1$. Put $r=(qn+c)/2$. No positive $m<n$
reaches $r$ with at most $v+1$ odd letters, at any total length.
After one inverse letter the affine states relative to $n$ are
$(\alpha,\beta)=(1,0)$ or $(q,c)$. Before every subsequent odd letter
within the budget, $\alpha n$ is divisible by $q$, so legality depends
exactly on the integer constant $\beta$.

From the zero constant only even inverses are legal, and their coefficient
is at least one. For $c=1$, the other branch keeps $\beta$ a positive
integer and never increases $\beta/\alpha$ from $1/q$. Thus
$\alpha\ge q$ and $m\ge qn$. For $c=-1$ put $z=-\beta$; it stays a
positive integer and $z/\alpha\le1/q$, giving
$m\ge\alpha(n-1/q)\ge qn-1>n$. The zero-length endpoint is also above
$n$. This proves the reserve. Its generic native form excludes no cycle.

## A paid positive family beyond the reserve

For $v\ge1$ put $B=3^v$, $d=(2^B+1)/3$, and choose $a$ least with
$3^{a-1}>2^{a+B}$. Let $u$ be any positive odd solution of
$$
3^{a-1}u-d=3\cdot2^B\pmod{2^{B+3}}.
$$
Set
$$
n=\frac{3^{a-1}u-d}{2^B},\qquad m=2^au-1.
$$
The congruence has one odd residue class, and gives $n=3\pmod8$.
The elementary valuation identity $v_3(2^{3^v}+1)=v+1$ implies
$v_3(d)=v$; the power inequality gives $a-1>v$, so $v_3(n)=v$.
The same strict inequality gives $0<m<n$ and
$$
m=\frac{2^{a+B}n+2^ad-3^{a-1}}{3^{a-1}}.
$$
Its slope is below one and its offset is negative.

The literal output word is $1^a0^{B+1}$, giving
$T^{a+B+1}(m)=T(n)$. After its $a$ odd letters the value is
$3^au-1=2^{B+1}T(n)$. Reversing, the $j$th odd inverse gives
$2^j3^{a-j}u-1>0$. Every extra digit belongs to the same original:
$$
n=-d(2^B)^{-1}\pmod{3^e},\qquad 1\le e\le a-1.
$$
At source clock zero, $3\mid n$ means the only ancestors are even
multiples of $n$; no odd inverse becomes possible by doubling. Hence the
first paid source clock is exactly one, while its minimum extra-odd
cost is greater than $v$ by the reserve theorem.

For $v=1,2,3,4$ the formula's least positive residue choices give
$(a,B)=(8,3),(19,9),(49,27),(142,81)$. The first three sources are
13395,2387327427,94525994600483547767931. Every required integer,
word and congruence is generated exactly by the retained evidence, which
also certifies full $(1,2)$ tails for these four sources. No all-$v$
convergence assertion follows.

For the negative-three control, replace the construction by
$n=(3^{a-1}u+d)/2^B$ and $m=2^au+1$, impose its own congruence
$n=3\pmod8$, and choose a sufficiently large positive lift $u$ so that
$m<n$. Its inverse residues become $n=d(2^B)^{-1}\pmod{3^e}$.
The same literal word reaches $T_{3,-1}(n)$. The eight signed examples
are replayed with all their guards; the minus examples do not assert
membership in or exclusion of any particular native cycle.
