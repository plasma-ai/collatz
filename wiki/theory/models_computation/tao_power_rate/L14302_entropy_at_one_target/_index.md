---
name: theory/models_computation/tao_power_rate/L14302_entropy_at_one_target
desc: |
  The size bound for a prescribed parity profile holds at
  each target up to bias one third. Between one third and
  $p_*$, pair information suffices and marginals alone can fail.
tags: []
sources: []
id: L14302
statement: |
  Take T(2z)=z, T(2z+1)=3z+2 on positive integers. Let W
  be any random parity word of H departures reaching a common
  positive target y in H steps. Set p_i=Pr(W_i=1) and
  f(p)=h(p)-p log_2 3, with h binary entropy and p_* the
  positive zero of f. In bits, Ent(W)<=sum_i g(p_i)+o(H)
  uniformly as H tends to infinity, where g=f through 1/3 and
  g(p)=(1-p)log_2(3/2) thereafter. If sum_i |p_i-a_i|=o(H)
  and 0<=a_i<=1/3 then Ent(W)<=sum_i f(a_i)+o(H).
  No larger ceiling works uniformly, even on sets of paths
  starting and ending at units prime to six, staying above y
  until arrival and with a common interior odd count sum_i a_i.
  For 0<=a_i<=p_* the same bound holds if in addition
  sum_{i<H-b}|Pr(W_i=W_{i+b}=1)-a_i a_{i+b}|=o(H)
  for every fixed positive b.
status: proved
tier: 0
depends_on: [L14148, L14301]
created: 2026-12-22T23:24:04Z
updated: 2026-12-22T23:24:04Z
---

# theory/models_computation/tao_power_rate/L14302_entropy_at_one_target

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14302_entropy_at_one_target/_proof|_proof]]: Truncate Bernoulli product weights on short intervals.
Control the mean truncation cost by pair probabilities.
Mix families whose middle blocks have odd fractions
one and one third.

***

**Requiring the pair frequencies at each fixed distance restores
the sharp entropy bound separately at each target.**

## Statement

For the shortcut map $T(2z)=z$, $T(2z+1)=3z+2$, let $W$ be any
random binary parity word legal at one positive target $y$ at
time $H$. Write $p_i=\Pr(W_i=1)$, $0\le i<H$, and let
$f(p)=H_2(p)-p\log_2 3$ with $H_2$ the binary entropy.
Let $p_*$ be the positive zero of $f$. In bits, uniformly,
$$
 \operatorname{Ent}(W)\le\sum_i g(p_i)+o(H),\qquad
 g(p)=\begin{cases} f(p)&0\le p\le1/3,\\
 (1-p)\log_2(3/2)&1/3\le p\le1.\end{cases}
$$
Suppose $\sum_i|p_i-a_i|=o(H)$ with $0\le a_i\le p_*$.
Then $\operatorname{Ent}(W)\le\sum_i f(a_i)+o(H)$ if
either all $a_i\le1/3$ or, for every fixed $b\ge1$,
$$
 \sum_{0\le i<H-b}|\Pr(W_i=W_{i+b}=1)-a_i a_{i+b}|=o(H).
$$
Without the pair condition, no ceiling greater than $1/3$
suffices. Counterexamples can use the uniform law on a set of
starts prime to six at a target prime to six, with every earlier
site above the target, exactly $n=\sum_i a_i$ ones and $n/H$ in
a fixed compact subinterval of $(0,p_*)$.

## Standing

Proved, tier 0. See the [proof](_proof.md).

**Dependency roles.** The largest-mass estimate of
[[theory/models_computation/tao_power_rate/L14301_weighted_inverse_blocks/_index|L14301]]
bounds the sum of the chosen weights at one target. Constant
profiles in
[[theory/models_computation/tao_power_rate/L14148_prescribing_the_odd_departure_profile/_index|L14148]]
supply the two families for sharpness.

## How to verify

See `ph_target_entropy` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
Fix the interval length before letting $H$ grow. Check the two
totals and the mixture weights before sampling without replacement.

## Roadmap

The counterexample varies $y$ with $H$. The original upper bound
on the minimum size over all unit targets still applies.
