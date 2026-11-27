---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/edge_dips
title: "Polynomial dips and completion-tail obligations"
desc: "A nonexact edge forces a polynomially small input or an interior output dip, but reciprocal summability alone cannot turn that dip into a paid descent."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:33:01Z
---

# Polynomial dips and completion-tail obligations

***

Use the finite positive palette notation of
[[theory/g2_divergence/L9333_pointwise_transport_variation/_index|L9333]].
For one input edge let $X=x+1$, $\mu=3^e/2$, $\lambda=3^q/2^k$,
$R=\lambda a/(a'\mu)$, and let $E\ge0$ be its total shifted output
deposit. The exact endpoint equation is

$$
(R-1)a'\mu X=a'(1-e)/2+\beta'-\lambda\beta-E. \tag{1}
$$

For unit slope ratios L328 supplies
$|\log R|\ge c(k+2)^{-\kappa}$ at nonexact edges, with
$\kappa=133/10$. For a general fixed rational palette the same conclusions
below require an appropriate fixed-rational logarithmic-form lower bound;
no such additional source theorem is derived here.

If $R>1$, positivity gives $\lambda Y\le Y'$. For large $X$, the two
palette evaluations at the endpoints yield $R\le1+C/X$, so $\lambda$
and the nondeposit terms in (1) are bounded. Thus
$X\le C(k+2)^\kappa$. If $R<1$ and this input bound fails, the local
logarithmic balance gives

$$
\log G^y=-\log R+\log G^x+\log\eta'-\log\eta
\ge c'(k+2)^{-\kappa}.
$$

Here the boundary logarithms are $O(1/X)$, including at the next input
state, and $\log G^x\ge0$. Since
$\log G^y\le\sum_{\text{output even }j}1/(y_j+1)$, some interior
even output state satisfies $y_j+1\le C(k+2)^{\kappa+1}$.
For $k=0$, a nonexact equation fixes the input to one of finitely many
values and cannot occur on a divergent tail.

This is a polynomial input-or-output-dip alternative. It does not bound
the output advance. A dip to $z$ gives a reciprocal tail at least
$1/(z+1)$, whereas excluding a nonexact edge needs a sufficiently small
upper bound on that tail. Restarting at the dip loses the original source
price unless that price is separately proved. L9333's summable-error repair
avoids this mistaken upper bound, but still allows sparse long edges.

There is also a completion obstruction to the canonical same-clock
half-source. With $m=(n-1)/2$, write

$$
X_t=A_tY_t+C_t,\quad A_t=2\,3^{O_x(t)-O_y(t)},\qquad
\frac{C_t}{X_t}=1-2\frac{H_y(t)}{H_x(t)}.
$$

When both completions are finite, bounded $C_t$ on cofinal divergent cuts
requires $K_x=2K_y$. That equality alone gives only $C_t=o(X_t)$, since

$$
C_t=P_x(t)\{2[K_y-H_y(t)]-[K_x-H_x(t)]\}.
$$

An uncancelled completion tail can grow after multiplication by $P_x$.
This is the exact missing tail cancellation, not a finite-palette result.

A proposed weighted floor $\sum_t(t+1)^A/(x_t+1)<\infty$ with
$A>\kappa$, imposed on both orbits and combined with two-sided comparable
linear clocks, would force error tails below the available logarithmic-form
scale and eliminate late bad edges. Only the unweighted reciprocal floor is
consumed here. Counts of orbit values in dyadic value intervals control a
running maximum rather than the current value after an excursion. A bound on
one uninterrupted visit does not control the number of separated visits.
The weighted floor and the needed temporal estimate remain unproved.

The [future-minimum estimate](future_floor.md) uses the quantitative
GT census to give an upper tail in terms of the minimum of the whole
remaining orbit. L9340 obtains a nonexact clock lower bound from it.
That repairs the upper-tail input at a different interface: a comparison
between the actual future minimum and the current cut is still required.
The fixed source 27 and the scalar clock controls there show why shallow
depth and a linear total clock do not supply that comparison by themselves.

The identities transport to $x+c/(q-2)$ for the cousin maps. Negative signed
deposits change the one-sided dip argument. Neither the identities nor the
positive-quinary analogue supplies the additional positive-three arithmetic
needed for an ordinary coasting exclusion.
