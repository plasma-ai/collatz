---
name: theory/models_computation/burst_compression/L9969_boundary_divisibility_implies_row_divisibility/_refutation
title: "Boundary determinant divisibility permits division of the lifted rows: refutation"
desc: "Exact argument, controls, and scope of the stated proposition."
tags: []
sources: []
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:00:00Z
---

# Boundary determinant divisibility permits division of the lifted rows: refutation

***

The claim is false in the actual zero-word kernel. Use the Gaussian
rows from [[theory/models_computation/burst_compression/L9962_paid_constant_and_edge_ghosts/_index|L9962 for explicit integral representatives]] and
put $R=B_0$, $B=B_1$. Define a depth-two row by

$$W_j=(-1)^jY^{n+1-j}\genfrac{[}{]}{0pt}{}{n+1}{j}_Y
\quad(0\le j\le n+1),$$

with the remaining coordinates zero. The Gaussian product identity shows
that it satisfies the equations with row indices $0,\ldots,n$:
after a common power is removed the sum is
$\prod_{a=0}^n(1-Y^{a-i})$, which vanishes for each such $i$.
For $n\ge3$, the padded last coordinate of $W$ is zero. Thus $SW$ is
an original kernel row with $\beta(SW)=0$.

Set $\ell=8n+3$ and $U=Y^\ell B+SW$. The Gaussian rows have
$R_0=1$, $B_0=0$ and $\operatorname{ord}_Y\Delta(R,B)=0$.
Hence $\Delta(R,U)=Y^\ell\Delta(R,B)$ has order $\ell$.
But one of the boundary-adjugate rows is
$R_0U-U_0R=U$, whose coordinate $n+2$ has constant term
$(-1)^{n+1}$. It is not divisible even by $Y$.

These rows are primitive and integral. Their degrees are at most
$n^2+8n+3$ and coordinate coefficient sums at most $3\cdot2^n$;
the complete ternary surplus therefore tends to infinity. The defect
is not a hidden rational denominator or an unpaid example.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] checks $n=3,4,6,8$, obtaining determinant valuations
$81,105,153,201$ respectively.

Subtracting the actual row $SW$ and then dividing by $Y^\ell$ recovers
$B$ exactly and cheaply. In a general instance this repair requires an
integral polynomial representative in $\ker\beta$ matching the needed
jets, with its degree and height paid. Small quotient data or a formal
section gives no such representative bound.
