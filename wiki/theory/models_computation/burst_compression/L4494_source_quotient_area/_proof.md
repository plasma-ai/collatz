---
name: theory/models_computation/burst_compression/L4494_source_quotient_area/_proof
title: "Uniform quotient area and at most one paid source line: proof"
desc: "Exact arguments with the original prefix costs and all integrality conditions retained."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# Uniform quotient area and at most one paid source line: proof

***

Use [[theory/models_computation/burst_compression/L4493_source_quotient_interface/_index|L4493's full-support interface]],
including the exact head test, pair rank and integral root division.
Let $g_A$ and $g_B$ be the positive generators of the full image ideals
$A(\Lambda)$ and $B(\Lambda)$. Put $\alpha=v_3(g_A)$,
$\beta=v_3(g_B)$, $T=\beta-\alpha$, $L=16n$,
$D_L=L^2+4L+2C_L$ and $K_B=E-2n(2M+5)$.

## A uniform index from spaced columns

Select columns $0,2,\ldots,2n$ of $(Y^{u_{i-k}})_{1\le i\le n}$.
Let $\Delta_j$ be the signed cofactor omitting column $2j$,
$d_j=\deg\Delta_j$ and $d_* =\max d_j$.
The increments $u_{h+1}-u_h=h+\epsilon_{M+h}$ are nondecreasing.
The curvatures $1+\epsilon_{M+h+1}-\epsilon_{M+h}$ are nonnegative,
and two consecutive curvatures cannot both vanish. Because distinct
chosen columns are at least two apart, every Monge exchange between
distinct rows and columns is strict. Successive exchanges make the
reverse matching the unique largest-degree determinant term; the
ordered matching is the unique smallest-degree term. In particular
$\operatorname{lc}(\Delta_j)=\pm1$ and
$v_3(\Delta_j(8/9))=-2d_j$.

For $t=n-j$, comparing the reverse assignments gives

$$d_j-d_n=4nt-3t^2-
\sum_{i=1}^t(\epsilon_{M+3i-2n-2}+\epsilon_{M+3i-2n-1}).$$

This can also be checked by removing one column at a time: only the
first $t$ assigned rows move by two columns, and summing
$u_{h+2}-u_h=2h+1+\epsilon_{M+h}+\epsilon_{M+h+1}$ gives the formula.
Thus $2(d_*-d_n)\le\lfloor8n^2/3\rfloor$.
The integer vector $r_{2j}=9^{d_*}\Delta_j(8/9)$, with odd coordinates
zero, satisfies the gap equations. No paid height for it is claimed.

The head-augmented determinant has unique highest term of degree
$u_{-2n}+d_n$. Its row-zero expansion therefore has first-live-head
excess zero, with its tropical minimum in column $2n$.
In $Q_r(z)$ the same column uniquely minimizes the three-adic valuation:
the difference for $j=n-t$ is

$$2t(2M+5)-2(d_j-d_n)\ge(64n+10)t>0.$$

The exact head formula, with both minima attained at $2n$, gives

$$v_3(B_r)=K_B+2(d_*-d_n),\qquad
v_3(A_r/B_r)=-D_L.$$

Every integral vector has $3^{K_B}\mid B_r$, while this particular vector
belongs to $\Lambda$. Hence

$$\beta\ge K_B,\qquad
\alpha\le K_B+2(d_*-d_n)-D_L,\qquad
T\ge D_L-\lfloor8n^2/3\rfloor>0. \tag{1}$$

Equality $T=D_L$ is not asserted.

## Projected area without a full-kernel determinant bound

Let $\pi$ be orthogonal projection within $\operatorname{span}_{\mathbb R}\Lambda$
onto the complement of $\operatorname{span}_{\mathbb R}\Lambda_0$.
The pair-zero lattice is saturated and has rank $n-1$, so

$$\operatorname{area}(\pi\Lambda)=\frac{\det\Lambda}{\det\Lambda_0}.$$

For a nonzero integer-valued linear functional $f$ on a lattice $\Gamma$,
with image $g\mathbb Z$, adjoining a vector of value $g$ gives
$\det(\ker f\cap\Gamma)=\det\Gamma\,\|f|_{\operatorname{span}\Gamma}\|/g$.
Apply this to the last coordinate to obtain
$\det\Lambda_{\rm flat}\le\det\Lambda$. On columns $0,\ldots,2n-1$,
$d_0=\max u_{-k}\le2n^2-n$. The integral row $9^{d_0}m_0$ has norm
at most $\sqrt{2n}\,9^{d_0}$. Applying the same identity gives

$$\det S_0\le\sqrt{2n}\,9^{2n^2-n}\det\Lambda.$$

L4493 gives the equality $\Lambda_0=(bX-a)S_0$, not merely inclusion.
Multiplication by $bX-a$ has Euclidean operator norm at most $a+b$.
Consequently

$$\operatorname{area}(\pi\Lambda)\ge
\frac{1}{(a+b)^{n-1}\sqrt{2n}\,9^{2n^2-n}}. \tag{2}$$

Now let $\Lambda_3=\{r\in\Lambda:3^\beta\mid A_r\}$.
Its exact index is $3^T$ and it contains $\Lambda_0$. Multiplying (2)
by this index and using (1) proves

$$\operatorname{area}(\pi\Lambda_3)\ge
\frac{3^{D_L-\lfloor8n^2/3\rfloor}}
{(a+b)^{n-1}\sqrt{2n}\,9^{2n^2-n}}. \tag{3}$$

This exceeds $(2n+1)R_n^2$ for every $n\ge2$. Indeed
$a+b<2\cdot3^{36n+5}$ and $D_L\ge256n^2+64n$ make (3) greater than
$3^{213n^2}/(2^n\sqrt{2n})$. Dividing by $(2n+1)R_n^2$, and using
$2n+1\le3n$, $3>2$, and $3n\sqrt{2n}\le2^{2n}$, bounds the ratio
below by $2^{177n^2-3n-4}>1$.
The auxiliary inequality holds at $n=2$ and its ratio of successive
left sides is $((n+1)/n)^{3/2}<4$, so it persists.

Two independent paid images would have projected parallelogram area
at least $\operatorname{area}(\pi\Lambda_3)$ and at most
$\|r\|_2\|s\|_2\le(2n+1)R_n^2$, a contradiction. Thus all paid
nonzero images in this necessary source lattice span at most one line.
If $A_r/B_r$ is three-integral and $B_r\ne0$, then
$v_3(A_r)\ge v_3(B_r)\ge\beta$, so the same conclusion applies.

## Exact metric and limits

For an integer basis $K$ of $\Lambda$, put $G=KK^t$ and let the rows of
$I$ be $(A(K_j)/g_A,B(K_j)/g_B)$. The positive rational form

$$S=(I^tG^{-1}I)^{-1}$$

is precisely the quotient metric: among real preimages of $y$, the
minimum squared norm is $y^tSy$, attained by coefficient vector
$G^{-1}ISy$. The cross term with every zero-image vector vanishes.
Integral preimages can only be longer. The image HNF has shape
$((1,h),(0,c))$, and its necessary three-adic sublattice has basis
$((3^T,3^Th),(0,c))$. This is a rank-two computation, with both
normalizing factors retained when reading source slopes.

The theorem neither makes the cofactor vector paid nor classifies the
possible short line. It does not place all paid images on one line,
only images meeting the necessary three-adic condition. Formal binary
words suffice for the area proof; one fixed ordinary original is
needed to place paid vectors on $A=wB$. The multiplier-five kernel
algebra has an analogous index, but its complete consumer margin is
negative. Signed reflection changes the allowed source class.
