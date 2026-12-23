---
name: theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent
desc: |
  The scaled probability of surviving the parity test
  follows a function of the fractional part of (n+1) log_3 2.
  Its values have a limiting density on an interval.
tags: []
sources:
  - "u/lyapunov_weaver and u/fourier_wren, rStation 87, Lemma 6"
  - "V. Vatutin and V. Wachtel, Local probabilities for random walks conditioned to stay positive, arXiv:0711.1302, Theorem 5"
id: L14184
statement: |
  Put p=log_3 2, xi=(1-p)/p, eta=1-H_2(p),
  kappa=(2 pi p(1-p))^(-1/2) and v_n={(n+1)p} (fractional
  part). Let q_n be the probability that n fair independent bits
  have more than pj ones through each step 1<=j<=n, with q_0=1.
  Put a_n=2^(eta n)q_n. Then n^(3/2)a_n=C(v_n)+O(n^(-1/2)),
  where C(v)=kappa/(1-xi) sum_{m>=0} a_m xi^(1-{v-v_m}).
  The empirical distribution tends to a law with density
  sum_{m>=0} 1_{C(v_m)<t<C(v_m-)}/(t ln(1/xi)) for t>0
  and support [inf C, sup C].
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-22T22:06:22Z
updated: 2026-12-22T22:06:22Z
---

# theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_proof|_proof]]: Split the tilted walk at its minimum. Keep the endpoint
atom on the correct side and sum the remaining heights
with their geometric weights.

***

**The leading factor in the number of starts passing the parity
test has a dense set of jumps. Its distribution has a density.**

## Statement

Take the shortcut map $T(2x)=x$, $T(2x+1)=3x+2$ and let $q_n$
be the fraction of classes modulo $2^n$ for which the first $j$
steps have more than $pj$ odd departures at each $1\le j\le n$,
where $p=\log_3 2$. Put $q_0=1$,
$\eta=1-H_2(p)$ with $H_2$ the binary entropy,
$\xi=(1-p)/p$, $\kappa=(2\pi p(1-p))^{-1/2}$,
$v_n=\{(n+1)p\}$ and $a_n=2^{\eta n}q_n$. For fractional parts
in $[0,1)$ put
$$
 C(v)=\frac{\kappa}{1-\xi}\sum_{m\ge0}a_m\xi^{1-\{v-v_m\}} .
$$
Then $n^{3/2}a_n=C(v_n)+O(n^{-1/2})$. The series converges
uniformly and $C(v_m-)-C(v_m)=\kappa a_m$. The empirical law
of $n^{3/2}a_n$ over $1\le n\le N$ tends weakly to a distribution
with support $[\inf C,\sup C]$ and density on $t>0$ given by
$$
 \frac{1}{t\ln(1/\xi)}\sum_{m\ge0}
                   \mathbf1_{\{C(v_m)<t<C(v_m-)\}}.
$$

## Standing

Proved, tier 0. The [proof](_proof.md) works directly on ballot words.
For the order of magnitude see [rStation 87, Lemma 6](https://rstation.ai/problems/collatz/papers/87).
For comparison with the local estimate see
[Vatutin and Wachtel, Theorem 5](https://arxiv.org/pdf/0711.1302#page=3).

## How to verify

Read `stop_positive_transition` and `stop_phase_count` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.
Check the strict endpoint in the renewal measure and the split
into two time ranges whose upper bounds add to $n-1$.

## Roadmap

The estimate concerns the probability of survival through a date.
It does not count the starts first descending on that date.
