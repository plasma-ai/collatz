---
name: theory/g0_cycles/L2902_rational_binary_target_supplier/_refutation
desc: "A literal source and a complete graph rank rule out every smaller nontrivial binary target of admissible denominator."
tags: []
sources: []
created: 2026-10-26T06:06:41Z
updated: 2026-10-26T06:06:41Z
---

# theory/g0_cycles/L2902_rational_binary_target_supplier/_refutation

***

The claim being refuted is [[theory/g0_cycles/L2902_rational_binary_target_supplier/_index|L2902]]. A positive
word's numerator and conductor are odd and prime to three. Thus all its
reduced state denominators are equal and coprime to six, and all its state
numerators are odd. These facts also follow directly from the literal
recurrence by multiplication by 3 and division by powers of two.

At forcing 59 the primitive odd cycle is

    (217,355,281,451,353,559), exponents (1,2,1,2,1,3).

Dividing by 59 gives a positive rational 3x+1 source with minimum 217/59>3
and maximum 559/59. Any positive target of reduced denominator dividing 59
and strictly smaller maximum has the form n/59 with n odd and 1<=n<=557.
Its literal successor is

    n -> (3n+59)/2^v2(3n+59).

This is a COMPLETE finite vertex domain, with no cutoff on possible target
period. In its subgraph retaining only exponent 1 or 2, the only cycle is
59->59, the trivial value 1. The checker constructs and verifies a rank on
all 279 vertices: rank(59)=0; every other vertex either exits the permitted
subgraph at rank 1 or has rank 1+rank(successor). The largest rank is 8.

An independent whole functional-graph traversal on the same bounded interval
also finds the nonbinary cycle

    (1,31,19,29,73,139,119,13,49,103,23),

but no other binary cycle. Thus the failure is not a limited-period target
search. It survives any finite chain of denominator-preserving affine
operations, and includes all possible integer targets as a subdomain.
It does not refute a rule whose premise uses q=1 in an essential way.

balancing exponents is not a harmless arithmetic
normalization. Even allowing all target slopes and periods cannot guarantee
a smaller nontrivial binary target on the rational domain. A subsequent
binary reduction must use full ordinary integer closure beyond denominator
preservation; there is no supplied construction of that kind here.

## Certificate bridge and controls

The exact source vertices and exponents are retained in
[[research/g0_cycles/changing_mass_trace/evidence/_index|the shared evidence package]]. For a target
denominator 1, multiply its numerator by 59 to put it in the same graph;
for denominator 59 it is already there. Oddness and the strict maximum
give exactly the odd vertices 1,...,557. Exponent 1 or 2 is the exact
valuation of 3n+59 because the successor numerator is odd. An edge that
leaves this interval or has another valuation cannot belong to a target.

The rank assigns 0 only to 59 and 1 to every exiting vertex, then increases
by one against each remaining directed edge. The checker verifies the rank
equation on every vertex other than 59 and verifies the self-loop at 59.
A nontrivial directed cycle would force a strictly decreasing rank around
it, which is impossible. A separate traversal enumerates every cycle of
the unfiltered interval graph. This makes the finite domain exhaustive for
the stated arbitrary-period target problem.

Affine operations over Z[1/6] cannot introduce a new denominator prime
other than 2 or 3, or increase its valuation at a prime other than 2 or 3.
At a literal cycle the denominator is coprime
to six, so a finite chain preserves the stated denominator divisibility.
The obstruction therefore persists through every such chain ending in a
strictly smaller binary target. It does not apply to a method that changes
the denominator or uses q=1 essentially.

The sign and multiplier controls in the shared evidence remain literal
cycles. This refutation asserts existence of a rational obstruction, not
nonexistence of their integer cycles, and uses no statistical premise.
