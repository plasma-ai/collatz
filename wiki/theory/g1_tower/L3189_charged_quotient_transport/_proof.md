---
name: theory/g1_tower/L3189_charged_quotient_transport/_proof
desc: A norm-preserving shift followed by a zero-image discrepancy correction proves the charged bound.
tags: []
sources: []
created: 2026-10-26T18:10:00Z
updated: 2026-10-26T18:10:00Z
---

# theory/g1_tower/L3189_charged_quotient_transport/_proof

***

Because $N>n$, $P$ determines $B$ uniquely; thus $D_n$ is a norm on
$E(n,N)$. Direct substitution gives

$$3^{n+1}\frac\theta2(P(\theta),B(\theta))
  =3^n(P(\theta),B(\theta)),$$

and the shifted coefficient $p_i/2$ has weight
$2^{i+1}3^{n-i}$, preserving $D_n$. Cancellation order rises by one.
This proves free transport to $E_0$ and, when $\delta J=0$, directly to
$E_1=E(n+1,N+2)$.

Otherwise assume the stated zero-image correction exists. Norm coercivity
gives a minimizer $u$ of cost $R$ on the closed affine slice
$\pi(u)=0,\delta(u)=1$. Likewise an old image $z$ has an optimal lift
$r$ with $D_n(r)=h_{n,N}(z)$. The row

$$r'=Jr-\delta(Jr)u$$

has image $z$ and zero discrepancy, so is in $E_1$. Therefore

$$
h_{n+1,N+2}(z)\le D_{n+1}(r')
\le h_{n,N}(z)+|\delta(Jr)|R
\le(1+WR)h_{n,N}(z).
$$

These finite-dimensional rational polyhedral optimizations have rational
optima: express the norm by finitely many rational linear inequalities
and solve the active equations of a minimum face. No small integral lift
is presumed; clearing a rational lift changes its content as well.

Finally, if the correction does not exist, $\delta$ vanishes on
$\ker(\pi|E_0)$. It then factors as a functional on the image. When
that image has rank two and $\delta$ is nonzero, imposing $\delta=0$
restricts it to a line. This contradicts the assumed rank two of the
image of $E_1$, proving the final assertion.

The argument is valid with $\theta=2/a$ and weights $2^ia^{n-i}$ for
the control multipliers as well. It contains no H1 occurrence or height
input, and supplies no uncharged accumulation of its losses.
