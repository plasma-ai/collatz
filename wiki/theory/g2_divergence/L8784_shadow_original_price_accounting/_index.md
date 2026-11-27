---
name: theory/g2_divergence/L8784_shadow_original_price_accounting
title: "Shallow shadow returns retain their original excursion cost"
desc: "Local inverse contractions can undo earlier growth; later departures retain their original excursion cost."
tags: []
sources: []
id: L8784
statement: |
  For odd N>=3, put B=2^(3N-2), U=B-1 and n=8^N-5. Its first
  N spines are (U_j,2), U_j=(9/8)^j*B-1, 0<=j<=N-1, separated
  by three literal steps. Each top inverse port at j>=1 returns exactly
  to j-1, so j local factors 8/9 undo j forward factors 9/8 without
  strict original payment. Every path from the original vertex to a
  cheaper order either reaches the last shadow core or departs through
  a non-top inverse port at some j, reaching core at least
  12*(9/8)^j*B-13. The additional root top chain has no paid vertex.
status: proved
tier: 0
depends_on: ["L8774"]
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:20:01Z
---

# Shallow shadow returns retain their original excursion cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8784_shadow_original_price_accounting/_proof|_proof]]: Author-recorded argument with literal integer scope, dependency roles and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The argument and
exact checks have no independent review or formal verification. This is
not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/_index|shared local evidence]]
checks the finite witnesses and algebra at its stated scope; the quantified
conclusions use the written argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/_index|original-source coverage sketch]] states how this
result constrains the proposed descent and preserves the unresolved
minimum-conditioned supplier. No further obligation is claimed for this
statement beyond its author-recorded verification standing.
