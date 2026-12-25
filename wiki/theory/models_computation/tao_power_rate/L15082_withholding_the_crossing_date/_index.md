---
name: theory/models_computation/tao_power_rate/L15082_withholding_the_crossing_date
desc: |
  Hiding the date strictly lowers optimal success for
  every intermediate fraction of the candidate list.
  The restricted offset density has all finite moments.
tags: []
sources: []
id: L15082
statement: |
  Use L15080 with c tending to infinity and s/2^c tending
  to alpha in [0,1]. With only the b parities visible
  and both date and count hidden, optimal success tends
  to the mass of the upper alpha fraction of G below.
  It is strictly below the visible-date answer for every
  0<alpha<2/3. For N=2^c and 1<=s<=N the visible-date
  profiles satisfy (1) uniformly in u. They satisfy (2)
  uniformly in u as s/N tends to zero. The restricted
  densities have every finite moment uniformly in v.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13756, L15080]
created: 2026-12-25T02:26:41Z
updated: 2026-12-25T02:26:41Z
---

# theory/models_computation/tao_power_rate/L15082_withholding_the_crossing_date

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15082_withholding_the_crossing_date/_proof|_proof]]: No top level of positive measure exists for the
density with zero overshoot. An optimal list without
the date would have to miss an entire real strip.

***

**The crossing date still helps when both lists
can contain a positive fraction of all sites.**

## Statement

Use [[theory/models_computation/tao_power_rate/L15080_optimal_lists_at_a_count_crossing/_index|L15080]]
and $\nu=dx\,d\lambda(z)$ on $[0,1]\times\mathbb Z_3$.
Let $N=2^c$ and define
$$
 G(x,z)=\gamma^{-1}\int_0^1
                2^v1_{x\le2^{-v}}g_v(z)\,dv .
$$
For $c\to\infty$ and $s/N\to\alpha\in[0,1]$ the best
list using the parities but neither the date nor the
count has success tending to
$$
                  \sup_{\nu(E)\le\alpha}\int_E G\,d\nu .
$$
At every $0<\alpha<2/3$ this is strictly smaller than
the limit with the date in L15080.

For the visible-date profiles themselves, uniformly
over ternary units $u$ and $1\le s\le N$,
$$
 \min(1,s/\lceil2N/3\rceil)\le R_{c,s}(u)
 \le(s/N)\exp(C\sqrt{\ln(eN/s)}). \tag{1}
$$
As $s/N\to0$, uniformly in $u$,
$$
       (N/s) R_{c,s}(u)\to
          \gamma^{-1}\int_0^1 2^v\|g_v\|_\infty\,dv. \tag{2}
$$
An infinite right side is allowed. The $g_v$ have every
finite moment uniformly in $v$.

## Standing

The result uses the site comparison in L15080.
L13756 supplies the digit iteration at the fair bias.

## How to verify

Read `ph_site_short` and `ph_site_hidden` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Verify that the translations by one and five in
the comparison of offsets come from delaying the last
one by an even number of places.

## Roadmap

The error in the finite experiment in L15080 is
additive. The relative bounds in (1) and (2) concern
only the limiting profiles.
