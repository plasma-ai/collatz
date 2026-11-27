---
name: theory/g1_tower/L3214_rectangular_carry_moments/_proof
desc: Predictable degree, reversal of weighted coefficients and exact projection expose the rectangular moment problem.
tags: []
sources: []
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T15:55:00Z
---

# theory/g1_tower/L3214_rectangular_carry_moments/_proof

***

The reduced rows at the normal cut both have degree $m$. By L3187,
their shifts by $1,q,\ldots,q^{D-m}$ form a basis of the rows of degree
at most $D$. There are $2(D-m+1)=2D-N+2$ such rows. As $D<N$, a
row $(0,B)$ in this space would have $B=0\bmod q^N$ and hence $B=0$.
Projection onto $P$ is injective, and the second component is necessarily
$[Pf]_{\le D}$. The normal-degree subspace already has rank-two
evaluation by L3200, and multiplying its image by $3^{D-m}$ preserves
this rank. Consequently the evaluation kernel has dimension $2D-N$.

Put $x_i=2^i3^{D-i}p_i$ and $u_k=x_{D-k}$. The first image coordinate
is $\sum u_k$. Reversing the order of summation in the second gives

$$
3^D[Pf]_{\le D}(\theta)
=\sum_{i=0}^D x_i\sum_{j=0}^{D-i}c_j\theta^j
=\sum_{k=0}^D u_k(\beta_k-1).
$$

Multiplying the contact at $D+l$ by $3^D\theta^{D+l}$ gives
$\sum_k u_k b_{k+l}=0$. The weighted l1 and squared l2 costs are exactly
$\sum|u_k|$ and $\sum u_k^2$, respectively. This proves the moment
description with constraints $V^tu=z$, $A^tu=0$.

The rank count shows that $A$ has $N-D-1$ independent columns.
Surjectivity of the image on their common kernel shows that these contact
functionals are independent on $\ker V^t$: their rank on that kernel is
$(D-1)-(2D-N)=N-D-1$. Apply L3213 with coefficient metric the identity,
evaluation matrix $V$, and contact matrix $A$. This gives the displayed
formula and positivity of $S$. At $D=N-1$ there are no contacts and
the correction is zero. All matrices have rational entries, so their
unique least-quadratic lifts are rational.

If $c_j$ are integers, clearing every coefficient of a rational $P$
also clears its truncation. For an integral primitive image $z=(a,b)$
and a positive integer clearing $L$, the image of $LP$ is $Lz$,
whose full gcd is $L$. Dividing its cost by that full gcd recovers the
rational cost. This does not enlarge the original-source horizon or
exclude a positive integer root; those are separate conditions on $z$.

For smoothing put $D=m+s<N$ and $Q(q)=3^{-s}R_0(3q/2)$, with
$R_0(1)=1$. Multiplication of the normal pair by $Q$ preserves its
contact order and has both degrees at most $D$. Evaluation at
$\theta$ gives $Q(\theta)=3^{-s}$, cancelling the increase in image
scale. If $R_0(t)=\sum_j r_jt^j$, then the new weighted coefficients are

$$
x_i^+=\sum_jr_jx_{i-j}.
$$

For $r_j\ge0$, their sum is one and the triangle inequality gives the
claimed l1 contraction. Independently, every lift of $(a,b)$ has
$\sum x_i=a$, so its cost is at least $|a|$. In any fixed final image
chart $Y$, the complete operator from an old norm $g$ is therefore
at least $\sup_{w\ne0}|(Yw)_1|/g(w)$. This lower bound applies to all
lifts with that chart, not merely smoothing filters.

For the one-extra-degree case $m\ge2$, every lift of image $z$ has
the unique form

$$
P^+=\frac q2P_z+\frac{3q-2}{6}P_v,\qquad v\in\mathbb Q^2.
$$

The first term has the desired image. The second spans the two-dimensional
evaluation kernel, since it vanishes at $\theta$ and is injective in $v$.
If $T_i z$ are the normal weighted coefficient rows, set
$T_{-1}=T_{m+1}=0$. The new rows are
$T_{i-1}z+(T_{i-1}-T_i)v$. Their l1 norm is a coercive piecewise-linear
function of $v$: the difference rows have rank two, because their common
kernel would annihilate every $T_i$. A minimizing face therefore has a
vertex at two independent zero-residual lines. Enumerating these rational
vertices computes the exact optimum. This finite optimization does not
give an accumulating saving over increasing cuts.

Finally suppose $c_j\ge0$. Call $k$ silent when
$b_{k+1}=\cdots=b_{k+N-D-1}=0$. Every feasible nonnegative $u$ is
supported on silent columns, since each contact is a sum of nonnegative
terms; the same holds for nonpositive $u$. If there are none, every
nonzero feasible vector has both signs and cost strictly greater than
$|a|$. On silent columns alone the image unit ball is the convex hull
of $\pm(1,\beta_k)$; if there are two distinct values, only their
extremes determine this restricted norm. This limitation does not apply
to the full signed moment kernel.
