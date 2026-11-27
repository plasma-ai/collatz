---
name: theory/g2_divergence/L10303_guarded_map_small_window_equivalence
title: "Guarded ceiling runs and the critical nearest-integer window"
desc: "For coprime q<p<2q, an infinite positive run on residues zero and minus one is equivalent to an all-time nearest-integer window of radius 1/p."
tags: []
sources: []
id: L10303
statement: |
  Let p,q be coprime integers with q>=2 and q<p<2q. On positive
  integers h define the partial map h -> ceil(p h/q), allowed only when
  h mod q is 0 or q-1. The following are equivalent: some positive integer
  has an infinite allowed run; some real eta>0 satisfies
  ||eta(p/q)^j||<=1/p for every integer j>=0, where ||x|| is distance to
  the nearest integer; some real eta!=0 satisfies this inequality for all
  sufficiently large j. In the correspondence, with e_j the indicator of
  h_j=-1 mod q and m_j=(h_j+e_j)/q, eta=lim_j m_j(q/p)^j and
  r_j=eta(p/q)^j-m_j=(-e_j+(1-q/p)sum_(k>=1)e_(j+k)(q/p)^(k-1))/p.
  For an infinite positive run, 0<|r_j|<1/p and e_j=1 exactly when r_j<0.
  No nonexistence of such a run or such an eta is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:28:38Z
---

# Guarded ceiling runs and the critical nearest-integer window

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10303_guarded_map_small_window_equivalence/_proof|_proof]]: For coprime q<p<2q, an infinite positive run on residues zero and minus one is equivalent to an all-time nearest-integer window of radius 1/p.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or formal verification is asserted.

Read the [argument](_proof.md) for the precise construction and its limits.
The [native applications](../../../research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/small_windows.md) use the stated domains; the eleven-step digit map is not this general guarded map.

## How to verify

Read the proof and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared exact evidence]].
The finite checks supplement the general proof; they exclude no infinite
ordinary Collatz language.

## Roadmap

The stated result is complete at author scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]] retains the
unresolved original-source cumulative bound and its ordinary-source conditions.
