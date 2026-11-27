---
name: theory/models_computation/burst_compression/L4461_positive_burst_group_budget
title: "Positive complete-burst group budget"
desc: "Positive groups of arbitrarily many complete bursts obey a fixed-dimensional budget with every primitive core retained."
tags: []
sources: []
id: L4461
statement: |
  For every fixed m>=1 and delta>0 there is c>0 such that every vector
  (X,G_1,...,G_m) obtained by partitioning the positive deposits of any
  complete 3x+1 burst window into m nonempty positive groups has full form
  product P>=c*H^(-delta), where H is the actual maximum coordinate. The exact
  product is core_(2,3)(v_0)*product core_(2,3)(G_l)/2^D. The bound is
  independent of the number of bursts, but not asserted uniform in m or delta.
status: proved
tier: 0
depends_on: [L4460]
created: 2026-10-27T16:43:58Z
updated: 2026-10-27T16:43:58Z
---

# Positive complete-burst group budget

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/_proof|_proof]]: All binary separators, ternary contents and primitive source factors remain in the grouped product.

[[theory/models_computation/burst_compression/L4461_positive_burst_group_budget/anchors|anchors]]: Even anchors pull back to odd anchors, and terminal odd-run scaling preserves the exact form product.

***

**Statement.** For every fixed m>=1 and delta>0 there is c>0 such that every vector (X,G_1,...,G_m) obtained by partitioning the positive deposits of any complete 3x+1 burst window into m nonempty positive groups has full form product P>=c*H^(-delta), where H is the actual maximum coordinate. The exact product is core_(2,3)(v_0)*product core_(2,3)(G_l)/2^D. The bound is independent of the number of bursts, but not asserted uniform in m or delta.

**Current verification record.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/burst_compression/L4460_distinguished_subsum_budget/_index|L4460 excludes the exceptional subspaces]].

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/evidence/_index|exact finite checks and their domain]]
retain ordinary positive realizers, full products and controls. They do not
prove an infinite-orbit assertion or independently verify the prose.

## Roadmap

The stated result has no unresolved mathematical step in the author argument; independent review remains absent.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/_index|whole implication and remaining gaps]] explain
what these results establish toward the bounded-depth divergence target.
