---
name: theory/models_computation/moving_height_blocks/L12604_finite_native_transport/_proof
desc: |
  L12604: Exact author argument with original-source scope and remaining limitations.
tags: []
sources: []
created: 2026-10-29T11:29:23Z
updated: 2026-10-29T11:29:23Z
---

# theory/models_computation/moving_height_blocks/L12604_finite_native_transport/_proof

***

## Exact finite domains

The complete native cores at h=12,16,20 contain respectively
311,5118,56571 sources. Their (k=t,k=t-1) family counts are
(97,214),(1624,3494),(17674,38897).
At h22 the corresponding values are 207193 and (66139,141054).
Enumeration checks native first words, exact first boundaries,
all original power and height guards, and actual second reveals.
No selected cell replaces a complete core in the claimed payments.

For the p-moment increments, outward rational 64th-root bounds give
positive demand upper capacities and negative supply lower capacities
at scale 2^32. The exact supplier allocation of L12603, with integer
downward rounding on each offer and recipient cap, preserves both
supplier and recipient capacity. Greedy transfers also preserve them.
These feasible outward flows bound the true positive debt: decreasing
a demand or increasing a supply cannot increase the least residual.

The solver uses 64-bit capacities with explicitly bounded totals and
128-bit products. A matching cut certifies optimality of each outward
flow. For any positive set S, its true deficit differs from its outward
deficit by at most the sum of all relevant capacity enclosure widths.
Thus subtracting the total width gives the asserted strict lower bounds
on the true optimum, independently of the matching order.
A separate Python-integer implementation rechecks all 54 depth/mode
flows at h12.

For the carried certificate, 32nd-root intervals enclose
R^(1/32),Z^(1/32) and every Y difference at scale 2^20. Every increment
sign is certified and every original identity 2^AA n=3^T x+CC is replayed
through every active reveal. The original x is never reset.

## Numerical inequalities and the shared cut

The complete bounds, exact residual numerators, and interval widths are
listed on the
[[research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments|finite transport page]].
Its entry point regenerates all populations and checks every displayed
comparison by rational arithmetic, including the exact allowances.

For the shared cut, the retained source lists are in
`wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/assets/shared_supply_cut.json`.
Its complete negative neighborhood is reconstructed afresh.
Positive upper capacities total 92759334078 units of 2^-32 and negative
lower capacities total 92487141560. Subtracting all relevant enclosure
widths leaves at least 272192393 units. Each positive source's individual
negative lower capacity exceeds its positive upper demand by at least
1706542796 units. Thus overlapping suppliers produce a strict true
deficit even though every individual test passes.

## Limitation

The exact certificate establishes the finite inequalities at author
standing. It gives no all-height expansion or population estimate,
no implication from local selected panels to global sharing, and no
later block bound. Native control replays remain unchanged.
