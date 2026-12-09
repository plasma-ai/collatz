---
name: theory/g0_cycles/nonlinear_supported_generation/L9118_positive_phase_mixture_descent
desc: "Positive phase moments give automatic ordinary integrality and strict maximum descent, with an exact binary obstruction."
tags: []
sources: []
id: L9118
statement: |
  Let x_j be one primitive nontrivial positive ordinary cycle of
  length l and exponent sum A. Put S_i(j)=sum_(t=0)^(i-1) a_(j+t).
  If alpha_j>=0 in Z[1/6] sum to1 with at least two positive entries,
  and integers 0=B_0<...<B_l=A satisfy sum_j alpha_j*2^S_i(j)=2^B_i
  for every i, then z_i=sum_j alpha_j*2^(S_i(j)-B_i)*x_(i+j)
  is a positive odd integer cycle with exact exponents B_(i+1)-B_i
  and all states strictly between the source extrema. Independently,
  every such source using only valuations1 and3 has a smaller cycle
  given by z_i=(2*x_i+x_(i+1))/3 for a_i=1 and
  z_i=(x_i+2*x_(i+1))/3 for a_i=3, with exponents
  (a_i+a_(i+1))/2. Thus a least-maximum nontrivial source cannot
  have all valuations in{1,3}. On any primitive word over{1,2},
  the stated moment equations admit only single-phase nonnegative
  solutions, even without the coefficient-denominator restriction.
  None of these assertions supplies frozen support or a universal
  ordinary-source construction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T20:50:48Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9118_positive_phase_mixture_descent

[[theory/g0_cycles/nonlinear_supported_generation/_index|..]]

[[theory/g0_cycles/nonlinear_supported_generation/L9118_positive_phase_mixture_descent/_proof|_proof]]: Positive phase moments give automatic ordinary integrality and strict maximum descent, with an exact binary obstruction.

***

**Standing.** Author-recorded, tier0. The [proof](_proof.md)
states the argument and its scope. No independent review is claimed.

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|joint carry and phase-mixture sketch]]
uses this result while retaining whole ordinary-source coverage and frozen
support as separate open obligations.

## Evidence

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/main.py

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/evidence/_index|evidence scope]]
distinguishes finite checks from the written all-period arguments.
This result does not prove L526.

## Roadmap

The stated positive phase-mixture descent and binary obstruction are closed at author standing (tier 0; no independent review or Lean formalization). Whole ordinary-source coverage and frozen-support payment remain open in [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/_index|the joint carry and phase-mixture sketch]].
