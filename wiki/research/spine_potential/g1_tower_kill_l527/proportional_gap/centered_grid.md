---
name: research/spine_potential/g1_tower_kill_l527/proportional_gap/centered_grid
desc: Centered grids have integer nonvanishing and explicit divisors but no sufficient height surplus.
tags: []
sources: []
created: 2026-10-27T01:40:00Z
updated: 2026-10-27T01:40:00Z
---

# research/spine_potential/g1_tower_kill_l527/proportional_gap/centered_grid

***

## Construction and purpose

Keep the original bank $M$ and the rational affine recurrence from
[[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650]].
For $n\ge1$ and $s\in\mathbb Z$, set

$$
D_{n,s}(M)=\det(y_{s+i+10j}(M))_{i,j<n}.
$$

The clocks $S_m=m(m+19)/2$ and
$G_{10b+r}=15b^2+(36+3r)b+G_r$ extend to every integer index.
Negative indices are auxiliary rational functions of the same $M$,
not earlier orbit states. Write $y_m=A_m(M+c_m)$ with
$A_m=1024q^{S_m}2^{-G_m}$, $q=a/2$, $\nu=a^{10}/2^{13}$.
All odd denominators divide $a^{45}$ per entry.

The centered family bypasses the exact-cancellation problem for
integer exclusion:
[[theory/g1_tower/L3656_proportional_gap_centered_nonvanishing/_index|L3656 proves nonvanishing at every compatible positive integer bank]]
and estimates the complete raw coefficient norm.
[[theory/g1_tower/L3657_proportional_gap_centered_content/_index|L3657 supplies two coefficient divisors]].
The valuation lower bound below is then enough on the value side.
The missing link is a sufficient height surplus, which these
estimates do not establish.


## Value and height links

[[theory/g1_tower/L3658_proportional_gap_centered_estimate/_index|L3658 proves the optimized tropical lower bound and the sign of the resulting sufficient rate]].
For $s=-cn+O(1)$ it supplies a valuation lower bound
$T(c)n^3+O(n^2)$. Combining it with L3656's complete raw norm and
L3657's two divisors gives a sufficient cubic margin coefficient

$$
F(c)=T(c)-(\alpha/2-13/20)(c^2-11c+121/3)
                      +\alpha Q(c)+5\alpha/27,\qquad \alpha=\log_2 3.
$$

It is below $-3/2$ at every $c\ge0$. This lower estimate does not
bound the actual primitive margin from above; no centered-family
barrier follows. At $n=12,s=-36$, a chosen tropical-minimum packet
has valuation 617 while the full raw determinant has valuation 616.
Thus one cannot simply add that packet's cancellation order to the
minimum. L3656 avoids this extra exactness obligation for an
integer-only argument.

The full content is also unresolved. At $n=16,s=-48$, the odd
content apart from powers of three has 1307 bits, the proved odd
divisor has 1186 bits, and the quotient has 122 bits. At
$n=20,s=-60$ these are 2533, 2326 and 207. A finite quotient
does not bound the omitted cofinal content.

## Continuation and controls

The centered primitive margins $V-H$, with
$H=\operatorname{bit\_length}\|P\|_1$, are
$-808,-2536,-6008,-11781$ at $n=8,12,16,20$.
Their finite signs are not a cofinal barrier.
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/source_module|The source-module construction combines different centered minors and retains its evaluation character]].
Its first test permits nontrivial safe reductions; the uncentered
formal test did not.

The algebraic identities retain odd $a>2$ and both signs.
The real constants in L3656 are asserted only at $a=3$.
For $a=5$ the integer chart still requires
$2^dM\equiv\eta\pmod3$. The bounded-depth cyclic controls have
$y_i=4$ and rank-one ordinary determinants; they do not satisfy
the growing-depth factorization used here. None is excluded by
the nonvanishing statement.

All assertions are author-recorded. The exact
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|evidence]]
reconstructs the rational certificate, divisors, packets, rate sign
and finite repairs. The fixed tape remains open.
