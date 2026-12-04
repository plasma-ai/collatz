---
name: theory/models_computation/pair_trace/L10718_periodic_pole_content
desc: "Complete source content for a single native periodic pole is exactly paid by backward carry agreement."
tags: []
sources: []
id: L10718
statement: |
  For any of the three native families (P,Q,{C0,C1}) specified in the
  proof, let Q^h*x_h=P^h*m+B_h be an actual finite positive integer prefix.
  Let gamma=s/t>0 in lowest terms be the pole of a periodic carry word,
  phased so its first symbol starts at h. Write P=3^p and d3=v3(C1-C0)<p.
  If k<=h is the number of backward matches between the actual past
  C_(h-1),C_(h-2),... and the periodic predecessors, capped at h, then
  gcd(t*P^h,t*B_h+Q^h*s)=3^min(p*h,p*k+d3).
  This formula is for one periodic pole; it is not a bound for positive
  mixtures of poles.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T06:50:00Z
updated: 2026-10-29T06:55:25Z
---

# theory/models_computation/pair_trace/L10718_periodic_pole_content

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10718_periodic_pole_content/_proof|_proof]]: Complete source content for a single native periodic pole is exactly paid by backward carry agreement.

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
