---
name: theory/g2_divergence/L9385_sparse_odd_deletion
title: "Sparse deletion of odd steps transfers divergent H2 orbits"
desc: "Eventual parity domination controls all future depths; a cofinally sublinear deletion count then transfers divergence."
tags: []
sources: []
id: L9385
statement: |
  Let x,y be actual positive shortcut Collatz orbits, with parity bits
  e_t,delta_t and cumulative odd counts q_x(t),q_y(t). Suppose x is
  divergent and H2, delta_t<=e_t for all sufficiently large t, and
  liminf_{t->infinity}(q_x(t)-q_y(t))/t=0. Then y is divergent and H2.
  In fact eventually d_y(t)<=d_x(t) and D_y(t)<=D_x(t), with the
  full depth envelopes D(t)=max_{s>=0}(3v2(x_{t+s}+1)-2s).
status: proved
tier: 0
depends_on: [L4506, L9383]
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:55:36Z
---

# Sparse deletion of odd steps transfers divergent H2 orbits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9385_sparse_odd_deletion/_proof|_proof]]: Full-future domination, exact integer state updates, and the cost of retaining a positive ordinary output.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The [argument](_proof.md) includes the exact
integer counter, its positivity cost, and the necessary infinite-deletion
qualification for a nonmerging proper output.

**Dependency roles.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 consumes the full envelope inequality for H2]];
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 consumes the cofinally sublinear odd-count loss for divergence]].

**Role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|infinite affine transport sketch]]
seeks one fixed proper ordinary output satisfying these hypotheses.
Unbounded coefficient denominators are allowed only on that same paid
pair; a formal counter sequence does not supply it.

## Roadmap

The conditional consumer is proved. Ordinary source coverage and the
sublinear-deletion bound are open. The written argument verifies the
consumer; the research evidence checks exact finite counter paths and
failed proposed suppliers.
