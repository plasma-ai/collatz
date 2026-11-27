---
name: theory/g2_divergence/L8788_paid_pure_insertion_deadline
title: "Paid pure insertions have an integer mismatch deadline"
desc: "Exact integer mismatch deadlines constrain paid pure insertions by the original input's maximal height."
tags: []
sources: []
id: L8788
statement: |
  Let 0<m<n be positive integers whose shortcut parity tapes match through
  input time t>=1 by inserting j(t) output zeros and deleting no input bits.
  Put sigma(t)=t+j(t) and M(t)=max_(0<=s<=t) log2(T^s(n)). Then
  t<(j(t)+1)M(t). If the output multiplier P_m(sigma(t))>=1, then
  t<M(t)(M(t)+1). Hence no entire paid insertion with output multiplier
  tending to infinity exists for an input with M(t)=o(sqrt(t)).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Paid pure insertions have an integer mismatch deadline

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8788_paid_pure_insertion_deadline/_proof|_proof]]: Exact argument, scope and controls at author standing.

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
