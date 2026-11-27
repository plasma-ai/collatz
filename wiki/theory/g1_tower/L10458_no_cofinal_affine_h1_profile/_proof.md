---
name: theory/g1_tower/L10458_no_cofinal_affine_h1_profile/_proof
title: Proof of formal H1 can exclude even cofinal changing straight profiles
desc: A dyadically alternating cumulative even count forces linear error at every sufficiently large original-prefix cutoff.
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# Proof of formal H1 can exclude even cofinal changing straight profiles

This proves [[theory/g1_tower/L10458_no_cofinal_affine_h1_profile/_index|L10458]] at author standing.
The cumulative function has slopes between $1/8$ and $3/8$, except
on the initial bounded interval. Hence $r_i\geq1$ and
$r_i\leq3d_{i+1}/8+1$. Put $t_i$ at the start of odd run $i$ and
$B_i=3d_i-2t_i$. Then
$$
 B_{i+1}-B_i=3(d_{i+1}-d_i)-2(d_i+r_i)<0.
$$
Indeed $3(2i+9)-2(i+4)^2<0$ for $i\geq0$, even before the
strictly negative contribution from $r_i$. Also
$3d_{i+1}>2r_i$, so the next anchor strictly dominates every
intervening even time.

In an odd run, the score at displacement $s$ is $B_i-5s$.
Subsequent positions of that run have smaller scores; the maximum
later anchor score is $B_{i+1}$. Thus every pd position there has depth
at least
$$
 \frac{3d_i-2r_i+3(d_{i+1}-d_i)}5
 =\frac{3d_{i+1}-2r_i}5\longrightarrow\infty.
$$
Elapsed times have order $i^3$ while depths have order $i^2$, so
$B_i\to-\infty$ and all future maxima are attained. This proves the
full positional condition, not merely a condition on selected anchors.
Here pd means that the present score is maximal over all future times,
as in the formal-word convention of
[[theory/g1_tower/L10452_formal_h1_oscillating_profile/_index|the positional H1 construction]].

At consecutive dyadic boundaries $u=2^{k-1}$ and $v=2^k$, summing
the alternating geometric intervals gives
$$
 |H(v)-2H(u)|=v/12+O(1).
$$
Let $s,t$ be support positions immediately below $u,v$. Since
$S_i$ has order $i^3$ and its gaps have order $i^2$,
$s=u+O(v^{2/3})$, $t=v+O(v^{2/3})$. Consequently
$$
 \frac{|tH(s)-sH(t)|}{s+t}=v/36+O(v^{2/3}).
$$
For every $\beta$, this is a lower bound for
$\max(|H(s)-\beta s|,|H(t)-\beta t|)$, by the triangle inequality
applied after eliminating $\beta$. Given any large $X$, choose
$v\leq X<2v$. Both samples lie in the prefix, and the lower bound
is at least $X/72-O(X^{2/3})$. It is uniform in $\beta$.
A fixed finite change of source adds only bounded translations to
these count coordinates and cannot remove the bound.

Finally $H(S_i)\leq3S_i/8$ and $r_i=O(i^2)=o(S_i)$.
The multiplier logarithm is
$(\log_2(3/2)-3/8)S_i+o(S_i)$ or larger; its coefficient is positive.
The same inequality makes the positive real exit series converge.
These are formal-word conclusions and do not produce an infinite
ordinary positive integer source.
