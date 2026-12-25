---
name: theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs
desc: |
  A single parity detects a failure of the conjecture.
  Two consecutive dates at their central cutoffs give
  a lower bound in terms of the full density of misses.
tags: []
sources: []
id: L15065
statement: |
  Let X_j=(4/3)^(j/2), P_j(X) be the odd probability
  after j steps from a uniform start through X, rho the
  density reaching one. The mean of P_j(X_j) and
  P_(j+1)(X_(j+1)) has lower limit at least 1/2 plus
  (1-rho)(c_2-1/2)/2, c_m=(2^(1/m)-1)/(3^(1/m)-1).
  At m fixed cutoff multiples equal weights and equal
  spacing of log_3 modulo one uniquely maximize the
  guarantee in the relaxed phase integral, with value c_m.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L15063, L15064]
created: 2026-12-25T00:23:32Z
updated: 2026-12-25T00:23:32Z
---

# theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15065_parity_at_several_cutoffs/_proof|_proof]]: Retain the odd dates in an irrational rotation. Minimize
against the increasing exponential kernel and compare two
shifts. Bound the quantiles for arbitrary cutoffs.

***

**Equal spacing in logarithms is optimal for the phase
integral. Two consecutive dates at their own
central cutoffs give phases half a period apart.**

## Statement

Use $T(2x)=x,T(2x+1)=3x+2$, $L=\log_2 X$,
$\theta=\log_2 3$, $\gamma=1-\theta/2$, $\lambda=\log_3 2$.
Take $X,t\to\infty$ with
$(L-\gamma t)/(\theta\sqrt t/2)\to b\in[0,\infty)$.
Write $R=\Phi(-b)$ with the standard Gaussian distribution.
For $x$ uniform through $X$ let $P_t(X)=\Pr(T^t x\text{ odd})$.
Use the components of [[theory/models_computation/tao_power_rate/L15063_precision_of_a_word_and_a_residue/_index|L15063]]. On each escaping component
let $\nu_C$ be the law of $\log_3 r$ modulo one for
$r$ of law $\sigma_C/d_C$. For each fixed $m\ge1$ put
$$
 P_{t,m}(X)=\frac1m\sum_{a=0}^{m-1}P_t(3^{a/m}X),
 \quad D_{C,m}=\iint\|m(u-v)\|\,d\nu_C(u)d\nu_C(v),
 \quad c_m=\frac{2^{1/m}-1}{3^{1/m}-1}.
$$
Double bars give distance to the nearest integer.
Let $\Delta$ be the sum over cycles of the odd fraction
minus $1/2$, each difference weighted by the component
density. Write $\delta_e$ for the density of escaping starts,
$\rho$ for that of visitors to one. Then
$$
 R\left[\Delta+(c_m-1/2)\delta_e+
   2(c_{2m}-c_m)\sum_{C\text{ escaping}}d_CD_{C,m}\right]
 \le\liminf(P_{t,m}(X)-1/2)
 \le\limsup(P_{t,m}(X)-1/2)\le R(1-\rho)/2.
$$
For $m=2$ one may use the mean of $P_t(X)$ and
$P_{t+1}(2^\gamma X)$. With $X=2^{\gamma t}$ this gives
a lower bound of $(1-\rho)(c_2-1/2)/2$ for the excess.

In the phase integral in the proof allow all measurable
$0\le q\le1$ with $\int q\ge\lambda$ and all probability
measures $\nu$ on the circle. Use the same pair at all
cutoffs. Among convex combinations at $m$ fixed multiples
of $X$ the largest infimum over these pairs is $c_m$.
Only equal weights and equally spaced logarithms to base
three modulo one attain it.

## What it says

Each $D_{C,m}$ is positive since $\sigma_C$ is atomless.
At $t=\lfloor L/\gamma\rfloor$ the single probability
has lower limit $1/2$ exactly when all starts reach one.
The optimality statement concerns the phase integral.
No realization of the minimizing density on an actual
orbit is assumed.

## Standing

[[../library/freund_2026_delayed_parity/one_bit|Freund's criterion]]
uses two shifts to obtain a strict gap in `local/GAP`. Here one can
optimize the positions and weights of several cutoffs.
The single cutoff bound also gains from the spread
of the shifts.

## How to verify

See `terminal_bit` and `terminal_spaced` in
`paper/parts/p04_backward_tree/inverse_mass.tex`.
Check the sign of the phase change when $t$ and $L$
change together. [[theory/models_computation/tao_power_rate/L15064_one_date_with_reciprocal_weights/_index|L15064]] gives the multiplier bounds.

## Roadmap

The same phase comparison applies to congruences and
to lists of residue classes with density tending to zero.
