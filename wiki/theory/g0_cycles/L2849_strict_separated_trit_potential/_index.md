---
name: theory/g0_cycles/L2849_strict_separated_trit_potential
desc: "A unit equality rectangle prevents every separated positional trit potential from being strictly monotone on all filtered sum-closed pairs."
tags: []
sources: []
id: L2849
statement: |
  For every strict-slope cell (t,a) with 3^t<2^a<4^t there are
  functions f_0,...,f_(t-1):{0,1,2}->R such that, with
  F(z)=sum_(j=0)^(t-1) f_j(trit_j((z-1)/2)),
  F(X)+F(Y)<F(x)+F(y) for every pair of paths satisfying the
  ordinary-path, exact-sum, distinctness, primitivity, prime-to-three
  and nonconstant absolute-half-height hypotheses of L2848.
status: refuted
tier: 0
depends_on: [L2848]
created: 2026-10-27T18:17:12Z
updated: 2026-10-27T18:17:12Z
---

# theory/g0_cycles/L2849_strict_separated_trit_potential

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2849_strict_separated_trit_potential/_refutation|_refutation]]: A unit equality rectangle prevents every separated positional trit potential from being strictly monotone on all filtered sum-closed pairs.

***

A unit equality rectangle prevents every separated positional trit potential from being strictly monotone on all filtered sum-closed pairs.

**Standing.** Complete author-recorded refutation, tier 0.
No independent review or formal verification is claimed. The
[argument](_refutation.md) supplies the exact statement's warrant.
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/_index|The inverse-digit sketch]] explains the role and
retains the open ordinary-source-to-target implication. Its
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/inverse_digits/evidence/_index|exact executable evidence]] reconstructs the
witnesses, complete control cells and explicitly bounded tests.

## Roadmap

The displayed strict separated-potential assertion is refuted. Correlated source-dependent weights remain outside this obstruction, and still owe a target-count identity.
