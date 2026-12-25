---
name: theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor
desc: |
  The largest fixed-count levels have a unique limiting
  pattern law. At every root the uniform leaf has the pattern
  frequencies of independent bits of bias one quarter.
tags: []
sources: []
id: L15025
statement: |
  At depth H of the positive shortcut tree and any root y
  prime to three take any set B between first visits from
  starts prime to three and the full level. At count j of
  odd departures put p=j/H. The maximum size over y has bit
  rate g(p)=H_2(p)-p log_2 3 for p<=1/3, (1-p)log_2(3/2)
  above. At each y words deviating from Bernoulli(p), or
  the mixture of Bernoulli(1/3) and all ones in proportions
  3(1-p)/2 and (3p-1)/2 above 1/3, lose a positive amount
  in the exponent for any fixed finite pattern test and
  tolerance. Under uniform sampling at j<=H/3 the deviation
  probability is exponentially small uniformly in y,j.
  Under weights t^j the same holds about Bernoulli(t/(3+t))
  uniformly in y and 0<=t<=t_0<3/2. At 3/2 uniformity
  fails for length one and tolerance 1/2 along moving roots.
  [map: positive shortcut T]
status: proved
tier: 0
depends_on: [L14148, L15024]
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15025_patterns_of_a_random_predecessor/_proof|_proof]]: Use strict concavity up to density one third and the
supporting line beyond it. Strict arrivals give the required
denominator at every root in the first range.

***

**At high odd counts the most numerous paths have the local
frequencies of a mixture, with one component entirely odd.**

## Statement

On positive integers use $T(2x)=x$, $T(2x+1)=3x+2$. At each
$y$ prime to three let $B_H(y)$ be any subset of the starts
reaching $y$ at time $H$ containing all first visits from
starts prime to three. For a word $w$ of $H$ departure parities
write $\widehat\mu_w$ for its cyclic empirical law. Use binary
logs, $\theta=\log_2 3$ and let $\beta_p$ be the independent
bit law of bias $p$. Put
$$
 (g(p),\lambda_p)=
 \begin{cases}
 (H_2(p)-p\theta,\beta_p),&p\le1/3,\\
 ((1-p)\log_2(3/2),\tfrac32(1-p)\beta_{1/3}
               +\tfrac12(3p-1)\beta_1),&p\ge1/3.
 \end{cases}
$$
Fix $l$ and $\epsilon>0$. A deviation means total variation
distance at least $\epsilon$ on $l$ bits. With $j$ ones
and $p=j/H$, the maximum over $y$ of the corresponding count
in $B_H(y)$ is $2^{Hg(p)+o(H)}$ uniformly in $j$. At any such
$y$ at most $2^{H(g(p)-c)}$ words deviate from $\lambda_p$
for some $c>0$ and all large $H$.

For uniform sampling at $j\le H/3$ the deviation probability
is exponentially small uniformly in $j,y$. Sampling with
weights $t^j$ and $0^0=1$ gives the same conclusion about
$\beta_{t/(3+t)}$ uniformly for $y$ and $0\le t\le t_0<3/2$.
At $3/2$ the uniform exponential bound fails already for $l=1$
and $\epsilon=1/2$ along a sequence of roots.

## Standing

The [[theory/models_computation/tao_power_rate/L15024_pattern_frequencies_at_one_target/_index|local rate]]
controls the numerator.
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|Strict arrivals]]
give the denominator. See `ph_typical_patterns` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.

## How to verify

Test $p=2/3$. The frequency of $11$ at the maximizing law
is $5/9$, whereas an independent sequence would give $4/9$.
The maximum may require moving the root with $H$.

## Roadmap

The [[theory/models_computation/tao_power_rate/L14047_uniform_growth_of_inverse_levels/_index|level size and odd count]]
do not alone determine joint frequencies. At $t=1$ the distances
between successive ones have the pattern frequencies of
independent geometric gaps of mean four. This describes paths
before hitting the root and gives no assertion about its future.
