---
name: theory/models_computation/pair_trace/L6080_inverse_first_crossing
desc: "A prefix-free inverse-clock crossing gives a sign-neutral K^-2 residue bound for the three-map and K^-1 for the five-map."
tags: []
sources: []
id: L6080
statement: |
  For d in {3,5}, sign in {-1,1}, K>1 and integer m>=0,
  the proportion of endpoints modulo d^m admitting a formally integral
  inverse path with at most m odd branches and homogeneous clock
  H=d^k/2^ell>=K is at most K^(-theta), where theta=2 for d=3
  and theta=1 for d=5. The corresponding Haar bound holds for
  arbitrary finite inverse paths. Positivity is not assumed; requiring
  positive integer states can only reduce the event.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:44:29Z
---

# theory/models_computation/pair_trace/L6080_inverse_first_crossing

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6080_inverse_first_crossing/_proof|_proof]]: First crossings form a prefix-free family whose clock-weighted validity masses sum to at most one.

[[theory/models_computation/pair_trace/L6080_inverse_first_crossing/evidence/_index|evidence/]]: Exact first-crossing words and signed endpoint residue unions.

***

The [proof](_proof.md) stops at the first crossing of the clock.
The sign does not enter the estimate. It is an upper bound on a residue
event, not a lower bound supplying a head at one fixed positive source.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/source_minima/inverse_arrival|inverse-arrival analysis]] explains why this
bound and transported old heads do not settle the original-source supplier.

## Verification

Author-recorded, tier 0. The [evidence](evidence/_index.md) enumerates the
complete small crossing families and their endpoint residue unions for
both signs. The infinite statement rests on the proof, not on that test.
No independent review or novelty claim is made.

## Roadmap

The stated upper bound is proved at author standing. Fixed-source
arrival is a separate open input.
