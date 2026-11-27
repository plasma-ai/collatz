---
name: theory/g2_divergence/L4840_integrated_residue_nonpositivity
title: "Integrated residue nonpositivity fails for finite positive tapes"
desc: "A four-state forcing-failing graph polynomial has strictly positive integrated logarithmic and resolvent mixed cells, certified with a deterministic quadrature error."
tags: []
sources: []
id: L4840
statement: |
  For every finite sequence of positive integers x_0,...,x_(N-1),
  let Q=sum_(t<N)s^(t+1)u^(T(x_t)) for the positive shortcut 3x+1 map.
  For every lambda>0, both full-torus integrals of the first mixed
  2-by-3 residue cells I_00 and J_00 of L4838 are nonpositive.
status: refuted
tier: 0
depends_on: [L4838]
created: 2026-10-27T23:19:21Z
updated: 2026-10-27T23:23:38Z
---

# Integrated residue nonpositivity fails for finite positive tapes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4840_integrated_residue_nonpositivity/_refutation|_refutation]]: Author refutation of L4840: A four-state forcing-failing graph polynomial has strictly positive integrated logarithmic and resolvent mixed cells, certified with a deterministic quadrature error.

***

**Standing.** Author-recorded refutation, tier 0. [[theory/g2_divergence/L4838_mixed_residue_rectangle/_index|L4838 defines the integrated cells]]. The finite tape (202,208,206,212), at lambda=1, gives I_00>3/100 and J_00>1/50.

This is deliberately a claim about arbitrary positive tapes. The tape is not an original Collatz history, and the witness is not at r>=3. It does not refute an integrated original-source estimate or a useful-scale amortized bound. Its failed equation T(202)=101!=208 is the additional structure a successful arithmetic argument must use.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/evidence/_index|evidence entry point reruns Arb quadrature with a proved analytic error]], rather than importing numerical success output.

## Roadmap

The universal positive-tape sign rule is refuted. An estimate retaining the exact ordinary successor equations remains open. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/_index|The signed residue construction states the remaining payment and its controls]].
