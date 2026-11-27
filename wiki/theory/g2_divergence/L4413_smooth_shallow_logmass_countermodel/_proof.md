---
name: theory/g2_divergence/L4413_smooth_shallow_logmass_countermodel/_proof
title: The quadratic tape and its exact fourth moment
desc: Equality of the time and spatial pair sums forces equality of unordered pairs, giving a logarithmic-mass lower bound despite spatial smoothness.
tags: []
sources: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:40:00Z
---

# The quadratic tape and its exact fourth moment

For [[theory/g2_divergence/L4413_smooth_shallow_logmass_countermodel/_index|the
stated tape]], x_t+1=2(2(t+5)^2+1) has valuation exactly one.
Every time therefore satisfies the full pd inequality with depth
one. The terms strictly increase, and

$$
x_{t+\ell}-x_t=8\ell(t+5)+4\ell^2\longrightarrow\infty
$$

for every fixed ell>=1. With a=t+5>=5, the height inequality is

$$
3(x_t+1)-2(x_{t+1}+1)=4a^2-16a-6>0.
$$

For each fixed |s|<1, every spatial angular derivative is
uniformly absolutely summable, since its coefficients are
bounded by a fixed power of t times |s|^t. This proves smoothness
on the full spatial circle.

Time and space orthogonality give integral |F_N|^2=N. A
contribution to the fourth moment has indices i,j,k,l with

$$
i+j=k+l,\qquad x_i+x_j=x_k+x_l.
$$

The first equality cancels the linear terms in the second,
giving i^2+j^2=k^2+l^2. Thus ij=kl and the unordered pairs
{i,j} and {k,l} agree. There are N repeated pairs and
four contributions for each of the N(N-1)/2 distinct pairs:

$$
\int |F_N|^4=N+4\binom N2=2N^2-N.
$$

For Y=|F_N|^2, Cauchy-Schwarz on {Y>=N/2} gives that set
measure at least N^2/(4 integral Y^2)>=1/8. Consequently

$$
M_N\geq\frac18\log(1+N/2)\longrightarrow\infty.
$$

The first successor is 145, while (3*101+1)/2=152. Hence the
tape fails exact Collatz forcing immediately. Its parity trace
is -1/(1-s), regular away from one; this does not contradict
L4270, whose boundedness conclusion requires an actual orbit.
