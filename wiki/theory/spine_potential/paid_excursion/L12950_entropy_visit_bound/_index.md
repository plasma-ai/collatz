---
name: theory/spine_potential/paid_excursion/L12950_entropy_visit_bound
title: "L12950: Entropy visit bounds with the terminal correction"
desc: "Entropy visit bounds with the terminal correction."
tags: []
sources: []
id: L12950
statement: |
  For every 1/2<alpha<log_3 2 there is C_alpha such that every finite
  pairwise-distinct positive shortcut orbit x_0,...,x_L satisfies
  #{i<=L:x_i<=2^k}<=C_alpha 2^(H(alpha)k), where H is binary entropy.
  Thus every exponent theta>H(log_3 2) is valid for the count below X.
  The explicit exponent 20/21 follows from alpha=17/27. On a hypothetical
  positive coefficient survivor the exact four-step excursion optimum obeys
  Pi_m(H)>=(1/theta-1)log(H+1)-c_(m,theta). In particular its normalized
  liminf is at least 1/H(log_3 2)-1; no upper rate is proved.
status: proved
tier: 0
depends_on: [L6000, L6001]
created: 2026-10-30T00:00:00Z
updated: 2026-12-01T18:16:43Z
---

# L12950: Entropy visit bounds with the terminal correction

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_proof|_proof]]: Entropy visit bounds with the terminal correction.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531, clause (d), has an exponent below `H(log_3 2)` for the same count]]: `0.94932`, with a constant that is not effective. It adds a second window of parities to the recurrence of the proof here.

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 bounds the source carry product in the excursion consequence]]; [[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 supplies distinct survivor states and the no-divergence bridge]].

## Verification

[[research/spine_potential/paid_excursion/overlapping_relations/compactness/evidence/_index|The exact finite evidence]] retains and reconstructs the original-source witnesses and controls. It does not decide an asymptotic supplier or independently verify the analytic proof.

## Roadmap

The stated result is closed at author scope; the source-dependent upper supplier remains open. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/_index|The complete proof sketch and remaining arithmetic gap]] explain its use.
