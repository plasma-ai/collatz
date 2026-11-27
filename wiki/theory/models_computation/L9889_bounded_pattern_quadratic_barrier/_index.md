---
name: theory/models_computation/L9889_bounded_pattern_quadratic_barrier
desc: "A lower bound on jointly realizable Euler-word flows forces either a growing normal term, a detected PSD direction, or bounded recovery slopes."
tags: []
sources: []
id: L9889
statement: |
  Use the terminal machine q of L9883. Fix k in {1,...,6}. Let C_k
  count length-k blocks of canonical ternary words, H=bitlen and
  b=(v2(n),v2(n+1),v2(n+10)). Apart from finitely many local (q,H,b)
  overrides, suppose a scalar F is a polynomial of total degree at most
  two in (C_k,H,b), with rational coefficients selected by q. If F is
  bounded below on positive ternary units, it cannot strictly decrease
  on every halted shortcut unit edge. No sign or PSD hypothesis is
  imposed on the polynomial coefficients. This does not cover arbitrary
  nonlinear piece-selection guards, full DFA counts or nonlinear tuples.
status: proved
tier: 0
depends_on: [L9883, L9885, L9886, L9888]
created: 2026-10-28T04:00:00Z
updated: 2026-10-28T09:27:23Z
---

# theory/models_computation/L9889_bounded_pattern_quadratic_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9889_bounded_pattern_quadratic_barrier/_proof|_proof]]: Author-recorded argument, with exact scope and remaining limitations.

***

The [proof](_proof.md) first realizes an open neighbourhood of balanced
pattern flows by canonical positive integers with q=41 and b=(0,1,0).
A lower bound then constrains the quadratic part on that actual flow
space. Native balanced or climbing blocks defeat each possible case.

**Standing: author-recorded, tier 0.** This is a bounded-width algebra
obstruction, not a proof of Collatz or a prohibition on nonlinear reserves.

**Dependency roles.** [[theory/models_computation/L9883_local_feature_circulation/_index|L9883 defines and checks the terminal reset machine]]; [[theory/models_computation/L9885_dyadic_pattern_deviations/_index|L9885 provides the exact short-pattern deviation span]]; [[theory/models_computation/L9886_uniform_lipschitz_readout_barrier/_index|L9886 supplies the joint head estimates and bounded-slope argument]]; [[theory/models_computation/L9888_guarded_pattern_energy_barrier/_index|L9888 supplies the forced-terminal native construction]].

## Verification

Read the complete proof, including the ordinary-integer Euler-word
realization and the fixed-boundary expansion. The finite portions are
replayed by L9883, L9884 and L9885; those finite checks do not prove the
asymptotic analytic steps.

## Roadmap

The whole stated class is author-excluded. Full-machine centered contrast
polynomials are outside this bounded-width theorem but are covered separately
by [[theory/models_computation/L9890_bounded_degree_count_obstruction/_index|L9890's fixed synchronizing-machine obstruction]].
The [[research/models_computation/nonlinear_divisibility_reserves/_index|joint reserve sketch]]
therefore keeps a growing-profile peak construction with open global payment.
