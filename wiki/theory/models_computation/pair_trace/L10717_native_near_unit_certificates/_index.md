---
name: theory/models_computation/pair_trace/L10717_native_near_unit_certificates
desc: "Under infinite native realization, positive ordered rows reach the unit floor below the center and approach price one from above."
tags: []
sources: []
id: L10717
statement: |
  For (P,Q,{C0,C1}) equal to (9,8,{5,7}), (243,128,{251,287}), or
  (2187,2048,{2363,2491}), assume a fixed positive integer m realizes
  Q*x_(j+1)=P*x_j+C_j for all j>=0. Put r=Q/P and
  Z=m+sum_(j>=0) C_j*r^j/P. For each fixed M>=1, at every sufficiently
  large h there is a nonnegative discounted-pattern-flow certificate
  supported on earlier actual carry edges, with an integer carry row
  after odd clearing and primitive source pair (a,b), a>0,b>=0,
  a*m+b=D_h=Q^h*2^R, where R belongs to a fixed finite set depending
  on the recurrent M-pattern graph. Its normalized center D_h/a is
  strictly below Z and its price obeys
  1<a*Z/D_h<=1+Cmax*r^h/(m*(P-Q)). R includes q*M bits and any extra
  common next-block bits; all R bits must be supplied by actual source
  phase, not merely by M carry equations. The statement is conditional
  and does not assert existence of any such infinite integer realization.
status: proved
tier: 0
depends_on: [L10716]
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:55:25Z
---

# theory/models_computation/pair_trace/L10717_native_near_unit_certificates

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10717_native_near_unit_certificates/_proof|_proof]]: Under infinite native realization, positive ordered rows reach the unit floor below the center and approach price one from above.

***

The [proof](_proof.md) gives the full statement with definitions and retained boundary terms.

**Dependency roles.** [[theory/models_computation/pair_trace/L10716_localized_source_saturation/_index|L10716 supplies the odd-denominator source lattice and positive mixture]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean warrant is asserted.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/evidence/_index|Exact finite evidence checks the constructions and their scope]];
the universal statements rely on the proof, not on finite samples.

## Roadmap

The stated proposition is closed at author standing.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/ordered_cones/_index|The source-cone argument explains the remaining strict-price obligation]].
This claim does not settle L529.
