---
name: theory/models_computation/growing_burst_arithmetic/L11599_canonical_source_value_remainder
desc: "L11599: The canonical full-precision source-value direction."
tags: []
sources: []
id: "L11599"
statement: "Under L11595, let NF be the remainder for a fixed polynomial-module basis with distinct leading positions, using a fixed degree-then-position term order. Let beta=q/p, G(A,P)=p*y_0*A(beta)+c*P(beta), and R_M=NF(0,X^M). Then R_M is nonzero. Every rational polynomial pair V=(A,P) with A*E_M-P=0 modulo X^M satisfies NF(V)=G(V)/(c*beta^M) times R_M. After clearing all coefficient denominators and dividing full integer content, every nonzero full-precision normal form has the same primitive integer pair up to sign. This holds only for the fixed source, precision and normal form; it asserts no minimality, degree bound by a prescribed native window, nonzero native Gamma, or cofinal height estimate."
status: proved
tier: 0
depends_on: ["L11595"]
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# theory/models_computation/growing_burst_arithmetic/L11599_canonical_source_value_remainder

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L11599_canonical_source_value_remainder/_proof|_proof]]: Complete author argument for the canonical full-precision source-value direction.

***

Under L11595, let NF be the remainder for a fixed polynomial-module basis with distinct leading positions, using a fixed degree-then-position term order. Let beta=q/p, G(A,P)=p*y_0*A(beta)+c*P(beta), and R_M=NF(0,X^M). Then R_M is nonzero. Every rational polynomial pair V=(A,P) with A*E_M-P=0 modulo X^M satisfies NF(V)=G(V)/(c*beta^M) times R_M. After clearing all coefficient denominators and dividing full integer content, every nonzero full-precision normal form has the same primitive integer pair up to sign. This holds only for the fixed source, precision and normal form; it asserts no minimality, degree bound by a prescribed native window, nonzero native Gamma, or cofinal height estimate.

Author-recorded, tier 0. The [[theory/models_computation/growing_burst_arithmetic/L11599_canonical_source_value_remainder/_proof|complete argument]] has no independent review or Lean warrant.

Dependency role: [[theory/models_computation/growing_burst_arithmetic/L11595_full_source_zero_module/_index|L11595 supplies the entire source-zero module and its preserved-value reduction]].

## How to verify

Read the proof and run the [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/evidence/_index|finite exact checks, with their stated scope and controls]]. These computations do not establish any infinite exclusion.

## Roadmap

The displayed algebraic result is complete at author standing. The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/_index|source-value construction]] retains the missing cofinal primitive height and native Gamma-price estimate.
