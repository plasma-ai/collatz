---
name: theory/g0_cycles/L1104_near_cell_upper_approximation
title: "Near cells and best upper rational approximations"
desc: "A Farey-neighbour criterion identifies exactly which reduced cells admit a near Bezout choice."
tags: []
sources: []
id: L1104
statement: "Let alpha=log_2(3), let coprime positive integers a,k satisfy k>=2 and a/k>alpha, and let ah_0-ku_0=1 with 1<=h_0<k. Then u_0/h_0<alpha if and only if there is no rational p/q with 1<=q<=k and alpha<p/q<a/k. For every positive integer g and (A,K)=g(a,k), every Bezout choice 1<=h<K with Ah-Ku=g has (h,u)=(h_0+tk,u_0+ta), 0<=t<g; its near choices u/h<alpha form an initial segment, nonempty exactly under the preceding criterion."
status: proved
tier: 0
depends_on: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T14:06:33Z
---

# Near cells and best upper rational approximations

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1104_near_cell_upper_approximation/_proof|_proof]]: An elementary determinant and denominator argument, including every gcd.

***

## Statement and standing

The statement in the frontmatter is proved in [_proof.md](_proof.md).
Standing is author-recorded, tier 0. The definition of best upper
approximation used here is the explicit denominator criterion in the
statement; it is not the absolute-error definition of best approximation.

The result makes the sign split in
[[research/g0_cycles/integer_cycle_divisibility/spacing_limits|the spacing analysis]]
canonical when the least positive Bezout choice is used. It is a classification
of cells, not an exclusion of their integer cycles.

## Roadmap

The stated classification has no remaining mathematical obligation. Uniform
exclusion of its near and far integer-cycle classes remains open.
