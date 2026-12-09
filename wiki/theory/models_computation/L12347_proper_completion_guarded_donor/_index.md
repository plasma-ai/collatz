---
name: theory/models_computation/L12347_proper_completion_guarded_donor
title: "Proper native completion and a guarded decreasing donor"
desc: "The full divergent source set has a global completion minimum, and a specified native block cylinder has a completely paid donor of completion ratio five sixths."
tags: []
sources: []
id: L12347
statement: |
  Let DIV be the positive integers whose literal shortcut 3x+1
  orbits tend to infinity. Write A_j(N)=3^o_j/2^j and
  L(N)=lim_j x_j/A_j(N). For N in DIV, L(N) is finite,
  N<=L(N)<=N exp(K0/3), where K0=8/(1-2^(-1/40)).
  If DIV is nonempty, the pair (L(N),N) has a global lexicographic
  minimum over all DIV. Every minimizing source is odd and exceeds 19,
  and L(T^m(N))=A_m(N)L(N) for every literal prefix.
  Let A denote parity block 110 and B denote 101. If a positive
  ordinary source n>19 is 1 modulo 3 and has an infinite parity word
  in {A,B} beginning AAABBABBABABAA, then b=(5n+19)/6 is a positive
  integer smaller than n, both n and b belong to DIV, and
  L(b)=5L(n)/6. The complete first 42 parity letters of b are
  111111111010111011101110101010100111110010, of odd count 29;
  the corresponding input head has odd count 28. The continuing
  boundary relation is F(x)=5(x+3)/2, with input A,B carried to
  output 110,011 respectively. Consequently a global completion-minimizing
  divergent source cannot belong to this guarded cylinder. No universal
  acquisition of its prefix, residue or infinite language is asserted.
status: proved
tier: 0
depends_on: ["L6000"]
created: 2026-10-29T15:55:00Z
updated: 2026-12-09T09:10:34Z
---

# Proper native completion and a guarded decreasing donor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12347_proper_completion_guarded_donor/_proof|_proof]]: Complete author derivation with original source, all denominator and content costs, and exact control boundaries.

***

The [complete author proof](_proof.md) states the full source,
denominator, endpoint and control scope. The
[[research/models_computation/native_source_modules/evidence/_index|shared exact evidence]]
reconstructs its finite tests; these supplement the written proof and
award no independent standing. The
[[research/models_computation/native_source_modules/completion_minimum|research argument]]
identifies the remaining useful-price and native-occurrence obligations.

**Dependency roles.** [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the complete finite distinct-path reciprocal bound]].

Author-recorded, tier 0. No uniform source supplier, pillar, whole
conjecture, independently confirmed keystone or independent examination is claimed.

## Roadmap

The stated global completion minimum and five-sixths paid donor construction are closed at author standing (tier 0; no independent review or Lean formalization). Discharging the useful-price and native-occurrence obligations across arbitrary divergent sources in [[research/models_computation/native_source_modules/completion_minimum|the completion-minimum research argument]] remains open.
