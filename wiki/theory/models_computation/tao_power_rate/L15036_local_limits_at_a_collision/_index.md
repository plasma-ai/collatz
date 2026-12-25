---
name: theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision
desc: |
  Local collision probabilities have a fourth-root scale
  near the mean duration under tilted gaps.
tags: []
sources: []
id: L15036
statement: |
  For C_n in L15035 let A_n(s,t) be 3^n times its joint mass
  with durations s,t. Put a=4/3, v=4/9, b=2-a, c=(s+t)/2,
  d=t-s and let phi_z be the centered normal density of
  variance z. Use D from L15035. If (c-an)/sqrt(n) tends to x
  and d/n^(1/4) to y, n^(1/4) A_n tends to
  D int_0^infinity phi_v(x-b r) phi_(4r)(y) dr. If d/sqrt(n)
  tends to y and c/n to a+bu with 0<u<1, sqrt(n) A_n tends
  to D phi_(4u)(y)/b. With d/sqrt(n) tending to y but
  (c-2n)/sqrt(n) tending to x this last limit becomes
  D phi_4(y) int_x^infinity phi_1(z) dz / b.
  [map: fair Syracuse offset]
status: proved
tier: 0
depends_on: [L15035]
created: 2026-12-24T19:06:43Z
updated: 2026-12-24T19:06:43Z
---

# theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L15036_local_limits_at_a_collision/_proof|_proof]]: Sum the bivariate lattice estimate over the possible
common lengths before convolving the signed error.

***

**The expected class size conditional on a central duration
grows more slowly than its overall mean.**

## Statement

Use the three limits in the statement. For a $Q$ word, let
$K_n$ count all length $n$ words with the same offset modulo
$3^n$ and the same duration, including itself. Then
$\mathbb E_Q K_n$ grows as $D\sqrt{n/(2\pi)}$ by L15035.
If $(s-an)/\sqrt n\to x$, the conditional expectation given
duration $s$, divided by $n^{1/4}$, tends to
$$
 \frac{D}{\phi_v(x)}
    \int_0^\infty\phi_v(x-br)\frac{dr}{\sqrt{8\pi r}} .
$$

## Standing

[[../library/freund_2026_ordinary_collatz_trajectories/rows|Freund, ROWS]] gives these limits. The joint estimate
in L15035 is used through its signed convolution formula.
The total variation bound by itself would not suffice.

## How to verify

See `ph_collision_edges` in
`paper/parts/p04_backward_tree/prescribed_histories.tex`.
The variance subscript is for the normal density itself.
