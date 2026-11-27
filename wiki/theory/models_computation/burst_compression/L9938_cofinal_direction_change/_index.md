---
name: theory/models_computation/burst_compression/L9938_cofinal_direction_change
title: "Cofinal direction change in the local prefix-cut lattices"
desc: "The open arithmetic input asks whether the minimizing projected line changes across a bounded prefix relaxation."
tags: []
sources: []
id: L9938
statement: |
  For every fixed infinite binary epsilon, form the lattices Gamma_j at
  each order n using the complete definitions and metric of L9936.
  For arbitrarily large n>=4 there exist shortest nonzero vectors
  x in Gamma_(3n) and y in Gamma_(3n+floor(n/4)) which are not parallel.
status: open
depends_on: []
created: 2026-10-28T04:56:11Z
updated: 2026-10-28T05:06:14Z
---

# Cofinal direction change in the local prefix-cut lattices

[[theory/models_computation/burst_compression/_index|..]]

***

**Statement.** For every fixed infinite binary word $\epsilon$, form
the lattices $\Gamma_j$ at order $n$ using the complete definitions
and metric of L9936. For arbitrarily large $n\ge4$ there exist shortest
nonzero vectors

$$x\in\Gamma_{3n},\qquad y\in\Gamma_{3n+\lfloor n/4\rfloor}$$

which are not parallel. This cofinal assertion is open.

**Current verification record.** Open; no proof or verification tier is claimed.

The precise local construction and metric are in
[[theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion/_index|L9936, whose direction-change implication would supply a paid ternary-gap vector]].
Only the window $[3n,9n)$ enters this assertion, but successive orders
must be windows of the same infinite word. The statement is cofinal; an
all-window, all-order version would be stronger.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/valuation_selection/evidence/_index|exact finite checker]] tests
center defects, Thue--Morse, the pure ramp and period two at orders
4,6,8,10. These sixteen tests do not establish the displayed assertion.
Center defects move with the order and are stress tests, not one fixed
infinite-word test.

## Roadmap

Prove arithmetic nonpersistence of a minimizing direction for the actual
local kernel, or replace direction change by the weaker quantitative
shape condition in L9936. Generic nested lattices can keep one short
direction through arbitrarily large indices; the area and index alone
do not prove this input. Its strict weakness relative to L528 has not
been established by a referee. No keystone status is claimed.
