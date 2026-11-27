---
name: theory/g1_tower/L3732_complete_return_phase_reversal
title: Signed phase reversal on a complete ternary deep return
desc: Source 7 has positive leading payment at order eight but negative full payment; exact moments and interval-certified Haar bounds refute local-sign and perturbative shortcuts.
tags: []
sources: []
id: L3732
statement: |
  Use the signed payment S and heat contrast K of L3731 for the
  ordinary positive 3x+1 shortcut orbit. At source 7 and cuts N=3,M=5,
  the states are 7,11,17,26,13, comprising a depth-three odd run
  and its entire following halving return. The colored moment
  differences satisfy Delta_1=...=Delta_7=0 and Delta_8=9408,
  whereas S(1)<-2*10^(-6). Thus S(lambda)=1176lambda^8+O(lambda^9)
  is positive for sufficiently small positive lambda, but negative
  at lambda=1; K(t)=(7/30)t^8+O(t^9) is positive near zero and
  negative somewhere. At source 10, cuts 1,6, S<-0.02 and
  Delta_1=Delta_2=0, Delta_3=72. At source 9, cuts 1,3, S=0
  and Q>=(log 2)/2; at cuts 11,14, M_14-M_11>0.08.
  These finite failures do not refute a cofinal source-dependent H1 budget.
status: proved
tier: 0
depends_on: [L3731]
created: 2026-10-28T00:07:05Z
updated: 2026-10-28T00:20:35Z
---

# Signed phase reversal on a complete ternary deep return

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3732_complete_return_phase_reversal/_proof|_proof]]: Exact colored circuits and a Chebyshev-to-Haar interval certificate prove negative full payments, despite an even first relation on source 7.

[[theory/g1_tower/L3732_complete_return_phase_reversal/evidence/_index|evidence/]]: Exact colored convolutions and deterministic Arb root-grid certificates for the negative complete payments and positive return mass cost.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) includes
the exact first relations and the reduction of the Haar bounds to finite
interval calculations. The [evidence](evidence/_index.md) recomputes those
calculations with 96-bit Arb intervals. Neither the reduction nor the
whole claim has independent review or a Lean warrant.

The weighted quantities, expansion conventions and full correction are
those of
[[theory/g1_tower/L3731_complete_signed_return/_index|L3731]].
This result rules out nonnegative payment at every complete return and
continuation of a favorable first even relation to full coupling. The
same source 10 admits full multiplier energy 14 at every cut N>=6,
so its negative local payment coexists with global amortization.

Here Delta_k=integral|F+B|^(2k)-integral average_w|F+wB|^(2k),
with w an independent circle phase. S(lambda) is the analogous
difference of logarithmic masses after scaling both graphs by
sqrt(lambda), so S(1)=S. The measure in each variable is normalized
Haar measure. The proof states both convergent expansion ranges.

## Roadmap

The finite counterexamples and sign reversal are closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/signed_returns|remaining source estimate]]
concerns complete signed sums over cofinal returns, with a source-dependent
allowance. None of these eventually bounded examples is an H1 source.
