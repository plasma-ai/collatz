---
name: theory/g1_tower/L3449_paid_positive_coset/_proof
desc: Finite convolution proves positivity, and nearest-plane rounding pays the constant dilation and every original-prefix cost.
tags: []
sources: []
created: 2026-10-27T09:12:31Z
updated: 2026-10-27T09:12:31Z
---

# theory/g1_tower/L3449_paid_positive_coset/_proof

***

Put $x=2/3$. Since $L>D$, formal contact determines the numerator:
$P=[Q\Phi]_{\leq D}$. Define $F_i=\sum_{n=0}^i c_nx^n$.
Then

$$
 P(x)=hF_D+\sum_{j=1}^D q_jx^jF_{D-j},\qquad
 0\leq F_{D-j}\leq F_D.
$$

This proves $(h-\tau)F_D\leq P(x)\leq(h+\tau)F_D$.
The triangle inequality gives the stated bounds on $Q(x)$. Thus
$\tau<h$ implies both evaluations are positive. Every sum here is finite.

For a complete reset prefix use

$$
 S_{j+1}=S_j+d_j,\quad T_{j+1}=T_j+g_j+d_{j+1},\quad
 E_{j+1}=3^{d_j}E_j+(2^{g_j}-1)2^{T_j},
 \qquad S_0=T_0=E_0=0.
$$

At its endpoint, $M_s=(3^SM+E)/2^T$ and the tail starts at depth
$d\geq1$. Its series is

$$
 \Phi(X)=\sum_{j\geq0}(2^{g_j}-1)2^{G_j}X^{e_j},\quad
 G_j=\sum_{i<j}g_i,\quad e_j=S_{j+1}-d,
 \qquad \Phi_2(x)=-3^dM_s.
$$

This is the exact source identity supplied by
[[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444]].
Let $A=3^DP(x)$, $B=3^DQ(x)$. If
$v_2(A-B\Phi_2(x))\geq e$, then the integer

$$
 W(M)=2^TA+3^d(E+3^SM)B
$$

is divisible by $2^{e+T}$. Integral coefficients and formal contact alone
give $e\geq L$, since omitted terms have degree at least $L$.
The positive cone gives $W(M)>0$ for every positive integer $M$.
For $M\geq1$,

$$
 2^{e+T}\leq W(M)
 \leq 2^TM3^D(h+\tau)
       \left(F_D+\frac{3^d(E+3^S)}{2^T}\right).
$$

Taking logarithms proves the first bank bound. The integrality of this one
$M$ supplies the ordinary lower bound on a nonzero divisible integer.
A dyadic bank, changing finite realizers, or formal contact alone cannot
replace it. Every original-prefix factor remains in the inequality.

For dilation, embed the nonconstant coefficients as
$(q_1x,\ldots,q_Dx^D)$. Let $t+\Lambda$ be the actual integral
coset with constant $h_0$, and $b_1,\ldots,b_r$ an integral basis
of its homogeneous image. Orthogonally project $t$ onto the complement
of $\operatorname{span}_{\mathbb R}\Lambda$; call this vector
$t_\perp$, and set $a=\|t_\perp\|_1$.
Let $b_i^*$ be Gram-Schmidt orthogonalizations in this order.

Reverse nearest-plane rounding of $kt$ subtracts an actual integer
combination of the $b_i$. The remainder has the form

$$
 kt_\perp+\sum_{i=1}^r\theta_i b_i^*,\qquad |\theta_i|\leq\tfrac12.
$$

Its weighted coefficient mass is at most $ka+R$, where
$R=\tfrac12\sum_i\|b_i^*\|_1$. If $a<h_0$, choosing
$k=\lfloor R/(h_0-a)\rfloor+1$ makes this strictly smaller than
$kh_0$. The constant is exactly $kh_0$; no denominator clearing or
saturation is omitted. Moreover

$$
 h+\tau<2kh_0\leq2h_0\left(1+\frac{R}{h_0-a}\right),
$$

which proves the second bank inequality with a precision valid for this new
pair. Formal contact always supplies $e=L$; any stronger value must hold
for the resulting pair or uniformly for the lattice. For a zero-dimensional homogeneous
lattice the same argument uses $R=0$ and $k=1$.

An auxiliary upper bound is $R\leq\tfrac12\sqrt{DrG}$, where
$G=\sum_i\|b_i^*\|_2^2$; Cauchy-Schwarz proves it. The stronger
Euclidean sufficient condition $D\|t_\perp\|_2^2<h_0^2$ is not
needed for the stated l1 argument.

For the binary calibration $d_j=4j+5+b_j$, $g_j=1$, the ratio of
successive positive real terms is at most $2x^9$. Therefore
$F_D\leq19683/18659$. With a fixed source, $L/D\to9/5$,
$h_0=1$, and $a\leq\theta<1$, a sufficient cofinal bound is

$$
 \limsup\frac{\log_2(1+R)}D<\frac95-\log_2 3.
$$

This last inequality is an open supplier, not a consequence of the theorem.
The nonword rational control in the linked research page has the same support
and coefficient valuations; its required dilation is too costly. Cyclic
controls also keep their original-bank root and cannot satisfy a successful
cofinal positive norm bound.
