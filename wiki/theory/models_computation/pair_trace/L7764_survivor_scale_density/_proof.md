---
name: theory/models_computation/pair_trace/L7764_survivor_scale_density/_proof
desc: "An infinite coefficient survivor forces logarithmically many ordinary survivor sources and a survivor in every sufficiently large multiplicative band."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# theory/models_computation/pair_trace/L7764_survivor_scale_density/_proof

***

Write $x_u=T^u(m)$, $\lambda_u=3^{o_u}/2^u$ and
$x_u+1=\lambda_u\Gamma_u$. On an infinite survivor, L7756 gives
$\lambda_u\to\infty$ and $\Gamma_u\uparrow\Gamma_\infty<\infty$.
Coefficient values at distinct times are distinct: equality would
give a nontrivial equality between a power of two and a power of three.

Let $u_0=0$ and recursively choose $u_{i+1}$ to minimize $\lambda_u$
over $u>u_i$. These minima exist because $\lambda_u\to\infty$.
The first value is the global minimum, and every chosen value is the
minimum of its own future. Consequently

$$
1<\frac{\lambda_{u_{i+1}}}{\lambda_{u_i}}\le\frac32.
$$

Indeed, the next edge at a future minimum must be odd, since an even
edge would halve the coefficient. Its next coefficient is therefore
$3\lambda_{u_i}/2$, an available competitor for the next minimum.
Starting the actual orbit at $z_i=x_{u_i}$ gives coefficient
$\lambda_{u_i+v}/\lambda_{u_i}\ge1$ for every $v$, so each $z_i$
is an ordinary survivor source. Moreover

$$
z_i+1=\lambda_{u_i}\Gamma_{u_i}
\le\Gamma_\infty(3/2)^i,\qquad
\frac{z_{i+1}+1}{z_i+1}
\le\frac32\frac{\Gamma_\infty}{\Gamma_{u_i}}.
$$

The $z_i$ are strictly increasing and tend to infinity. Counting indices
from zero through the stated floor proves the lower bound for $E(X)$.
For $c>3/2$, successive ratios $z_{i+1}/z_i$ are eventually less than
$c$. The first $z_i>X$ then lies in $(X,cX]$ for all sufficiently large
$X$. In particular no sufficiently large dyadic band is empty.

If a survivor exists the count implies
$\liminf E(X)/\log X\ge1/\log(3/2)$. If none exists, $E(X)=0$.
The equivalence with L529 follows from L6001. It uses the all-source
bridge, not the false assertion that every divergent starting point
itself has infinite coefficient stopping time.

The plus sign and positivity matter. On the $3x-1$ cycle $5,7,10$,
the analogous shifted carry tends to zero while the coefficient grows;
the increasing positive $\Gamma_u$ used above is unavailable.
