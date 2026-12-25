---
name: theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_proof
desc: |
  Split by the largest multiplier on each path. Close records
  force a late meeting among a short list of translations.
tags: []
sources: []
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_proof

***

For [[theory/models_computation/tao_power_rate/L15034_different_first_gaps_in_a_collision/_index|L15034]]
## Proof

Use the two estimates `ph_record_norms` and `ph_late_join`
proved in the article. The part $h_{n,m}$ whose maximum
multiplier $3^i2^{-s_i}$ over $0\le i\le n$, with $s_0=0$,
lies in $[e^m,e^{m+1})$ has first
norm at most $e^{-m}$ by stopping the martingale, and third
norm $O_\xi(e^{(1+\xi)m/3})$ for each $\xi>0$. The latter
uses L14506 on the suffix after truncating the maximum test
at half the depth. For a pair with record indices $M\ge m$,
the corresponding part of $B_n$ is bounded by $h_{n,M}h_{n,m}$.
If $m\le(1-\delta)M$, interpolation and Hölder at $3/2,3$
give exponentially small first norm for small $\xi$.

For comparable records the late meeting estimate applies after
stopping at $j=\lfloor(1-2\delta)M/(\ln3-\frac43\ln2)\rfloor$.
Under the tilted gaps $Q(g)=3P(g)^2$, the mean log multiplier
per gap is the denominator. Early crossings and multipliers
below $e^{(1-4\delta)M}$ at $j$ give exponential savings by
large deviations. In the retained pairs the suffix second
norms cost at most $(1+M)e^{O(\xi\delta M)}$ up to a constant.
After ordering the durations, the two translated starts
have the form $x,2^a x+h$ with $a=O(\delta M+1)$ and
$|h|\ll j e^{8\delta M}$. For each translation the earlier
bound gives total prefix mass $O(e^{Ca-c(j-2-a)})$ under
$Q$. Indeed unequal last gaps force a late meeting and
the second prefix is determined by the first and $(a,h)$.
Take $\delta$ small and then $\xi$ small. This bounds the
first norm exponentially in $M$.

Every part has $3/2$ norm at most exponential in $M$ by the
third norm estimate. Interpolate to $1+\epsilon$ for small
$\epsilon>0$ and sum the $O(M+1)$ pairs at each level.
