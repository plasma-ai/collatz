---
name: theory/models_computation/pair_trace/L10428_block_source_bound_equivalence
desc: "The complete block forcing, source current and positive source sum have equivalent boundedness; fresh mass is summable."
tags: []
sources: []
id: L10428
statement: |
  Use the actual laws and constants of L10422, with M_n={m=2 mod3:
  1<=m<3*2^n}, S_n=sum_{M_n}h_n(m), Q_n and B_n as there.
  Then 0<=B_n<=3S_{n+2}, and bounded B, bounded Q and bounded S
  are equivalent. The nonnegative B has a bounded kappa^2-discounted
  convolution if and only if it is bounded. Let beta(m) be the first
  depth at which m belongs to M_n and d_n=sum_{m in M_n}(h_{n+1}-h_n).
  Then S_{n+1}=S_n+d_n+Fr_{n+1}, 0<=Fr_{n+1}<=(2/3)kappa^{n+1},
  and sum_{k<n}d_k=sum_{m in M_n}(h_n(m)-h_{beta(m)}(m)).
  Thus bounded S is also equivalent to an upper bound on these partial sums.
status: proved
tier: 0
depends_on: [L10422, L10427]
created: 2026-10-28T15:30:00Z
updated: 2026-10-28T15:43:20Z
---

# theory/models_computation/pair_trace/L10428_block_source_bound_equivalence

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10428_block_source_bound_equivalence/_proof|_proof]]: The complete block forcing, source current and positive source sum have equivalent boundedness; fresh mass is summable.

***

The exact linear gap is now identified in either forcing or old-source form. The pair-energy route asks for a different, source-dependent signed time estimate.

**Dependency roles.** [[theory/models_computation/pair_trace/L10422_coalesced_forcing_transport/_index|L10422 supplies the source-current comparison and summable-error recurrence]].

[[theory/models_computation/pair_trace/L10427_integer_energy_consumer/_index|L10427 gives the excursion consequence]] used to assess the still-open boundedness estimate.

The [proof](_proof.md) gives the argument.

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/evidence/_index|The executable evidence]] distinguishes finite certificates from analytic deductions.

## Roadmap

The stated proposition is closed at author standing. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/_index|The consuming argument]] identifies the remaining arithmetic estimate and its tested repair.
