---
name: theory/models_computation/pair_trace/L10711_local_slack_feature_obstruction
desc: "A positive ordinary source defeats every finite homogeneous potential using odd-run depth, fixed ternary residue and exact slack."
tags: []
sources: []
id: L10711
statement: |
  For the positive shortcut map put x_n(m)=T^n(m), lambda_n(m)=3^o_n(m)/2^n,
  where o_n counts odd inputs, and let phi_K be the endpoint window of L10707.
  Fix integers R>=1 and K>=0. There is no family of finite functions
  f_(m,z)(r,c,y)>=1 such that lambda_n(m)^(1/4)
  f_(m,z)(v2(x_n(m)+1),x_n(m) mod 3^R,lambda_n(m)z-x_n(m))
  is nonincreasing on every actual positive-source surviving transition
  whose endpoints satisfy phi_K(x)<=y. A counterexample is
  m=2^(3L+3)3^R-5, z=m+5, L>=K+1: a 110 block preserves all three
  displayed features and multiplies lambda by 9/8, while all its states
  remain unpaid through depth K. The functions may depend on the fixed
  original source and cut, but not separately on time or its full history.
  This does not refute a potential restricted to true infinite critical
  boundaries, or one retaining growing arithmetic or history data.
status: proved
tier: 0
depends_on: [L10707]
created: 2026-10-29T01:50:00Z
updated: 2026-10-29T02:04:07Z
---

# theory/models_computation/pair_trace/L10711_local_slack_feature_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10711_local_slack_feature_obstruction/_proof|_proof]]: Repeated 110 blocks preserve the stated exact local data while their coefficient grows.

***

[The proof](_proof.md) refutes the specified extension of a local corrector
to finite unpaid transitions. This is a declared-class obstruction, not a
barrier to every fixed-source signed method and not a refutation of L529.

## Standing and verification

Author-recorded, tier 0; no independent review or Lean warrant.
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/evidence/_index|Executable evidence]]
reconstructs the ordinary sources, exact slack, finite bank depths and gain.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/anchored_current/finite_cut/arithmetic_boundary|The arithmetic repair]]
retains growing pole data and the original-source price. It pays certain
repetitions, while the full signed supplier remains open.
