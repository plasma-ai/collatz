---
name: theory/models_computation/pair_trace/L6079_surplus_head_subcylinders
desc: "Unbounded extra odd steps give strict incoming heads into a shadow on selected ternary subcylinders of the long mixed-prefix family."
tags: []
sources: []
id: L6079
statement: |
  For every integer s>=2 let U_s=(110)^3(101)^s, N=3(s+3),
  O=2(s+3), and n0 be the least positive source of U_s110110.
  The construction in the proof gives a count-O incoming word v0 of
  length M into (T^N(n0)-15)/4. Put Delta=M-N-2 and
  K=2*max(Delta,0)+4. It specifies one class tau modulo 3^K such
  that every n=n0+2^(N+6)*tau in the nonnegative selected class has
  a positive integer a<n and full incoming word 1^K v0 into
  b=(T^N(n)-15)/4. The original completion price, under an infinite
  continuation licensing this shadow, is rho=2^Delta*(2/3)^K<1/2.
  The least selected n satisfies n<2^(N+6)*3^K. At s=2500 the
  retained full head has 20364 symbols and 13576 odd steps, versus
  7509 symbols and 5006 odd steps in U_s. This chooses source
  subcylinders; it does not cover a prescribed original integer, and
  its endpoint is the shadow source, not the original orbit endpoint.
status: proved
tier: 0
depends_on: ["L6077"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:46:53Z
---

# theory/models_computation/pair_trace/L6079_surplus_head_subcylinders

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6079_surplus_head_subcylinders/_proof|_proof]]: Proof with full integer guards and the exact scope of the construction.

[[theory/models_computation/pair_trace/L6079_surplus_head_subcylinders/evidence/_index|evidence/]]: Exact arithmetic checks of the retained words, guards, constants and controls.

***

The [proof](_proof.md) gives the stated construction with the complete
positive-integer source guard. **Dependency roles.** [[theory/models_computation/pair_trace/L6077_aperiodic_macro_shadows/_index|L6077 supplies the guarded shadow and its conditional completion price]]. The comparison with [[theory/models_computation/pair_trace/L6078_late_shadow_head_barrier/_index|L6078 identifies the exact denominator bound escaped by the witness]]; that obstruction is not needed for existence.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/source_reduction/two_block_transport/_index|two-block transport sketch]] places this
result in the original-completion argument and keeps its missing coverage
input explicit.

## Verification

Author-recorded, tier 0; no independent review or formal verification.
The [evidence](evidence/_index.md) checks regeneration and full parity replay of the four retained source/head pairs,
including every ternary digit of the 13576-odd-step witness and its exact
comparison-denominator exponent.
Finite checks do not establish a universal source supplier.

## Roadmap

The stated result is proved at author standing. Fixed-source coverage,
the original signed occupation bound, and all-start JOIN remain open.
