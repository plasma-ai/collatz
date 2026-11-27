---
name: theory/g0_cycles/L2064_constant_height_fixed_winding_divisor/_proof
desc: "Proof of L2064: A fixed odd return with repeated normal windings has an ordinary-sum divisor bounded independently of the winding count."
tags: []
sources: []
created: 2026-10-26T20:00:00Z
updated: 2026-10-26T20:00:00Z
---

# theory/g0_cycles/L2064_constant_height_fixed_winding_divisor/_proof

***

For a positive exponent word $e=(e_0,\ldots,e_{r-1})$, write
$\rho(e)=\sum_{j<r}3^{r-1-j}2^{e_0+\cdots+e_{j-1}}$.
Direct affine composition gives its unsigned sum numerator $d\rho(e)$.
A normal closed word $C$ fixes $U=u$. The normal equations give
$U'=\alpha U-dc\rho(C)/q$ and
$\sigma'=\alpha\sigma+d\rho(C)/q$. Eliminating the numerator using
$U'=u$ shows that the sum map has fixed point $-u/c$. Its $m$-fold iterate is

$$\sigma\longmapsto\alpha^m\sigma-(1-\alpha^m)u/c.$$

Following this by $P$ and imposing closure yields

$$c(Q-N\alpha^m)\sigma_m=cR-N(1-\alpha^m)u.$$

Adding $(Q-N\alpha^m)u$ gives

$$c\sigma_m+u=\frac{[cR+(Q-N)u]q^m}{Qq^m-Nn^m}
              =\frac{A_0q^m}{D_m}.\tag{1}$$

The sum of a positive $3x+d$ source closes with a strictly positive affine
numerator, so $D_m>0$. By
[[theory/g0_cycles/L2063_constant_height_contracting_lattice_reduction/_index|L2063's coupled coordinate]],
the left side of (1) is positive when $X>Y$. Thus $A_0\le0$ excludes the
source. For an integer source, $S_m=h\sigma_m$ is integral and
$h(c\sigma_m+u)=cS_m+hu$ is integral. Consequently
$D_m\mid hA_0q^m$. Since $D_m$ is odd and $q$ a power of two,

$$D_m\mid hA_0.\tag{2}$$

This is necessary only; no sufficiency modulo $c$ is claimed.

If $\alpha<1$, then $q>n$ and

$$D_{m+1}=qD_m+Nn^m(q-n)>qD_m$$

once $D_m>0$. Positive divisors of the fixed positive integer $hA_0$ are
bounded, so only finitely many $m$ survive (2). If $\alpha>1$, positivity
already requires $(N/Q)\alpha^m<1$ and bounds $m$. A nonempty word has
$\alpha\ne1$, because a positive power of three cannot equal a positive
power of two.

The constant on the right of (2) depends on the *entire remaining word*
$P$. Other winding counts can change $P$ and hence $A_0$. Applying this
lemma separately to several windings does not produce a common bound.


**Verification record.** Author-recorded argument and exact author checks; no independent review.
