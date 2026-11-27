---
name: theory/models_computation/L7729_finite_ray_catalogue_separation
title: "Finite literal ray catalogues have bounded shared suffixes"
desc: "Distinct limiting fractions prevent a fixed finite branch catalogue from supplying unbounded common high suffixes of opposed return rays."
tags: []
sources: []
id: "L7729"
statement: "Fix finite collections of nonempty shortcut 3x+1 parity words: expanding words with 3/2<=3^K/2^L<2 for top returns (1,2), and contracting words with 1/2<=3^K/2^L<2/3 for top returns (2,1). Among all their guarded fixed-top returns at arbitrary depths m>=2, the lengths of common high suffixes of the least-significant-first low words are bounded, even when the two depths differ."
status: "proved"
tier: 0
depends_on: ["L7727"]
created: "2026-10-28T04:00:00Z"
updated: 2026-10-28T04:13:44Z
---

# Finite literal ray catalogues have bounded shared suffixes

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7729_finite_ray_catalogue_separation/_proof|_proof]]: Author-recorded proof with its exact domain, integer guards and limitations.

***

The [author proof](_proof.md) establishes the exact frontmatter statement
at tier 0. No independent review or formal verification is claimed.

[[theory/models_computation/L7727_literal_return_guards/_index|L7727 supplies the fixed-top equation with its range and divisibility guards]].

**Evidence.** [[research/models_computation/automatic_order_compatibility/centre_renewal/evidence/_index|The shared exact replay]]
checks the finite witnesses, native guards and control cases. Its finite
tests do not independently certify the general argument.

## Roadmap

The stated result has no remaining proof obligation at author standing.
[[research/models_computation/automatic_order_compatibility/centre_renewal/_index|The construction toward an all-edge comparison]]
retains the missing renewal and coverage steps; the Collatz target remains open.
