---
name: theory/g2_divergence/L4292_short_relation_nonzero_evaluation
title: "Short source-preserving relations need not evaluate nonzero"
desc: "A positive integer paired-macro history with distinct windows has a short constant-column relation of nonzero source coefficient and zero evaluation."
tags: []
sources: []
id: L4292
statement: |
  Proposed implication: put p=243,q=128,R=115. Let m>=1,d=2m and
  let positive integers v_0,...,v_{d+m} and bits epsilon_0,...,
  epsilon_{d+m-1} satisfy qv_{j+1}=pv_j-9+epsilon_j. Suppose the
  d+1 length-m windows at starts 0,...,d are pairwise distinct.
  If gamma in Z[X] has degree d, H=||gamma||_1<q^m/2,
  gamma(p/q) is nonzero, and sum_i gamma_i epsilon_{j+i}=t for
  every 0<=j<m, then R sum_i gamma_i v_i+t-9 sum_i gamma_i is
  nonzero. [map: shortcut 3x+1 through the paired 32/23 macros]
status: refuted
tier: 0
depends_on: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:30:38Z
---

# Short source-preserving relations need not evaluate nonzero

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_refutation|_refutation]]: An exact convergent positive integer orbit realizes the distinct-window zero-line witness, retaining all original-prefix precision and content.

***

**Standing.** Author-recorded refutation, tier 0, by Plasma AI. The
[refutation](_refutation.md) supplies one fixed positive integer and an
exact relation satisfying every hypothesis but having zero evaluation.
Its full shortcut orbit reaches 1; no divergent orbit is claimed.

[[theory/g2_divergence/L4291_short_column_source_deflation/_index|Source-factor deflation removes symbolic cancellation]]
from short relations. This witness has no source factor, locating the
further gap at evaluation on the original integer. It does not refute
weighted dominance or an existence theorem selecting another relation.

## Roadmap

The finite implication is refuted. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_return_relations/supply|uniform weighted nonzero selection problem]]
and arbitrary-H2 alignment remain open. This is not a refutation of L528
or of an eventual supplier on a divergent orbit.


## How to verify

Read the refutation and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/_index|shared exact evidence, which states its finite scope]].
From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/paired_carry_relations/evidence/main.py
~~~
