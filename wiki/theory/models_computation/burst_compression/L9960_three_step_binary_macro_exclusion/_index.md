---
name: theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion
title: "Three-step binary macro exclusion"
desc: "An open ordinary-positive-integer exclusion for a bounded-run expanding macro grammar."
tags: []
sources: []
id: L9960
statement: |
  No positive integer x has its complete forward shortcut parity word in {110,101}^infinity, where T(x)=x/2 for even x and (3x+1)/2 for odd x and the symbol 1 means an odd step. The start x is one ordinary positive integer, not a two-adic seed or a different finite-prefix realization at each length.
status: open
depends_on: []
created: 2026-10-28T20:00:00Z
updated: 2026-12-24T03:30:36Z
---

# Three-step binary macro exclusion

[[theory/models_computation/burst_compression/_index|..]]

***

[[theory/models_computation/burst_compression/L9959_bounded_run_macro_sourceful_prices/_index|The literal macro calculation proves divergence and bounded depth for any such hypothetical orbit, and gives the complete sourceful affine price]].
This is therefore a necessary exclusion for L528. It is not covered by
the increasing binary-ramp supplier, and no source-preserving reduction
to that supplier is held.

[[theory/models_computation/guarded_mod8/L13508_two_block_first_stage_obstruction/_index|L13508 (tier 0) excludes one way to prove this: in the coordinate `(x + 5)/2` the two blocks are the rules `fffR -> 00R` and `tttR -> 22R`, and a termination certificate by affine maps over the naturals or the arctic semiring has no first stage for them]].
That leaves the exclusion open and removes only that route.

## Roadmap

At block boundaries put $M=(x+7)/2$. Direct composition gives
$8M'=9M-e$ with $e=0$ for $101$ and $e=1$ for $110$.
[[theory/g2_divergence/L14529_state_ties_with_distinct_digit_sums/_index|L14529 shows that many state sums can agree at prescribed times while their digit sums differ]].
[[theory/g2_divergence/L14530_sharp_endpoint_moduli/_index|L14530 gives sharp endpoint moduli that force digit agreement at total mass at most sixteen]].
At that mass,
[[theory/g2_divergence/L14531_sparse_terminal_divisibility/_index|L14531 bounds the last shift needed for terminal divisibility and, assuming Evertse's estimate, the frequency near the bound]].
These tests still need a reason for a suitable relation at one
fixed binary start.

Supply unbounded fully paid forms nonzero at the same positive source,
or another direct integer exclusion. The exact prefix and content prices
are in L9959. Its nonzero source coefficient does not settle this gap.
A published conjecture contains this exclusion:
[[../library/yolcu_aaronson_heule_2021_automated_collatz/_index|Conjecture 4.12 of Yolcu, Aaronson and Heule says that every nonconvergent Collatz trajectory contains a value 5 modulo 8]],
and it implies the claim, because an odd n is 5 modulo 8 exactly when
its next two shortcut steps are even, while a word in the blocks `110`
and `101` has no two even steps in a row and its orbit diverges; the
paper's Theorem 4.10, on the classes 2, 3, 4 and 6, does not give it.


**Current standing.** Open, with no tier. No equivalence to L528 or independently confirmed strict weakness is asserted.
