---
name: theory/g2_divergence/L9348_common_future_minimum_conditions/_proof
title: "Price reductions and the source-pair residue"
desc: "Positive preimages and actual short common futures prove the necessary restrictions without discarding the rest of the inverse tree."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Price reductions and the source-pair residue

***

Write $\pi(x)=(\operatorname{oddpart}(x+1),v_2(x+1))$.
A common-future-closed class contains every positive preimage of each
of its members, as well as every forward iterate.

If $n$ is even, $T(n)=n/2$ has first price coordinate at most
$n/2+1<n+1$. Thus a minimum is odd. If its depth is one, then
$n=8k+1$ or $n=8k+5$. In the first case $k\ge1$, since $1\notin C$,
and

$$
T^2(n)=6k+1,\qquad
\operatorname{oddpart}(6k+2)\le3k+1<4k+1
=\operatorname{oddpart}(n+1).
$$

In the second case, the literal prefix $m=4k+2$ has price
$(4k+3,0)<(4k+3,1)=\pi(n)$, and

$$
T^3(n)=3k+2=T^2(m).
$$

Both cases contradict the minimum. Hence $e\ge2$.

If $3\mid u$, the positive odd integer $p=(2n-1)/3$ satisfies
$T(p)=n$ and $p+1=2^{e+1}(u/3)$. Its price is strictly smaller,
again a contradiction.

Finally fix the proper prefix $m=n\mathbin{\gg}1=u2^{e-1}-1$.
Its price is $(u,e-1)$. The initial odd runs give the actual states

$$
T^e(n)=3a+2,\qquad T^{e-1}(m)=a,
\qquad a=3^{e-1}u-1.
$$

The number $a$ is even. If $a\equiv2\pmod4$, the first state takes
two even steps to $(3a+2)/4$, while the second takes an even and then
an odd step to that same integer. This is an actual common future
of the unchanged originals, contradicting payment. Thus $4\mid a$.

These restrictions are not sufficient: $7$ satisfies all of them but
has a common future with $1$, whose price is smaller. The
[global minimum tests](../../../research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/ordinary_returns/minimum_information.md)
also exhibit a source satisfying them with a much longer cheaper
positive ancestor of a later state.

The proof uses positive ordinary preimages and literal prefixes.
Its source identity $T(2m+1)=3m+2$ becomes $3m+1$ on signed three
and $5m+3$ on native five, so the same merger argument is not a
native-control exclusion. No assertion is made about rational or
2-adic minima, or about a finite truncation of a common-future class.
