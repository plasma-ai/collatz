---
name: theory/models_computation/pair_trace/L10715_positive_ordered_source_cone
desc: "Positive ordered phase rows attain a bounded real center; their primitive arithmetic price remains open."
tags: []
sources: []
id: L10715
statement: |
  Let x_n be one ordinary positive integer shortcut Collatz orbit from m,
  lambda_n=3^o_n/2^n and theta_n=x_n/lambda_n. Assume theta_n tends to a
  finite Z and lambda_n tends to infinity. For every M>=1 there exist h>=1,
  rational z_j>=0 for 0<=j<h, and an integer phase-weighted carry-kernel
  row f on endpoints x_0,...,x_h, with positive rational scale alpha,
  such that its normalized coefficients u have total 1 and nonpositive
  proper prefix sums. Its endpoint values satisfy W_i=alpha lambda_i Theta
  for 0<=i<=M, where m<=Theta<=Z. In particular 2^M divides W_0>0.
  The complete original-source pair A=2^h alpha, B=A(Theta-m) consists
  of integers with A>0,B>=0 and Am+B=2^h W_0. No bound on h, alpha,
  or the primitive source coefficient relative to retained precision is asserted.
status: proved
tier: 0
depends_on: [L10714]
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:55:25Z
---

# theory/models_computation/pair_trace/L10715_positive_ordered_source_cone

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10715_positive_ordered_source_cone/_proof|_proof]]: Positive ordered phase rows attain a bounded real center; their primitive arithmetic price remains open.

***

The [proof](_proof.md) gives the full statement with definitions and retained boundary terms.

**Dependency roles.** [[theory/models_computation/pair_trace/L10714_phase_weighted_quotient_transport/_index|L10714 supplies the actual phase divisibility identity]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence/_index|Exact finite evidence checks the constructions and their scope]];
the universal statements rely on the proof, not on finite samples.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|The source-cone argument explains the remaining strict-price obligation]].
This claim does not settle L529.
