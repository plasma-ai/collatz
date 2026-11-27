---
name: theory/g2_divergence/L8785_guarded_signed_edit_height_consumer
title: "Guarded signed edits transfer bounded envelopes with finite height charge"
desc: "Guarded signed zero edits transfer complete H2 envelopes; finite positive edit charge supplies literal divergence."
tags: []
sources: []
id: L8785
statement: |
  Let x,y be the shortcut orbits of positive ordinary integers n,m. Match
  their odd positions p_k,q_k and replace each input zero gap g by the output
  gap h, matching min(g,h) zeros and assigning deleted zeros to the next output
  one. Put Delta(t)=sigma(t)-t for this clock. Suppose H_x(t)=x_t/P_x(t)
  has finite limit R, input complete envelopes D_x(t)=sup_h(3d_x(t+h)-2h)
  are cofinally bounded, and fixed integers C,V>=0 satisfy Delta(v)>=Delta(t)-C
  for all v>=t and permit deletion of an entire nonempty zero gap only when
  both adjacent complete input odd runs have length at most V. If
  sum_k (2^p_k/3^(k+1))*(2^(q_k-p_k)-1)_+ is finite, y is divergent H2.
  Moreover D_y(sigma(t))<=max(D_x(t)+2C,3(C+1)V).
status: proved
tier: 0
depends_on: ["L4506"]
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Guarded signed edits transfer bounded envelopes with finite height charge

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8785_guarded_signed_edit_height_consumer/_proof|_proof]]: Exact argument, scope and controls at author standing.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent review or
formal verification is claimed. The target L528 remains open.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/evidence/_index|shared exact evidence]]
replays the finite witnesses at its stated scope. Its passing finite checks
do not prove an infinite realization or a whole-target supplier.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/signed_zero_edits/_index|original-integer signed-edit sketch]] explains this
result's role and its missing source-selection premise. This statement has
no remaining mathematical gap at its recorded author standing.
