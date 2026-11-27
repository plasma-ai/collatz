---
name: theory/g1_tower/L3466_released_quotient_capture/_proof
desc: Two explicit released lifts bound the area, while an integer bank ray stays bounded and every off-bank row grows exponentially.
tags: []
sources: []
created: 2026-10-27T20:00:00Z
updated: 2026-10-27T20:19:35Z
---

# theory/g1_tower/L3466_released_quotient_capture/_proof

***

Put $x=2/3$ and $r_D=\sum_{i=0}^D c_i x^i$. Evaluate a contact pair as
$(A,B)=(3^DP(x),3^DQ(x))$. Its coefficient cost is

$$
 C(P,Q)=\sum_{i=0}^D2^i3^{D-i}(a|p_i|+b|q_i|).
$$

The squared quotient Euclidean norm is the minimum squared weighted
coefficient two-norm over real contact lifts. On rational evaluations,
rational contact lifts have the same infimum by density in their
rational affine fiber. In dimension $2D+2$,
$C_{\mathbb R}(v)\le\sqrt{2D+2}\|v\|_{H_D}$.
At contact $D+1$, the pairs

$$
 U_0=(\Phi_{\le D},1)/3^D,\qquad
 U_D=(c_0X^D,X^D)/2^D
$$

have evaluations $(r_D,1),(c_0,1)$ and costs
$C_0=ar_D+b$, $C_1=ac_0+b$. They are independent once $D\ge j$.
Their Gram determinant gives

$$
 \sqrt{\det H_D}\le\frac{C_0C_1}{r_D-c_0}
 =C_1\left(a+\frac{C_1}{r_D-c_0}\right)
 \le C_1(a+C_1/\delta).
$$

This is an explicit coefficient-lift estimate. No covolume-to-covering
inference is made. Let $j_0$ attain
$\gamma=\min_{i\ge1,c_i\ne0}v_2(c_i)$. L3460 gives, for $D\ge j_0$,
common precision $e_D=D+1+\gamma$ and relative image index
$\iota_D=\operatorname{odd}(\gcd(c_1,\ldots,c_D))
\le\operatorname{odd}(c_{j_0})$. The stated margin therefore grows
exponentially even after division by $D+1$.

Now suppose the dyadic value is the fixed integer $f<0$. The combination
$z_0U_0+z_DU_D$, where

$$
 z_0=\frac{f-c_0}{r_D-c_0},\qquad
 z_D=\frac{r_D-f}{r_D-c_0},
$$

lifts $(f,1)$. Its cost is at most

$$
 C_f=C_1+|f-c_0|(a+2C_1/\delta),
$$

uniformly in $D$. Write $\Lambda_D$ for the actual integral image and
$\Gamma_{e_D}(f)=\{(A,B)\in\mathbb Z^2:A-fB\equiv0\pmod{2^{e_D}}\}$.
The order $\mu_D$ of $(f,1)$ in $\Gamma_{e_D}(f)/\Lambda_D$ divides
$\iota_D$. Thus $\mu_D(f,1)$ is a nonzero image row with uniformly
bounded quotient norm.

For an off-bank image row, actual source congruence instead gives
$|A-fB|\ge2^{e_D}$. Every lift obeys
$a|A|+b|B|\le C(P,Q)$, whence

$$
 \|v\|_{H_D}\ge
 \frac{2^{e_D}}{\sqrt{2D+2}\max(1/a,|f|/b)}\longrightarrow\infty.
$$

Eventually every shortest image row is captured. Integer $f$ enters in
the lattice bank row and its congruence; the area bound itself uses no
integer realization or H1 hypothesis. Cyclic integer banks are consistent
with, and illustrate, this conclusion. Neither captured minima nor this
area estimate excludes the integer orbit.
