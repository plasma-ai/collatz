---
name: theory/models_computation/pair_trace/L7798_harmonic_variation_consumer
desc: "A weighted positive-variation budget bounds the signed root and, conditional on the retained carry premise, excludes divergence."
tags: []
sources: []
id: L7798
statement: |
  Use the harmonic marked means M_{n,k} of L7795. For 0<=k<n put
  tau_{n,k}=7^{-n}sum_{j=k+1}^n binom(n,j)6^{n-j},
  V_n=sum_{k<n}tau_{n,k}(M_{n,k+1}-M_{n,k})_+, V_0=0.
  With kappa=(2^{-1/4}+(3/2)^{1/4})/2 and delta=log(4/3),
  the signed root value satisfies
  w_n <= (kappa^n/3)[f(2,3)+n delta/2+V_n].
  Let D_{n,k,i} denote the positional mean difference defined in L7796.
  Then M_{n,k+1}-M_{n,k}=(1/(2n))sum_i D_{n,k,i}, so
  V_n <= W_n=(1/(2n))sum_{k<n}tau_{n,k}sum_i(D_{n,k,i})_+,
  with W_0=0.
  Since kappa<487/500<1, finiteness of
  sup_n (487/500)^n V_n implies sup_n w_n<infinity.
  Conditional on L6000 at its recorded standing, this implies L529.
  The same conclusion follows with W_n in place of V_n.
  No variation bound, necessity or strict weakening of L529 is asserted.
status: proved
tier: 0
depends_on: [L6000, L7778, L7795]
created: 2026-10-28T10:00:00Z
updated: 2026-12-09T06:46:49Z
---

# theory/models_computation/pair_trace/L7798_harmonic_variation_consumer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7798_harmonic_variation_consumer/_proof|_proof]]: Summation by parts pays positive marked variation and retains the fixed-source conditional consumer.

***

The [proof](_proof.md) consumes
[[theory/models_computation/pair_trace/L7795_harmonic_marking_identities/_index|the exact marking and loss identities]],
[[theory/models_computation/pair_trace/L7778_realizer_harmonic_transport/_index|the signed root feedback]]
and, only for the final contradiction,
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|the qualified divergent-orbit carry bound]].
It requires none of the false monotonicity reductions.
The positional definition is restated in the proof, so the finite witness
claim L7796 is context rather than a premise.

## Verification

Author-recorded, tier 0. The
[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/evidence/_index|finite evidence]]
checks the combinatorial identities and exact variation budgets at depths
27 and 28. These first tests do not prove its hypothesis.

## Roadmap

Prove
[[theory/models_computation/pair_trace/L7799_weighted_harmonic_variation/_index|the all-depth variation estimate]].
Its relation to L529 in the opposite direction is unknown and has no
independently confirmed strict weakening.
