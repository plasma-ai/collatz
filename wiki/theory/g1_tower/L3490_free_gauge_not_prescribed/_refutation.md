---
name: theory/g1_tower/L3490_free_gauge_not_prescribed/_refutation
title: The free endpoint gauge is not the prescribed quadratic norm — counterexample
desc: |
  Complete author-recorded argument with explicit hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# The free endpoint gauge is not the prescribed quadratic norm — counterexample

Put $f_0,f_1,f_2,f_3=(0,1,2,12)$ and $(L,M)=(2,3)$. These are the coefficients of the parity prefix $10101001$, whose least positive integer realizer is $193$. Extending that finite prefix by a formal H1 tail does not assert an infinite integer realizer.

For unrestricted $P$ of degree at most $L$, its weighted unit ball maps to

$$
B_{\rm free}=\operatorname{conv}\{\pm(1,F_j):0\le j\le L\},
\qquad F_j=\sum_{n\le j} f_n(2/3)^n.
$$

Nonnegative coefficients and $F_0<F_L$ make this the endpoint parallelogram. Its gauge is

$$
\gamma_{\rm free}(a,b)=
\frac{|aF_L-b|+|b-aF_0|}{F_L-F_0}.
$$

Indeed writing $(a,b)=u(1,F_0)+v(1,F_L)$ gives the displayed expression as $|u|+|v|$. The corresponding endpoint polynomials give rational lifts, clearing to integral lifts. Here $F_0=0,F_2=14/9$, so the free norm of $(1,0)$ is $1$, attained by $P=q^2/4$. Its coefficient of $q^3$ in $Pf$ is $1/4$, so this lift violates the prescribed equation.

Write $A_1=a_0+a_1q+a_2q^2$, $C=c_0+c_1q$. The full quadratic equation and image are

$$
R=12a_0+2a_1+a_2-5c_0-2c_1=0,
\quad a=9a_0+6a_1+4a_2,
\quad b=14a_0+4a_1-8c_0.
$$

The coefficient cost is

$$
W=9|a_0|+6|a_1|+4|a_2|+9|c_0|+6|c_1|.
$$

The exact dual identity

$$
\frac{25}{16}a+\frac9{32}b-\frac94R
=-9a_0+6a_1+4a_2+9c_0+\frac92c_1\le W
$$

proves $W\ge25/16$ in the fiber of $(1,0)$. Equality holds at
$A_1=(-2+7q+10q^2)/64$, $C=0$. Rank two is witnessed already by the two independent linear solutions obtained from $a_2=-12a_0-2a_1$, $C=0$: their images are $(-39,14)$ and $(-2,4)$, with nonzero determinant. Thus the example satisfies the full-rank hypothesis.

This refutes equality, not every possible distortion bound. A fixed full-rank rational kernel has a finite norm-equivalence constant. Its size through growing kernels is still unbounded by this argument. The forward quadratic-to-linear map need not preserve the cutoff and supplies no inverse lift into this kernel. The cyclic seed $2$ gives an additional rank warning: $f=1/(1-2q)$ and $(L,M)=(1,2)$ leave the line $(-1,3)$ in the linear image, although the free image is two-dimensional.
