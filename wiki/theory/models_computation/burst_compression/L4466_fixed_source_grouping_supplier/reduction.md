---
name: theory/models_computation/burst_compression/L4466_fixed_source_grouping_supplier/reduction
title: "The supplier is equivalent to L528"
desc: "Complete anchor coverage and the fixed-dimensional budget turn a cofinal supplier into the whole target."
tags: []
sources: []
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# The supplier is equivalent to L528

***

Use the shortcut map T(n)=(3n+1)/2 at odd n and n/2 at even n.
Write d_t=v_2(T^t(n)+1); a present-dominated time t satisfies
3d_t-2t >= 3d_s-2s for every s>=t. H2 asserts cofinally many such times
with d_t bounded. These are the conventions of
[[theory/spine_potential/L528_g2_prime_top_density_kill/_index|the target L528]].

Suppose that target has a counterexample. After the finite initial even
tail, the same orbit has one fixed original odd integer. The
[[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/anchors|complete-burst anchor bridge]] converts its
cofinal shallow pd times to odd pd times, allowing a terminal odd-run
scaling by a power of three. This preserves P and multiplies the actual
height by exactly that power of three. A shallow anchor does not make
the preceding burst-start depth shallow.

If the claimed supplier holds, fix its m and delta and use its cofinal
windows, all rooted at that fixed original. Their heights tend to infinity:
their X coordinates contain at least one additional factor of three for
each complete burst. Cofinality cannot stay in one finite positive odd
or even run. The finiteness version of [[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/_index|L4461]] then
contradicts P<=H^(-delta). This proves supplier implies L528.

Conversely L528 makes the supplier's universally quantified premise empty,
so it implies the supplier vacuously. The supplier is equivalent to the
target, not a strictly weaker keystone. No independent referee conclusion
is claimed. Replacing fixed-root prefixes by moving starts would retain
their actual source cores and requires a new stated supplier; this proof
does not erase them.

The signed P5 budget closes an additional algebraic exception, but no
reduction of all H2 orbits to P5 is known here. The restricted no-33
ordinary-integer problem is therefore an informative unresolved instance,
not a coverage theorem.
