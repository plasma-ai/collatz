---
name: theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows
desc: "Four fixed affine contractions give actual smaller divergent sources on the aperiodic macro code {110,110101}, with a complete fixed-form extension test."
tags: []
sources: []
id: L6077
statement: |
  Let A=110 and B=110101 for the positive shortcut 3x+1 map.
  For every positive integer n with an infinite concatenation of A and B,
  the four maps F(x)=p*x+q in the proof's table give positive integer
  sources below n with divergent actual orbits and finite completion
  L(F(n))=p*L(n). Their slopes are 1/4,3/8,11/16,9/16. The same
  fixed map transports any finite macro prefix with its original price.
  These are exactly the rational fixed affine contractions matching
  both A and B to output words of the same respective lengths and odd
  counts. None extends in this class to macro 110101101. In particular
  a global minimum of completion over divergent positive sources cannot
  have this entire macro itinerary. Arbitrary-source escape and a
  joining-head assertion are not conclusions.
status: proved
tier: 0
depends_on: ["L6000", "L6076"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_proof|_proof]]: Proof with full integer guards and the exact scope of the construction.

[[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/evidence/_index|evidence/]]: Exact arithmetic checks of the retained words, guards, constants and controls.

***

The [proof](_proof.md) gives the stated construction with the complete
positive-integer source guard. **Dependency roles.** [[theory/models_computation/pair_trace/L6076_guarded_two_block_trigger/_index|L6076 supplies the complete endpoint guard used to license every output parity]]; [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies finite completion for the global divergent-minimum consumer]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/_index|two-block transport sketch]] places this
result in the original-completion argument and keeps its missing coverage
input explicit.

## Verification

Author-recorded, tier 0; no independent review or formal verification.
The [evidence](evidence/_index.md) checks all macro words through eight macros with the necessary final lookahead,
the complete four-map classification, every length-nine extension carry,
and the actual minus and five source guards.
Finite checks do not establish a universal source supplier.

## Roadmap

The stated result is proved at author standing. Fixed-source coverage,
the original signed occupation bound, and all-start JOIN remain open.
