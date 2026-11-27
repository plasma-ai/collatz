---
name: theory/spine_potential/paid_excursion/L12958_critical_energy_divergence
title: "L12958: Nonrational carries force critical energy divergence"
desc: "Nonrational carries force critical energy divergence."
tags: []
sources: []
id: L12958
statement: |
  Let h_n>=0 be summable, Gamma_j=m+sum_(i<j)h_i tend to Gamma>0,
  and w_j=(j+1)^(-2). In l2(w), let V be the closed span of the forward
  shifts of h. Then dist(Gamma_.,V)=Gamma dist(1,V), and 1 belongs to V
  if and only if the generating series of h is nonrational. The minimum
  sum_j (j+1)^2 beta_j^2 subject to source one and all carry rows zero
  is 1/(Gamma^2 dist(1,V)^2), interpreted as infinity at distance zero.
  If h is nonrational, every sequence of feasible finite systems with row
  heights tending to infinity has minimum energy tending to infinity,
  regardless of its finite widths. Thus for a nondecreasing width schedule
  the positive net energy increments have divergent sum and exceed C I_h
  infinitely often for every finite C, where I_h is the complete overlapping
  carry charge. This is conditional on the stated data, not a refutation
  of the ordinary-positive-source supplier L12956.
status: proved
tier: 0
depends_on: [L12949, L12953]
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T04:53:20Z
---

# L12958: Nonrational carries force critical energy divergence

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12958_critical_energy_divergence/_proof|_proof]]: Nonrational carries force critical energy divergence.

***

The [complete author argument](_proof.md) is recorded at tier 0.
There is no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12949_conserved_polynomial_rationality/_index|L12949 supplies the conserved-functional mechanism]]; [[theory/spine_potential/paid_excursion/L12953_hilbert_energy_and_carry_accounting/_index|L12953 supplies the exact energy ledger and summable carry budget]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The exact evidence and its finite scope]] retain
the required original sources, vectors, endpoints and controls. The analytic
proofs are textual; finite checks do not prove an asymptotic estimate.

## Roadmap

The stated assertion is proved at author scope. It supplies no native
asymptotic upper payment. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/_index|The full source-payment argument]]
states the remaining gap and the tested repairs.
