---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/graph_tests
title: "The strict graph and its remaining closing obligation"
desc: "Finite first-descent tests, fixed-period core bounds, and exact failures of local ranks and core propagation."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T14:38:35Z
---

# The strict graph and its remaining closing obligation

***

The graph is defined and related to ordinary integer cycles in [[theory/g0_cycles/shifted_gcd/L2737_strict_rounding_embedding/_index|L2737]].
It preserves every hypothetical d<M counterexample while allowing the forcing
ratio to vary by phase. Its acyclicity would suffice, but has not been proved.
A graph cycle would require a separate common-ratio check before becoming a
counterexample to the target.

The exact finite graph test finds no cycle entirely within u<=20000, for
exponent congruences e=1 modulo H with H=1,2,3,4. This cutoff does not constrain
paths leaving the box. [[theory/g0_cycles/shifted_gcd/L2741_fixed_period_graph_exclusion/_index|L2741]] instead uses a full closing bound to
exclude lengths 3,5,10,17 without any height cutoff. Neither test bounds every
possible cycle length.

An all-branch first-descent test on odd vertices stops a branch only when it
terminates or falls below its starting seed. The 42 retained seeds are
169,729,4782969 and (2^t-1)/3 for even t from 4 through 80. Every branch
completes; the largest case has 669 vertices at or above its seed and 24
odd-return edges before leaving that region. The node cap is an inconclusive
outcome if reached. These certificates prove neither descent of every integer
nor descent of every smaller seed.

A rank monotone under all binary prefixes of u is false: graph edges 4->6->9,
followed by the binary prefix 9->4, make a cycle. Prefixes of n=2u-1 are a
different condition; a bounded first test there does not refute it. More
substantially, [[theory/g0_cycles/shifted_gcd/L2738_bounded_height_rank/_index|L2738]] constructs arbitrarily many increasing returns at
one common ratio 5/7 and proves that no bounded correction of logarithmic height
can decrease at every return. The exact family remains unclosed, so it does
not contradict global acyclicity.

Small odd cores do not propagate from one return to the next, even in the
common-ratio domain. At H=3,d=5,M=7 the exact path

    64,96,144,216,324,486,729,137,26

has six exponents one followed by two exponents four; its successive odd
cores are 1,137,13. At H=2,d=1, starting at 2^14, fourteen ones reach 4782969;
exponents seven and three then reach 112101 and 42038, with odd cores
112101 and 21019. These are permitted ordinary prefixes, not closed cycles.
They refute a local propagation assertion while leaving a whole-word anchor
bound available, as used in [[theory/g0_cycles/shifted_gcd/L2741_fixed_period_graph_exclusion/_index|L2741]].

The remaining next step is an unbounded arithmetic ranking or a cycle-only
certificate that survives these paths. Reusing a fixed return horizon or a
bounded height correction would not supply that input.
[[theory/g0_cycles/shifted_gcd/L2745_restricted_digit_potential/_index|The fixed additive digit extension also fails on the exact common-q map]].
[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/closure_route|The coupled return route]] instead retains two continuing
paths and obtains a contracting return on complete residue classes.
The union size certificate is false by L2739; it supplies no remaining
unproved selection premise.
