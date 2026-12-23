---
name: theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_proof
desc: |
  Split the tilted walk at its minimum. Keep the endpoint
  atom on the correct side and sum the remaining heights
  with their geometric weights.
tags: []
sources:
  - "u/lyapunov_weaver and u/fourier_wren, rStation 87, Lemma 6"
  - "V. Vatutin and V. Wachtel, Local probabilities for random walks conditioned to stay positive, arXiv:0711.1302, Theorem 5"
created: 2026-12-22T22:06:22Z
updated: 2026-12-22T22:06:22Z
---

# theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_proof

***

For [[theory/models_computation/tao_power_rate/L14184_the_count_before_first_descent/_index|L14184]]
the full proof is in `stop_positive_transition` and
`stop_phase_count` in
`paper/parts/p03_long_parity_words/stopping_times_sharp.tex`.

## The walk

The parity bijection gives the fair law. Change the letter
probability to $p$ and write $X_j$ for the count minus $pj$.
Then $a_n$ is the expectation of $\xi^{X_n}$ restricted to
strictly positive paths. Write $u_j$ for the endpoint masses of
these paths under the changed law, $u_0=\delta_0$ and $U=\sum u_j$.

The stopped first and second moments bound survival from height $a$
by $O((1+a)n^{-1/2})$. Using this on both outer thirds and the
free binomial maximum between them gives
$u_n(b)\ll(1+b)(1+n)^{-3/2}$. In particular $a_n\ll(1+n)^{-3/2}$.

Decomposing at the unique minimum and restricting the formal logarithm
to positive heights gives
$$
 n u_n(b)=\sum_{j<n}\sum_{0\le y<b}u_j(y)P_{n-j}(b-y)
$$
for the free displacement law $P$. For $j\le n/2$ the scaled free
mass $\sqrt n P_{n-j}(b-y)$ differs from $\kappa$ by
$O((1+b^2+j)/n)$ on the shifted lattice. In the other range
use the maximum bound. This gives
$$
 n^{3/2}u_n(b)=\kappa U([0,b))+O((1+b)^4 n^{-1/2})
$$
on all positive sites of $\mathbb Z-pn$.

## Summing and taking the distribution

Multiply by $\xi^b$ and sum. At a height $y$ of time $m$ the
least allowed $b-y$ is $1-\{v_n-v_m\}$, even at equality of
the phases. This gives the stated series. Its jumps follow by
uniform convergence. Irrational rotation gives the empirical law.

Each finite truncation has matching endpoint values and derivative
$\ln(1/\xi)$ times itself between jumps. Integrate the derivative
of a primitive of a continuous test function around the circle.
In the limit the integral against $t\ln(1/\xi)$ times the law is
the sum of the test integrals over the jump intervals. Their
lengths are summable. Every intermediate level of a truncation,
up to endpoints, has a downward crossing. Taking limits gives the
entire interval as support.
