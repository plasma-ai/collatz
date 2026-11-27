---
name: theory/models_computation/L7710_exact_minplus_word_quotients
title: "Exact finite word presentations beyond raw projective closure"
desc: "Two sparse min-plus series with infinite projective orbits have finite exact presentations; dense examples admit checked weighted quotients."
tags: []
sources: []
id: L7710
statement: "Read canonical most-significant-first ternary words with the two nonnegative min-plus coordinates in evidence/assets/sparse_model.json, where -1 denotes an absent entry and the leading digit selects its seed. Both raw normalized vector orbits are infinite. Nevertheless their scalar outputs have the exact 16-state and 22-state natural sequential presentations behavioural_0.json and behavioural_1.json, whose reachable product has 50 states. The two coordinates in dense_model.json have the exact 251-state and 978-state projective presentations dense_machine_0.json and dense_machine_1.json and the equal scalar presentations dense_minimized_0.json and dense_minimized_1.json with 187 and 529 states; their reachable product has 20916 states. All equalities hold on every canonical positive word."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:49:09Z
updated: 2026-10-27T15:49:09Z
---

# Exact finite word presentations beyond raw projective closure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7710_exact_minplus_word_quotients/_proof|_proof]]: Suffix-cost invariants justify exact clipping; finite state and potential identities justify every retained word presentation.

[[theory/models_computation/L7710_exact_minplus_word_quotients/evidence/_index|evidence/]]: Small defining matrices, complete word tables, finite weighted correspondence certificates, and exact replay.

***

An infinite normalized vector orbit need not require infinitely many states
to compute its scalar output. Future suffix costs can make an unbounded
coordinate redundant. The [proof](_proof.md) gives exact clipping rules,
then a finite potential certificate for the dense examples. The
[evidence](evidence/_index.md) retains every defining matrix and checks the
complete finite identities. Matrices act on column vectors, with row the
target state and column the source state; products are min-plus products.

**Standing and verification.** Author-recorded, tier 0. The proof and finite
certificates are supplied, with integer replay and exact linear-integer
invariant checks. There is no independent examination or Lean proof.

## Roadmap

The equalities above are closed at author standing. They do not assert that
any of these series decreases on every Collatz edge.
[[research/models_computation/automatic_order_compatibility/minplus_construction/_index|The construction problem]]
uses the presentations for complete word-path tests and retains the actual
failed edges. Infinite projective orbit alone cannot justify leaving that
finite verification route.
