---
name: theory/g2_divergence/L14537_errors_of_means_of_visiting_orbits
desc: |
  A mean of orbits reaching one can approximate an escaping
  orbit with prescribed relative errors at even-to-odd steps.
  For nonnegative null sequences of bounded variation the
  criterion is divergence of their sum.
tags: []
sources: []
id: L14537
statement: |
  Use T(2u)=u and T(2u+1)=3u+2 on positive integers.
  Suppose z_t=T^t z tends to infinity. List the dates t_s>=1
  with z_(t_s-1) even and z_(t_s) odd in increasing order,
  s>=1. Let h_s>=0 tend to zero with sum_s |h_(s+1)-h_s| finite.
  Set g_(t_s)=h_s and g_t=0 at all other dates. There exists
  a fixed law of a positive integer X with finite mean, supported
  on starts that reach one, such that the series over t>=0 of
  |E[T^t X]/z_t-1-g_t| converges, if and only if the sum of
  h_s over s>=1 diverges. [map: shortcut T]
status: proved
tier: 0
depends_on: [L14150, L14534]
created: 2026-12-24T05:57:51Z
updated: 2026-12-24T05:57:51Z
---

# theory/g2_divergence/L14537_errors_of_means_of_visiting_orbits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14537_errors_of_means_of_visiting_orbits/_proof|_proof]]: Smooth the prescribed errors by geometric weights. Two
partitions specify how much to multiply and divide at each
pair of steps. Realize each finite prefix by an orbit that
halves to one.

***

Use $T(2u)=u$ and $T(2u+1)=3u+2$ on positive integers.
Let $X$ be a positive integer with a fixed probability law
of finite mean supported on starts that reach one. For a
target $z$ put $z_t=T^t z$ and

$$
              E_t=\mathbb E[T^t X]/z_t-1.
$$

## Prescribed relative errors

Suppose $z_t\to\infty$. List the dates $t_s\ge1$ with
$z_{t_s-1}$ even and $z_{t_s}$ odd, in increasing order
starting at $s=1$. Take a nonnegative sequence $h_s$ with

$$
       h_s\to0,\qquad \sum_{s\ge1}|h_{s+1}-h_s|<\infty .
$$

Put $g_{t_s}=h_s$ and set $g_t=0$ at the other dates. There
exists a law as above with

$$
                  \sum_{t\ge0}|E_t-g_t|<\infty
$$

if and only if $\sum_s h_s=\infty$. For instance, one can
take $h_s=1/s$. The construction may depend on the entire
target orbit.

## The other two cases

If the target reaches one, taking $X=1$ or $X=2$ in the right
phase makes the relative error eventually zero. If the target
enters another cycle, no law of the stated kind makes the error
tend to zero. In fact, by the proof of
[[theory/g2_divergence/L14534_tracking_by_fixed_populations/_index|L14534]],
a bounded target and vanishing relative error force all atoms
to agree eventually with the target at equal dates.

L14534 gives an absolutely summable remainder for the errors
in units of the target slope product with a reciprocal profile
at the selected dates. Here the prescription is in relative
error, with an arbitrary nonnegative null profile of bounded
variation. Neither result decides whether any orbit escapes.
See `mean_orbit_errors` in
`paper/parts/p05_non_reaching_orbits/sparse_values.tex`.
