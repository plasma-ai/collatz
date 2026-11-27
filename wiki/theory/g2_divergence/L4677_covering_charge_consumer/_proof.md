---
name: theory/g2_divergence/L4677_covering_charge_consumer/_proof
title: Covering chains and the lower floor
desc: Exact odd-run covering intervals force a uniformly negative logarithmic increment under the stated charge inequality.
tags: []
sources: []
created: 2026-10-27T21:20:00Z
updated: 2026-10-27T21:20:00Z
---

# Covering chains and the lower floor

***

A maximal output odd run $[s,e)$ has length $l=e-s$. It witnesses
$D(y_t)>C$ exactly at the nonnegative integer times in

$$
\left(s-\frac{3l-C}{2},\ e-\frac C3\right).
$$

Before its start, the best contribution from that run is
$3l-2(s-t)$; within it, the contribution is $3(e-t)$. Later points
in the same run give smaller values. For $C\ge0$, even states cannot
witness $D>C$. The union of these intervals therefore describes the
full envelope exactly. A positive integer orbit has no infinite odd run,
since such a run would require its initial value plus one to be divisible
by every power of two.

Suppose, toward contradiction, that all sufficiently late integer times
are covered. Take a late run, and at its end $e$ choose a later run
$[s',e')$ covering $e$. Its preceding gap $h=s'-e$ and length $l$ obey

$$
l>C/3\ge l_0,\qquad h<(3l-C)/2.
$$

Apply the hypothesized interval inequality on $[e,e')$. The selected
run is counted. Any additional whole long run contributes
$-(g+\gamma)l_i+c\le0$ relative to charging all its time at rate $g$.
Discarding these nonpositive corrections gives

$$
\begin{aligned}
\log(z_{e'}/z_e)
&\le gh-\gamma l+2c\\
&\le-(\gamma-3g/2)l-gC/2+2c\\
&<-(\gamma-3g/2)C/3+2c<0.
\end{aligned}
$$

The last upper bound is a fixed negative constant. A finite run cannot
cover its own end, so the procedure yields an infinite increasing chain
of integer endpoints. Summing the fixed decreases forces $z$ to zero
along this chain, contrary to its positive lower bound. This proves the
cofinal conclusion. It does not require coverage of every real time.

The argument is geometric and works for any odd-run sequence with the
stated interpretation of depth. Its use for a particular original pair
still requires uniform constants for all the intervals in this chain.
For the positive eleven-cycle shadow, the universal prior-growth
comparison fails by $3^{39}>2^{55}$, while the constant-three comparison
passes by $3^{123}<2^{220}$. Those comparisons do not provide the
missing interval inequality.
