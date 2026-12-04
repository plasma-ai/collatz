---
name: theory/models_computation/pair_trace/L6078_late_shadow_head_barrier
desc: "All incoming lengths with odd count at most the original count fail to normalize four shadows after a specified long mixed prefix."
tags: []
sources: []
id: L6078
statement: |
  Let U_s=(110)^3(101)^s, s>=2500, N=3(s+3), O=2(s+3),
  and x=T^N(n) for a positive integer realizing U_s. Let F be one of
  the four maps in L6077, and assume b=F(x) is a positive integer.
  For every incoming word v of arbitrary length M and odd count P<=O
  satisfying its entire positive source guard 2^M*b-C_v=3^P*m>0,
  one has m>n. Moreover p*(9/8)^(s+3)/(3^P/2^M)>2, where p is
  the slope of F. This obstructs precisely the four-shadow normalization
  with count-bounded heads; heads with P>O, other shadows, original
  orbit endpoints and later endpoints are outside the conclusion.
status: proved
tier: 0
depends_on: ["L6000", "L6077"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# theory/models_computation/pair_trace/L6078_late_shadow_head_barrier

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/_proof|_proof]]: Proof with full integer guards and the exact scope of the construction.

[[theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/evidence/_index|evidence/]]: Exact arithmetic checks of the retained words, guards, constants and controls.

***

The [proof](_proof.md) gives the stated construction with the complete
positive-integer source guard. **Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the finite reciprocal counting mechanism, re-derived here for the minus map]]; [[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_index|L6077 supplies exactly the four maps being normalized]].

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/_index|two-block transport sketch]] places this
result in the original-completion argument and keeps its missing coverage
input explicit.

## Verification

Author-recorded, tier 0; no independent review or formal verification.
The [evidence](evidence/_index.md) checks the complete off-cycle terminal lists and their trajectories, every exact
constant certificate, and 1600 rational first-wrong-parity checks.
Finite checks do not establish a universal source supplier.

## Roadmap

The stated result is proved at author standing. Fixed-source coverage,
the original signed occupation bound, and all-start JOIN remain open.
