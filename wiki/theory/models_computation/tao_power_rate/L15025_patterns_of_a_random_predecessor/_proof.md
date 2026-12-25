---
name: theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_proof
desc: |
  Use strict concavity up to density one third and the
  supporting line beyond it. Strict arrivals give the required
  denominator at every root in the first range.
tags: []
sources: []
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_proof

***

For [[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_index|L15025]]
let $R$ be the functional in L15024. On an ergodic component
of one-density $r$ and entropy rate $h$, we have
$$
       (h-\theta r)_+\le(H_2(r)-\theta r)_+\le g(r).
$$
The line on the right is tangent at $1/3$ and strictly dominates
the middle expression on $(1/3,1)$. Up to $1/3$ equality
requires independent bits, since every finite-block entropy
must be the sum of the individual entropies. At one the word
is constant. Integrating and using concavity of $g$, the
unique maximizer at density $p$ is therefore $\lambda_p$.
Indeed below $1/3$ the tangent touches only at $p$. On the
linear part only component densities $1/3,1$ can give equality
throughout. Both proposed laws attain $g(p)$.

By L15024, $R$ is upper semicontinuous. On the compact set of
stationary laws $\mu$ deviating from $\lambda_{\mu[1]}$,
$g(\mu[1])-R(\mu)$ has positive minimum if the set is nonempty.
Take any subsequence $j/H\to p$. For a closed set $F$ the upper
rate of words with empirical laws there is bounded by the
supremum of $R$ on $F$ at density $p$. Indeed finitely many
open neighborhoods from the local upper bound cover this
slice, hence all the relevant empirical laws for large $H$.
The lower rate at the maximizing law follows from L15024.
Subsequences prove uniformity.

For $p\in(0,1/3]$ append to a strict arrival at $z$ the path
from $z=(2^ay-1)/3>y$ to $y$. Choose $2\le a\le5$ with
$2^ay=4,7\bmod9$. Use $a=2,4$ for $y=1\bmod3$ and
$a=3,5$ otherwise, taking $4$ at $y=1$. The two options
differ by multiplying the residue by four, which cycles
$1,4,7$. Apply L14148 at $z$ with constant
profile $r=(j-1)/(H-a)$. This ratio stays in a compact subinterval
of $(0,p_*)$ since $p_*>1/2$. The number of strict arrivals in
the chosen set has logarithm
$(H-a)(H_2(r)-\theta r)+o(H)=Hg(p)+o(H)$ uniformly in the target.
The final path adds one odd departure. All earlier
sites exceed $y$. When $p=0$ the distance from the all-zero
law is at most $lj/H$ for either empirical or independent
bits. Repeat the inverse construction $j$ times and pad by
doublings to get at least one first visit if $5j\le H$.

For $0<t<3/2$ the function $g(r)+r\log_2 t$ peaks only at
$v=t/(3+t)$ with value $\log_2(1+t/3)$. Compactness again
gives a positive gap on every compact subinterval of such
$t$, taking subsequences of $j/H,t$ and summing over the
$H+1$ counts. The denominator uses first visits at
$j=\lfloor Hv\rfloor$. For sufficiently small $t$, deviation
requires $j/H\ge\epsilon/(2l)$, of total weight at most
$2^Ht^{\epsilon H/(2l)}$ against at least one for the all-zero
word. At $t=3/2$ the upper count bound summed with weights gives
$(3/2)^{H+o(H)}$. The all-odd first visit from $3\cdot2^H-1$
to $3^{H+1}-1$ has weight $(3/2)^H$. Its one-bit discrepancy is
$2/3$ and its probability is at least $2^{-o(H)}$ at this root.

For a fixed list of distances divide the frequency of the
corresponding bit pattern from one through one by the frequency
of ones. The independent law gives the product of the geometric
probabilities. Only a bounded number of windows use the join.
