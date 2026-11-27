---
name: theory/models_computation/L11247_commuting_filter_inverse_bound
title: "Commuting filters price a complete contact inverse"
desc: "A filtered column norm bounds the entire integer family without a filter denominator charge; late sparse-period defects give a restricted rate."
tags: []
sources: []
id: L11247
statement: "Use the normal binary contact matrix of L11244, with D=J+1 and K=2J-1. For any K independent product columns C0, put delta=abs(det C0), A0=delta C0^(-1), B0=A0 S C0. The integer quadratics Ga=delta Za-sum_b(B0)_(b,a)Pb have contact K and are jointly nonzero at every positive native source. For every real unit-constant filter f, T=f(S)C0 satisfies delta T^(-1)f(S)=A0 and delta T^(-1)ST=B0. If every selected column of T has Euclidean norm at most M, the complete coefficient payer is at most 4(K+1)M^K. In particular, if d>=5, J=d-1, the first 2d binary letters are two copies of a period-d mask with w ones and first bit 1, and at most h flips from its periodic continuation occur at positions 2d through 3d-4, then normality gives a full useful family with payer at most 4(K+1)(2w+h)^(3K/2). For 2w+h<=16 this is at most 4(K+1)64^K. Every member retains the full L11244 primitive original price; no cofinal occurrence or uniform bound for general native words is asserted."
status: proved
tier: 0
depends_on: [L11244]
created: 2026-10-30T01:06:39Z
updated: 2026-10-30T01:06:39Z
---

# Commuting filters price a complete contact inverse

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11247_commuting_filter_inverse_bound/_proof|_proof]]: Unit Toeplitz filters bound the entire integer family; sparse-period defects give an explicit exponential coefficient rate.

[[theory/models_computation/L11247_commuting_filter_inverse_bound/evidence/_index|evidence/]]: Whole integer families, complete original prices and exact rational minimax witnesses.

***

**Standing.** Proved at tier 0 by the [author argument](_proof.md).
The [evidence](evidence/_index.md) checks whole integer families and full
original prices, including rational filters and exact minimax witnesses.
There is no independent review or Lean proof.

**Dependency role.**
[[theory/models_computation/L11244_cofinal_useful_contact_families/_index|L11244 supplies full product rank, boundary shifts and the complete native primitive price]].
The selected-square proof retains all integer coefficients and source terms.

Filtering a fixed selection leaves its actual payer unchanged. Its benefit
is an estimate or a different column selection. A reduced radius need not
reduce the payer after selection changes. The sparse-period class already
has a cheaper positive period-row exclusion; this result proves its inverse
construction, not a new native termination case.

## Roadmap

The stated construction and restricted bound are proved at author standing.
The general cofinal source-conditioned radius bound is open. It is a
sufficient supplier and does not replace the weaker full-image target.
The [[research/models_computation/source_arithmetic_tools/logarithms/inverse_filters|repair analysis retains the mean-energy counterexample and exact minimax first tests]].
