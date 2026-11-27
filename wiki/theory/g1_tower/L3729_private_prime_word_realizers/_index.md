---
name: theory/g1_tower/L3729_private_prime_word_realizers
title: Finite parity words with private block primes
desc: Chinese remaindering gives arbitrarily large positive realizers of every finite parity word with a private prime on each block mark, without supplying one source for infinitely many words.
tags: []
sources: []
id: L3729
statement: |
  Fix odd a>=3, c in {-1,1}, and a nonempty finite binary word of
  length N for the shortcut map x/2 on even states and (ax+c)/2
  on odd states. At each maximal parity block start t_i mark
  b_i=(a-2)x_(t_i)+c epsilon_(t_i). There are arbitrarily large
  positive integer realizers n of the word with positive marks and
  distinct primes p_i not dividing 2a(a-2), such that p_i divides
  b_i and no other block-start mark. Consequently 2,a and all b_i
  are multiplicatively independent over the integers. The source
  may depend on the finite word; no infinite-word realization is asserted.
status: proved
tier: 0
depends_on: [L3724]
created: 2026-10-27T22:37:05Z
updated: 2026-10-27T22:37:05Z
---

# Finite parity words with private block primes

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3729_private_prime_word_realizers/_proof|_proof]]: Distinct affine block roots allow separate prime congruences, compatible with the entire parity residue, and private valuations force independence.

[[theory/g1_tower/L3729_private_prime_word_realizers/evidence/_index|evidence/]]: Ordinary iteration and exact valuations verify private-prime realizers, finite anchor profiles and the additive graph-scope counterexamples.

[[theory/g1_tower/L3729_private_prime_word_realizers/graph_scope|graph_scope]]: Two positive sources with identical full-rank character laws have different original graph moments and different admissible bidisk directions.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses the
distinct affine block roots of L3724 and elementary Chinese remaindering.
The [evidence](evidence/_index.md) verifies explicit ternary, signed and
quinary realizers and every private-prime incidence.

This rules out a compulsory multiplicative block relation based only
on a finite parity word. It does not refute an analytic estimate using
all-level compatibility with one original positive integer.

The [graph-scope comparison](graph_scope.md) also distinguishes the
multiplicative character law from the original additive graph law.
Full rank does not identify these two graph problems.

## Roadmap

The finite-word assertion is closed. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/ternary_cascade|same-source analytic sketch]]
retains its separate original-source normalization and cofinal estimate.
