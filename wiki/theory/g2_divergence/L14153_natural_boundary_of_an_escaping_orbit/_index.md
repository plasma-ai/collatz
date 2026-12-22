---
name: theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit
desc: |
  For every escaping positive shortcut orbit, the power series
  whose coefficients are the successive states has a natural
  boundary at its radius of convergence, including radii below one.
tags: []
sources: []
id: L14153
statement: |
  Use T(2u)=u, T(2u+1)=3u+2 on the positive integers. For every
  positive integer x whose orbit is not eventually periodic, the
  complex power series F_x(z)=sum_(n>=0) (T^n x) z^n has radius
  of convergence r with 2/3<=r<=1. The circle |z|=r is a natural
  boundary. For every complex zeta with |zeta|=r there is no
  holomorphic function on any open disk about zeta agreeing with
  F_x on the intersection with |z|<r. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_proof|_proof]]: Normalize the orbit series to radius one. Continuation forces
periodic parities on a tail, and division by two at each step
then forces the integer states to repeat.

***

**On an escaping orbit every point of the convergence circle
is singular for the series of successive states.**

## Statement

Let $T(2u)=u$, $T(2u+1)=3u+2$ on the positive integers.
For every positive integer $x$ whose orbit is not eventually
periodic, the power series
$$
                    F_x(z)=\sum_{n\ge0}(T^nx)z^n
$$
has radius of convergence $r$ with $2/3\le r\le1$. The circle
$|z|=r$ is a natural boundary. For every $\zeta\in\mathbb C$ with
$|\zeta|=r$, no holomorphic function on an open disk about $\zeta$
agrees with $F_x$ on the intersection of that disk with $|z|<r$.

## What it says

The exponent records time, starting at zero. The coefficient is
the state at that time. The conclusion needs no limiting frequency
for the odd steps and covers the actual circle even when $r<1$.

## What it does not give

The result neither supplies an escaping start nor determines a
single radius for all such starts.

## What was on file and what is new

For the
[[../library/bell_lagarias_2014_genfun_natural_boundaries/inverse_orbit_natural_boundary_interface|forward series in Bell and Lagarias (7.2)]]
with $k=1$, L172 rules out rationality on escape. For escaping
orbits with a limiting density of even steps, L13726(b1) gives
a natural boundary for two series formed from the even times.
Here the conclusion excludes continuation even locally for
the series of states.

## Standing

Proved, tier 0. The accompanying paper gives Theorem G(4) at
`theorem_g_orbits_that_do_not_repeat` in
`paper/parts/front_matter/introduction.tex`. The
[[theory/g2_divergence/L14153_natural_boundary_of_an_escaping_orbit/_proof|proof]]
specializes the transfer argument of `thm_natural_boundary` in
`paper/parts/p05_non_reaching_orbits/natural_boundaries.tex`.

**Dependency roles.** The paper proves `lem_boundary_transfer`
using two-sided limits and a uniform period for the limiting
sequences. The orbit argument uses the affine formula for each
fixed parity block. The earlier claims and the Bell and Lagarias
series serve as context.

## How to verify

Check the normalization to radius one. Verify the condition on
products of branch slopes separately at $r=1$ and $r<1$. In
the transfer proof check that the period is fixed before the
limit is chosen. Finally check divisibility over repeated blocks.

## Roadmap

The natural boundary assertion is proved for every escaping
positive shortcut orbit.
