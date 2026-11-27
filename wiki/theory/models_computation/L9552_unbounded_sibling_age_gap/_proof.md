---
name: theory/models_computation/L9552_unbounded_sibling_age_gap/_proof
desc: "Full maximal dyadic escaping forests have arbitrarily unequal native sibling heights while their local height ratio stays bounded."
tags: []
sources: []
created: 2026-10-28T08:50:00Z
updated: 2026-10-28T08:50:00Z
---

# theory/models_computation/L9552_unbounded_sibling_age_gap/_proof

Put $v=32\cdot3^n-1$ and $u=96\cdot3^n-2=3v+1$.
Then $v$ is odd, $u$ is even, and
$T(v)=T(u)=(3v+1)/2$. By definition $u<Y\le2u$.
The even value $u\equiv1\pmod3$ has no odd native predecessor,
and $2u\ge Y$ excludes its even predecessor. Thus it is a leaf
whenever it belongs to the escaping forest.

Consider the explicit positive path

$$x_i=2^{n+5-i}3^i-1,\qquad 0\le i\le n+5.$$

For $i<n+5$, $x_i$ is odd and $T(x_i)=x_{i+1}$. The path is
strictly increasing, $x_n=v$, and all values through $x_n$ are
below $Y$. Its final value is $243\cdot3^n-1>2u\ge Y$.
Thus $v$ escapes and has at least $n$ predecessor edges below $Y$.
The common image makes $u$ escape too, proving its height is zero.
The ratios satisfy $Y>u=3v+1>3v$ and
$Y\le6v+2<7v$.

As $n$ tends to infinity, these dyadic cuts tend to infinity and the
height imbalance is unbounded. Therefore a positive fixed-fraction
comparison, even with a fixed additive allowance, is impossible.
In particular a charge bounded uniformly for $3<Y/v<7$ cannot pay
this imbalance.

The source of the exhibited chain is $2^{n+5}-1$, so a budget
proportional to its logarithm can pay this example. Neither an allowance
proportional to $\log Y$ nor the global image-pressure hypothesis is
refuted. The construction uses actual positive integers and all native
guards; it creates no cycle or divergence claim for a control map.
