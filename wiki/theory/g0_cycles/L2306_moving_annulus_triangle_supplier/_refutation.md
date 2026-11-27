---
name: theory/g0_cycles/L2306_moving_annulus_triangle_supplier/_refutation
desc: "Three literal rational sources defeat all ordinary pairs and single canonical triangles over every common annulus phase."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# theory/g0_cycles/L2306_moving_annulus_triangle_supplier/_refutation

## Roadmap

Reduce all common annulus boundaries to three patterns per unordered
triple, retaining the actual primitive divisor and equal-height fallback.
Exhaust those patterns and every ordinary pair on three literal sources.

## Three phases per triple suffice

Begin with one common annulus and order a triple by its distinct placed
values $u_i<u_j<u_k$, with weights $(l_i,l_j,l_k)$. Move the lower
boundary through a factor of two. Ignoring a common doubling of all
weights, the possible triples are exactly

$$
(l_i,l_j,l_k),\qquad(2l_i,l_j,l_k),\qquad(2l_i,2l_j,l_k).
$$

Their increasing placed orders are respectively $(i,j,k)$, $(j,k,i)$,
$(k,i,j)$. Events from other labels do not affect these three weights.
The endpoints have the preceding pattern. Every further factor-of-two
interval repeats these patterns up to common scaling, which changes a
value only by a power of two and leaves its norm unchanged.

For each pattern use the actual integer gcd of its weight-difference
vector; the gcd can have a nonunit factor. When all three weights coincide,
use the stated $(1,-2,1)$ fallback in that pattern's actual placed order.
There is no replacement of this vector by an arbitrary three-label kernel
element.

As an additional algebra check, before primitive division the first raw
value is $V_0=\sum_{\rm cyc}l_i(l_j-l_k)x_i$. The next two are

$$
V_1=2V_0+l_jl_k(x_k-x_j),\qquad
V_2=2V_0+2l_il_j(x_i-x_j).
$$

These formulas alone do not allow division by a desired nonunit; the
coefficient gcd must still be computed.

## Complete finite refutations

Use W2 from
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|the original selector refutation]],
W4 from
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|the distinct-small-norm refutation]],
and P from
[[theory/g0_cycles/L2301_pair_norm_gap_supplier/_index|the pair-gap refutation]].
Their exponent words are retained with those claims. The present evidence
reconstructs their literal cycles afresh, without assuming those claims'
absence computations.

Each source has period 306, exponent total 485, a common reduced
denominator of 476 bits, all states above one and exact positive $3x+1$
valuations. Each has 46,665 ordinary pairs and
$3\binom{306}{3}=14,186,160$ canonical phase presentations. The exact
replay tests every one. No value is zero or strict. The minimum norm over
the entire family has the following exact rational brackets:

| Source | Minimum norm lies in |
| --- | --- |
| W2 | $(1.561,1.562)$ |
| W4 | $(2.873,2.874)$ |
| P | $(1.519,1.520)$ |

Any one source refutes the assertion. The three retained tests show that
the phase enlargement does not automatically repair the earlier examples.
This is a complete enumeration of the finite selector family on each
stated source, not a census of cycles or an all-height induction.

## Scope and controls

The assertion concerns one canonical triangle at a time. It does not
include two-member norm-gap combinations, the bounded pair-plus-triangle
family, arbitrary unit coefficients, or ideal generation. Those remain
different assertions on the
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/_index|current sketch]].

All placements use one common boundary and the source's actual states.
For an integer source every nonzero coefficient value is an integer, so
its norm is at least one. The same exact procedure preserves the negative
$3x-1$ controls through five and seventeen and the $5x+1$ controls through
thirteen and seventeen. The refutation is of a rational supplier and says
nothing contrary to the integer-cycle target.
