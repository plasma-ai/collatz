---
name: theory/models_computation/L9888_guarded_pattern_energy_barrier
desc: "A literal eight-odd-step reset and two native dyadic cosets exclude state-dependent PSD short-pattern energies plus signed H times a pattern readout."
tags: []
sources: []
id: L9888
statement: |
  Use the terminal machine q of L9883. Fix k in {1,...,6}, and let
  Z_k(n)=C_k(n)-(ell(n)-k+1)1/3^k for canonical ternary words of length
  ell(n)>=k. For each q let Q_q be a fixed real positive semidefinite
  matrix, a_q a fixed real vector, and W_q a finite real additive
  most-significant-first readout of a complete finite ternary DFA.
  Let Phi be any scalar function of q,H=bitlen and
  b=(v2(n),v2(n+1),v2(n+10)). If
  F(n)=Z_k(n)^T Q_(q(n)) Z_k(n)+H(n) a_(q(n))^T Z_k(n)
       +W_(q(n))(n)+Phi(q(n),H(n),b(n))
  takes values in a fixed discrete lattice, it cannot strictly decrease
  on every halted positive ternary-unit edge. Finitely many shorter
  words may be overridden. No lower-bound assumption is required.
status: proved
tier: 0
depends_on: [L9883, L9885, L9886]
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T04:25:28Z
---

# theory/models_computation/L9888_guarded_pattern_energy_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9888_guarded_pattern_energy_barrier/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

[[theory/models_computation/L9888_guarded_pattern_energy_barrier/fixed_pattern_energy|fixed_pattern_energy]]: A fixed PSD energy either detects a native dyadic flow or reduces to finite boundary data.

***

The [proof](_proof.md) forces the dense terminal state to 41 using
eight actual odd steps. Two different actual parity blocks give both
dyadic remainder cosets, keeping the endpoint local data compatible.

**Standing: author-recorded, tier 0.** The universal analytic argument
and exact bounded-width linear algebra have not been independently examined.

**Dependency roles.** [[theory/models_computation/L9883_local_feature_circulation/_index|L9883 supplies the exact reset machine]]; [[theory/models_computation/L9885_dyadic_pattern_deviations/_index|L9885 supplies the full positive span for k<=6]]; [[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/_index|L9886 supplies the balanced construction and word estimates]].

## Verification

Read the proof and its cited estimates. Run the evidence of L9883, L9884
and L9885 to reconstruct the reset, two ordinary-integer native recipes,
all interior parity and halt guards, and exact period ranks.

## Roadmap

The theorem is confined to the stated dense terminal guard and short-pattern
counts. Full dense count energies, indefinite matrices, matrices depending
on unbounded data, and comparisons selecting arbitrary quadratic pieces
remain outside its hypotheses.
