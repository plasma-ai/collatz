---
name: theory/models_computation/pair_trace/L10716_localized_source_saturation
desc: "Two sharp source forms generate the full congruence lattice over rationals with odd denominator."
tags: []
sources: []
id: L10716
statement: |
  Let m be an integer, H>=0, and let (A_1,B_1),(A_2,B_2) be integer
  pairs with A_i odd and positive, A_i*m+B_i divisible by 2^H, and
  v2(A_1*B_2-A_2*B_1)=H. Their span over Z_(2), the rationals with odd
  denominator, is exactly {(a,b) in Z_(2)^2: a*m+b in 2^H Z_(2)}.
  For a>0 the two spanning coefficients are nonnegative precisely when
  (a*m+b)/a lies between the two source centers (A_i*m+B_i)/A_i.
  Consequently any odd integer a in [2^H/J_high,2^H/J_low], with
  m>0 and J_low>=m, yields a primitive nonnegative integer pair
  (a,b), b=2^H-a*m, obtainable by a nonnegative odd-denominator mixture.
  Odd clearing of such a mixture of integer certificate rows is removed
  in full source content without losing binary precision.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:55:25Z
---

# theory/models_computation/pair_trace/L10716_localized_source_saturation

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10716_localized_source_saturation/_proof|_proof]]: Two sharp source forms generate the full congruence lattice over rationals with odd denominator.

***

The [proof](_proof.md) gives the full statement with definitions and retained boundary terms.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence/_index|Exact finite evidence checks the constructions and their scope]];
the universal statements rely on the proof, not on finite samples.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|The source-cone argument explains the remaining strict-price obligation]].
This claim does not settle L529.
