---
name: theory/models_computation/pair_trace/L10699_finite_depth_complete_density_bounds/_proof
desc: "Both ordered density bounds hold at every positive scale through depth fourteen, with all companion tails included."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/models_computation/pair_trace/L10699_finite_depth_complete_density_bounds/_proof

***

This author-recorded proof has a finite computation, with every unbounded
source and scale tail handled analytically. Use L10696's root $A_n,F_n$.

For fixed $0\le n\le14$, put $Q=3^{n+1}$ and $L=3\cdot2^n$. The canonical
phases have exact common-denominator numerators
$r_j=x_n(j)3^{n-o_n(j)}$, so $\theta_n(j)=Lr_j/Q$. Each source weight
is bounded above on a $2^{-48}$ rational grid using its integer fourth root.
The sorted scan certifies $A_n(\theta_j)/\theta_j\le1/2$ at every
first-period atom. Later periods give ratios

$$
\frac{kW+W_{\le j}}{kL+\theta_j},\qquad W=(a+b)^n,
$$

which are convex combinations of the first-period ratio and
$W/L=\kappa^n/3\le1/3$. Between atoms the ratio decreases; below the first
atom it is zero. This proves $A_n(z)\le z/2$ for every $z>0$ at each
certified depth. The scan covers exactly $\sum_{n=0}^{14}2^n=32767$ prefixes.

For $zF_n(z)$, between consecutive atoms the function is $C/z+Dz$ with
$C,D\ge0$, hence convex. It suffices to test atom endpoints. The certificate
checks the first twelve periods, a total of 393204 endpoints. The future
reciprocal-square sum is bounded by its first 21 terms and the integral from
the last included argument to infinity; every term is rounded upward on the
same grid. Integer comparisons certify $zF_n(z)\le7/10$ at these endpoints.

It remains to cover all larger scales. The initial discrepancy satisfies
$\Delta_0\le1$, so its integral form in L10696 gives $G_0\le1$.
The positive discrepancy recursion gives $G_n\le(a+b)^n=W$. Thus for
$z\ge12L$,

$$
zF_n(z)\le\frac23\kappa^n+\frac Wz
\le\left(\frac23+\frac1{36}\right)\kappa^n
\le\frac{25}{36}<\frac7{10}.
$$

Below the first atom $zF_n(z)$ is increasing from zero. This covers all
positive real scales and all ordinary companion sources. It proves no
induction in $n$. The exact evidence runs the integer comparisons under
`python -O`; no cached success or floating approximation is used.
