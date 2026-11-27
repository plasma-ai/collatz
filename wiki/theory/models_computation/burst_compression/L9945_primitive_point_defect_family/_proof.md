---
name: theory/models_computation/burst_compression/L9945_primitive_point_defect_family/_proof
title: "Balanced digits and a polynomial repair"
desc: "A rational value of denominator 9^L has bounded polynomial coefficients; its kernel embedding separates constant and polynomial operations."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# Balanced digits and a polynomial repair

***

Start with $u_L=1$. For $j=L,L-1,\ldots,1$, choose the unique
$c_j\in[-4,4]\cap\mathbb Z$ satisfying $c_j8^j\equiv u_j\pmod9$, and put

$$u_{j-1}=(u_j-c_j8^j)/9,\qquad c_0=u_0.$$

Iteration gives the exact identity

$$\sum_{j=0}^L c_j8^j9^{L-j}=1.$$

Moreover

$$
\frac{|u_{j-1}|}{8^{j-1}}
\le\frac89\left(\frac{|u_j|}{8^j}+4\right).
$$

The interval $[0,32]$ is invariant under the right-hand affine map, and
$|u_L|/8^L\le1$. Thus $|c_0|\le32$, while the other coefficients have
absolute value at most four. The top coefficient is nonzero because its
congruence has nonzero right side. This proves that
$p_L(Y)=\sum c_jY^j$ has exact degree $L$ and
$p_L(8/9)=9^{-L}$.

Direct substitution shows $Tv_i=0$ for the three displayed vectors. The
minor on columns $2,3,4$ of their row matrix is one. Therefore they are
independent over $\mathbb Q(Y)$ and at $8/9$.

For the claimed family, subtracting $p_L$ times the first row from the
second multiplies every maximal minor of the $v_i$ family by $9Y-8$.
The minor on columns $2,3,4$ is exactly $9Y-8$, so the common point
multiplicity is exactly one. Its nonzero determinant also proves
function-field independence.

Both $v_0$ and $v_2$ have a unit coordinate. In the middle row the fourth
coordinate is $9Y-8$, whereas its third coordinate is nonzero at $8/9$.
Their gcd over $\mathbb Q[Y]$ is therefore one. Since $9Y-8$ has integer
content one, the gcd of all integer polynomial coordinates is also one.
The coefficient height of $p_Lv_0$ is at most $64$, and that of
$(9Y-8)v_1$ is at most $17$, proving the stated bound $81$.

At $q=8/9$, the middle row is $9^{-L}v_0(q)$. The two vectors
$v_0(q),v_2(q)$ are independent, so all integer constant relations are
multiples of $(1,-9^L,0)$. In particular its primitive height is $9^L$,
although the point defect and coefficient heights stay bounded.

This concerns the **raw polynomial rows**. Clearing different degrees
separately changes the coordinates of their integer relation; no bound
on the minima of that separately homogenized lattice follows.

The exact integral polynomial operation

$$\frac{R_1-p_LR_0}{9Y-8}=v_1$$

recovers the independent family with coefficient height one. Thus the
example leaves a polynomial, degree-controlled saturation route open.
It also shows that a small coefficient-height hypothesis alone cannot
improve the generic nonzero rational-value lower bound $9^{-L}$.

For the simpler degree-four example, replace $p_L$ by $1$. Its rows are
primitive, its coefficient height is nine, and its evaluated rank is two.
Consequently full function-field rank plus individual row-factor removal
does not imply full evaluated rank. This does not contradict existence of
a good family in the whole coefficient body: the $v_i$ are such a family.
