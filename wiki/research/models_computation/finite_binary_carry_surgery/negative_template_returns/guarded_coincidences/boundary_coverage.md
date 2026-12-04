---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/boundary_coverage
desc: "Permitted endpoint charts need not extend to intermediate source rows, even with a full native affine transport or a closed offset control."
tags: []
sources: []
created: 2026-10-28T12:19:00Z
updated: 2026-10-28T12:19:00Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/boundary_coverage

## Boundary charts do not propagate through a block

A full affine native transport only requires charts at its two endpoints.
The [[theory/models_computation/L8441_intermediate_chart_coverage/_index|intermediate-row propagation assertion is refuted by L8441]]. This distinction is essential to the
[[theory/models_computation/L8439_terminal_boundary_excess_budget/_index|terminal boundary budget]], which counts actual
boundary visits and proves no all-row coverage premise.

An exact original-unit example uses only equal anchors. Put

    F0(x) = -68+(x+68)/27 = (x-1768)/27,
    F1(x) = -1+(x+1)/12 = (x-11)/12,
    U = 0111100010101000100,
    V = 0(10)^10.

The actual source segment is

    1822,911,1367,2051,3077,4616,2308,1154,577,866,
    433,650,325,488,244,122,61,92,46,23.

F0(1822)=2, F1(23)=1. The output follows 21 terminal steps; the input takes
19 steps with 8 odds. Exact affine coefficients satisfy

    T_V F0 = F1 T_U.

Indeed the slope ratio is (1/12)/(1/27)=9/4, as required by input type
(19,8) and output type (21,10); endpoint equality proves the remaining
constant equality, which the checker also checks directly. Every physical
row is an ordinary unit row and every output is at most 2.

At intermediate source row 433 there is no allowed chart to either terminal
row, even allowing independent input/output anchors and every positive
prime-to-six numerator content. The terminal numerator cores are

    {1,7,11,13,19,23,31,35,43,83,137},

whose divisor set is

    S = {1,5,7,11,13,19,23,31,35,43,83,137}.

But core_6(433+a), for a in the displayed order of P, is

    217,73,55,443,25,229,235,61,515,79,247,131,569,167,467.

None belongs to S. A chart with no prime-to-six denominator would require
core_6(433+a_i) to divide core_6(z+a_o). This is impossible regardless of
which determinant divisors are allowed in its numerator.

This is a unit-path counterexample to the claimed propagation implication,
not a nonterminal unit cycle. A separate closed integer control rules out
repairing that implication by closure alone. At q=13, the complete source
cycle through 131 has type (24,15), maximum 2786. The output cycle through
211 has type (8,5), maximum 1688. The one boundary chart

    F(x) = -37q+2(x+37q) = 2x+37q

sends 131 to output phase 743. One input winding and three output windings
give a full affine identity and strict whole-maximum descent. Nevertheless
source rows 1048 and 524 have no chart to any output phase in the entire
mixed-anchor/numerator-divides-D class. Here D=2428309. This is a closed
offset control, not a counterexample to unit cycle exclusion.


## Correct scope

These witnesses refute the propagation implication. They do not refute a
terminal-exclusion theorem for hypothetical nonterminal unit cycles.
If every input transport has length at most B and at most A distinct source
rows can be terminal boundaries, determinism gives N_X<=BA: every primitive
phase is one of the first B successors of a boundary. Without that extra
hypothesis it cannot be inferred from arithmetic counting alone. The
terminal excess budget supplies a different unconditional necessary bound.

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/guarded_coincidences/evidence/_index|exact re-runnable evidence]] reconstructs both witnesses, exhaustively tests their declared finite anchor classes, and checks both affine coefficients. Standing is author-recorded.
