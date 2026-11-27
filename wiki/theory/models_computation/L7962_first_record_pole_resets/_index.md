---
name: theory/models_computation/L7962_first_record_pole_resets
desc: |
  L7962: Finite rational-pole credits have unbounded resets even across consecutive first-record excursions.
tags: []
sources: []
id: L7962
statement: |
  Let T be shortcut3x+1. For a finite nonempty S subset Q, real
  weights c_p, and real a, define H_S(x)=max_{p in S}(v2(x-p)-c_p)
  and V(x)=log2(x)+a*H_S(x) away from the poles. For every
  epsilon<log2(3/2), no choice of S,c_p,a satisfies
  V(T^n(x))-V(x)<=epsilon*n for all positive integers x and first
  times n>=1 with T^n(x)>x (and both endpoint potentials finite).
  If -1 belongs to S and a>0, the potential gain is unbounded on
  a family of such excursions of one fixed length; thus even adding
  a fixed constant to the right side fails in that case.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:57:20Z
---

# theory/models_computation/L7962_first_record_pole_resets

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7962_first_record_pole_resets/_proof|_proof]]: Finite pole credits reset at the first next record across a fixed number of native steps.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
formal verification is claimed.

The conclusion rules out this uniform finite-pole potential on all
first-record excursions. It does not rule out an eventual condition along
one prescribed divergent orbit: the counterexample family varies its
initial integer. No assertion of divergence is made.

**How to verify.** The [proof](_proof.md) constructs the family for any
finite pole set. The
[[research/record_depth_duality/evidence/_index|finite evidence]] checks
native first-record paths for both signs at three and for plus-five,
including $126,63,95,143$.

## Roadmap

The obstruction is closed at author-recorded standing. The
[[research/record_depth_duality/fast|FAST route]] still needs a justified
restriction on divergent records or a different global arithmetic charge.
