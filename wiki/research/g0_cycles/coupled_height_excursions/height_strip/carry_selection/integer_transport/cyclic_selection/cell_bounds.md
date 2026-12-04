---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/cell_bounds
desc: "The held minimum-bound half-cell exclusions and an all-shorter size-preserving extension delimit forcing-uniform repairs."
tags: []
sources: []
created: 2026-10-28T04:55:18Z
updated: 2026-10-28T04:55:18Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/cyclic_selection/cell_bounds

***

For any positive 3x+f cycle presented with n odd steps, total b and
minimum m, multiplication gives

```text
2^b=product_i(3+f/x_i)<=(3+f/m)^n.
```

If (3B+f)^n<2^b*B^n, every such cycle has odd minimum m<B.
Literal iteration from each possible minimum decides the entire cell,
including repeated presentations. This is the finite reduction in
[[theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/_index|L2113]],
not a new bound or a bounded-word heuristic.

The cells (n,b,f)=(37,59,125) and (25,40,251) have respective strict
minimum bounds 6221 and 7986 and no cycles. Their primitive full-U
source cycles have totals (74,118) and (50,80), minima 899 and 1445,
and nonconstant height. These already refute the forcing-uniform
half-cycle supplier even without a strip restriction. The ordinary-unit
version remains open. The evidence reproduces these results and also
checks a positive cell (9,15,2617), containing 56 minimum-presented
cycles, and the empty unit cells (10,16), (23,37) and (4,7).

[[theory/g0_cycles/L2716_size_preserving_shorter_cycle_supplier/_index|The size-preserving shorter-cycle refutation]] keeps the same
forcing-251 source but tests every n<50 and every total compatible with
minimum>251. Its 484 exact cells are empty. The source nevertheless has
a shorter nonfixed cycle with period 40, total 74 and minimum 91. At
forcing125 the explicit shorter witness has period 19, total 33 and
minimum 47; no all-shorter exclusion is asserted there.

Thus dropping the half period does not suffice if the output must still
have minimum above the forcing. Dropping that size requirement leaves
an unrefuted weaker supplier on these controls. Neither tested relaxation
uses the full ordinary-unit S condition or global leastness of the
admitted source. No search-limited leastness conclusion is inferred.
