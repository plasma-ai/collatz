---
name: theory/g1_tower/L3492_two_lift_body_reduction/_proof
title: Two actual lifts retain half the quotient-body area — proof
desc: |
  Complete author-recorded argument with explicit hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Two actual lifts retain half the quotient-body area — proof

Choose $u,v\in B_K$ maximizing $\delta=|\det(u,v)|$. Compactness gives a maximum and the interior makes it positive. For a rational polygon, linearity in each variable allows maximizing at vertices. The vectors are rational, have gauge one, and have rational norm-minimizing coefficient lifts by [[theory/g1_tower/L3491_quotient_body_certificate/_index|L3491]].

Write any $z\in B_K$ as $z=au+bv$. Maximality gives
$|a|=|\det(z,v)|/\delta\le1$ and $|b|=|\det(u,z)|/\delta\le1$. Convexity and symmetry give the inner diamond. Its area is $2\delta$; the outer parallelogram has area $4\delta$. The geometric gain is proportional to the square root of area, so replacing the body by this diamond loses at most $\sqrt2$, or half a binary bit. Root exclusion at the enlarged radius remains a separate obligation: the full-body barrier need not imply the diamond barrier. This is a finite reduction; it does not bound the two lifts on a growing H1 family.

For a full kernel basis let $R$ be its matrix after weighting coefficient columns, and let $Y_i$ be its evaluated image rows. A coefficient row is $x=tR$. Since $R$ has full row rank,

$$
t^\mathsf T=(RR^\mathsf T)^{-1}R x^\mathsf T.
$$

Writing $D=(RR^\mathsf T)^{-1}R$ therefore gives
$\sum_i w_i|t_i|\le C\|x\|_1$, with the displayed exact $C$. Each $Y_i/w_i$ has an actual unit lift. Conversely the image of $x$ is a linear combination of those unit images with total absolute coefficient at most $C\|x\|_1$. Hence $Q\subset B_K\subset C Q$. This argument includes the full zero-image fiber. Integer basis reduction only changes the basis; no asymptotic quality of that basis is assumed.

For any independent unit images $u,v$, the coordinate functionals are

$$
a(z)=\frac{\det(z,v)}{\det(u,v)},\qquad
b(z)=\frac{\det(u,z)}{\det(u,v)}.
$$

Their values on $Y_i$ give column vectors $s_a,s_b$. The ambient extensions

$$
R^\mathsf T(RR^\mathsf T)^{-1}s_a,
\qquad R^\mathsf T(RR^\mathsf T)^{-1}s_b
$$

agree with the functionals on the coefficient subspace. Their $\ell^\infty$ norms $\beta_a,\beta_b$ imply $|a(z)|\le\beta_a$, $|b(z)|\le\beta_b$ on $B_K$. The area bound follows. Upward rational rounding of these norms preserves the bound.

There is also an independent outer polygon. With $\theta=2/3$ and $h_m=[q^m]f^2$, the unrestricted $A_1$ coefficient at position $i$ has unit image $(1,F_{L-i})$. A unit $C_i$ has image $(0,-2h_{L-i}\theta^{L-i})$: the truncated coefficients of $(3q-2)q^if^2$ telescope on evaluation. Thus

$$
B_K\subset O=\operatorname{conv}\{\pm(1,F_0),\pm(1,F_L),(0,\pm U)\},
\quad U=\max_{1\le m\le L}2h_m\theta^m.
$$

For the signed $p$ map replace $1$ by $e$ and $\theta$ by $2/p$. If $R_Q,R_O$ are the minima of their gauges on forbidden lattice rays, then

$$
R_K\ge\max(R_Q/C,R_O),\qquad
\operatorname{area}(Q)\le\operatorname{area}(B_K)
\le\min(C^2\operatorname{area}(Q),\operatorname{area}(O)).
$$

An outer support box provides another lower bound for $R_K$. Comparing rational squares against $4\det(\Lambda)/\operatorname{area}(Q)$ certifies the strict root barrier. Every denominator is retained. The six exact polygon tests recover both maximum-determinant lifts by separate fiber minimization; the complete-block tests use the support extensions without assuming the inner hull is the whole body.
