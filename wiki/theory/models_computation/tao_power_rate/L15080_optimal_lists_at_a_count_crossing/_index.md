---
name: theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing
desc: |
  With c missing parities, the least list size for
  asymptotically complete recovery at a first crossing
  is ceil(2^(c+1)/3). The success law uses a restricted
  offset density.
tags: []
sources: []
id: L15080
statement: |
  For T(2u)=u,T(2u+1)=3u+2 choose x uniformly through
  2^m. Take H_i=m-i+log2(3)J_i(x) and h the first i with
  H_i<=r, J the odd count. Let r,m-r tend to infinity.
  Given h and the b=r-c parities starting at h, where
  0<=c<=r, recover T^h x in a list of s guesses. For
  fixed c,s the greatest success is R_(c,s)(2^b)+o(1)
  in the notation below. It tends to one iff
  s>=ceil(2^(c+1)/3). If c tends to infinity and
  s/2^c tends to alpha in [0,1], success tends to the
  integrated top mass (2), reaching one iff alpha>=2/3.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13790, L14506, L15052]
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing/_proof|_proof]]: Restart shortly before the crossing. At a fixed
total reverse the word, retaining the tests on all
earlier heights. Sum the largest masses in a row.

***

**Knowledge of the crossing date leaves a precise
distinction between keeping every bit and missing just one.**

## Statement

Choose a uniform $x$ in $[1,2^m]$. On the positive
shortcut $T(2a)=a,T(2a+1)=3a+2$ count odd departures
before date $i$ by $J_i$. Put $\theta=\log_2 3$,
$\gamma=1-\theta/2$ and
$$
 H_i=m-i+\theta J_i,\qquad h=\min\{i:H_i\le r\}.
$$
If $h$ is infinite all guesses fail. Let $r,m-r$ tend
to infinity through integers. The data are $h$ and
the $b=r-c$ parities starting at $h$, for $0\le c\le r$.
A list has size at most $s\ge1$. Its target is $T^h x$.

For independent fair bits, let $B_l$ count the ones
through position $l$ and $t_j$ be the position of the
$j$th one. Define $g_v$ for $0\le v<1$ by
$$
 g_v\,d\lambda=\Pr\{\sum_{j\ge1}3^{j-1}2^{-t_j}\in\cdot,\
               l-\theta B_l>v\text{ for all }l\ge1\},
$$
with Haar probability $\lambda$ on $\mathbb Z_3$.
Let $L_s$ sum the largest $s$ entries, padding with zeros.
Put $N=2^c$. For a ternary unit $u$ let
$$
 R_{c,s}(u)=\frac1\gamma\int_0^1\frac{2^v}N\int_0^1\int
  L_s\big(g_v(z+iu):i\ge0,\ i+t\le N2^{-v}\big)
             \,d\lambda(z)\,dt\,dv. \tag{1}
$$
For fixed $c,s$, this is continuous in $u$. Optimal
success equals $R_{c,s}(2^b)+o(1)$. The profile is one
for $s\ge\lceil2N/3\rceil$ and bounded away from one
otherwise.

For $c\to\infty$ and $s/N\to\alpha\in[0,1]$ the optimal
success tends to
$$
 \frac1\gamma\int_0^1 G_v(2^v\alpha)\,dv,\qquad
 G_v(t)=\sup_{\lambda(E)\le t}\int_E g_v\,d\lambda. \tag{2}
$$
This grows strictly from zero to one on $[0,2/3]$
and equals one thereafter.

## Standing

See [[research/g2_divergence/observing_escape|Short parity words after a count threshold]]
for the two extreme cases. Here L13790 gives the restart,
L14506 the density and L15052 the comparison given a total.

## How to verify

Compare `ph_site_lists` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Check that the count is determined by the date, whereas
the finite binary class alone does not guarantee a site
below $2^r$ or a site prime to three.

## Roadmap

The formula describes a site at a moving date.
It gives no upper bound on the number of exceptional
orbits that avoid one.
