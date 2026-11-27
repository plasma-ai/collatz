---
name: theory/models_computation/pair_trace/L7768_binary_odd_run_primitive
desc: "Centered binary evaluations under multiplication by three have a bounded exact primitive through radius one half; actual even resets remain unpaid."
tags: []
sources: []
id: L7768
statement: |
  For positive odd n let B_n(r)=sum_d b_d(n)r^d and epsilon=b_2(n).
  For 0<r<1/sqrt(2), put mu_epsilon(r)=1+r/2+epsilon*r^2+r^3/(2(1-r)).
  There is a bounded real function V_r on positive odd integers satisfying
  V_r(3n)-V_r(n)=B_n(r)-mu_epsilon(r).
  At r=1/2 one can take sup_n |V_r(n)|<5/2; hence every ordinary odd core
  n and every K>=1 satisfy
  |sum_{j<K}(B_(3^j n)(1/2)-mu_epsilon(1/2))|<5.
  For arbitrary real weights w_j the exact weighted sum is
  w_(K-1)V_r(3^K n)-w_0 V_r(n)
   +sum_{1<=j<K}(w_(j-1)-w_j)V_r(3^j n).
  These statements concern one multiplication run and do not pay the
  even-reset terms of a general Collatz orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:10:48Z
---

# theory/models_computation/pair_trace/L7768_binary_odd_run_primitive

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7768_binary_odd_run_primitive/_proof|_proof]]: Centered binary evaluations under multiplication by three have a bounded exact primitive through radius one half; actual even resets remain unpaid.

***

The [proof](_proof.md) constructs finite cyclic primitives and derives
their spectral bound directly from an exact finite character identity.
No equidistribution assertion or unproved external result is a premise.
The finite residue cycles define a function evaluated on the same
ordinary positive integer throughout each run.

The [[research/spine_potential/fixed_source_phase_discrepancy/binary_run_corrector|actual-source reset calculation]]
gives a live four-step counterexample to using this primitive alone as
the complete local supplier. The theorem survives that test.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|evidence]]
checks all cyclic residues through bit 15, 1,360 exact Gauss identities,
long ordered runs and the ordinary-source reset family.

## Roadmap

Pay the signed even resets and the variation term for arbitrary dual
weights using further actual carry structure. Bounded unweighted
discrepancy alone does not give that estimate.
