---
name: theory/g2_divergence/L4515_inverse_price_telescope/_proof
title: "An exact inverse-price budget \u2014 proof"
desc: "A positive affine potential charges every inverse step and bounds all visits below a fixed source-price ceiling, including returns after expensive excursions."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# An exact inverse-price budget — proof

***

This proves [[theory/g2_divergence/L4515_inverse_price_telescope/_index|L4515]] at author standing.


For an inverse even step, direct substitution gives

$$
\frac{4z+1}{\lambda}-\frac{8z+1}{2\lambda}
=\frac1{2\lambda}=\frac1{\lambda'}.
$$

For an inverse odd step it gives

$$
\frac{4z+1}{\lambda}
-\frac{4(2z-1)/3+1}{2\lambda/3}
=\frac3{2\lambda}=\frac1{\lambda'}.
$$

Summing proves the identity. The remaining potential is positive, which
gives the strict bound. Every vertex with $\lambda_i\le\theta$
contributes at least $1/\theta$. An infinite path therefore has only
finitely many visits to each bounded price interval, proving
$\lambda_i\to\infty$. This does not require a divergent forward
target or exclude revisiting the same integer at different prices.

For the source bound put $K_n(t)=(x_t+1)/P_n(t)$. Along a positive
ternary forward orbit, $K$ is constant on an odd step and increases
by $1/(2P_{\mathrm{next}})$ on an even step. It starts at $n+1$.
Thus the actual word $T^r(m)=y$ gives

$$
m+1\le\frac{y+1}{P_m(r)}
=C\frac{y+1}{\lambda_0}\le C K_n(t).
$$

Also $4y+1<4(y+1)\le4a(x_t+1)$ proves
$\Phi(y,\lambda_0)<4K_n(t)$. If $K_n(t)\le K$ and
$C\le\theta$, every paid source is an ordinary integer at most
$\theta K-1$. The finite set conclusion uses ordinary integrality;
the telescope itself holds even for positive real inverse paths.

The bound counts visits along a given branch. It neither forces an
affordable ancestor nor bounds the length of an excursion before one.
For example the literal word
`111111101101110001011110010` takes $m=1053000319$ to
$y=3039493405=B(T^9(1339440543))$. Starting at price $37179/16384$,
its backward path reaches price $51/2$ at integer $34155733832$,
then ends at $139264/177147<1$. A small pathwise price cutoff would
discard this successful path. It need not discard every successful
path for the same source.

For the positive $1,2$ cycle, forty inverse turns give price
$(4/3)^{40}$ and reciprocal-price sum $5(1-(3/4)^{40})$.
Thus the theorem correctly permits positive cycles. For $5x+1$ the
same calculation has potential $(8z+1)/\lambda$, so no ternary orbit
exclusion follows from the budget alone. For $3x-1$ the corresponding
potential is $(1-4z)/\lambda$, which is negative on positive integers
and supplies no positive bound of this form.
