---
name: theory/g0_cycles/L10605_sparse_cycle_word_bound
desc: "Conditional on the stated effective logarithm measure, positive unit cycle words are fewer than full determinant residues for K at least 2000; this does not bound the zero fibre."
tags: []
sources: []
id: L10605
statement: |
  Assume the effective measure |log2(3)-p/q|>1/(360 q^(143/10))
  for all integers p and q>=1. If a positive ordinary nontrivial
  3x+1 cycle has K odd phases, sum A of exact exponents and minimum
  at least 1001, put D=2^A-3^K and N=binomial(A-1,K-1).
  Then N/D<(360/ln 2) K^(133/10) 2^(-393K/5000).
  For K>=2000 the right side is less than one. This is a bound on
  the domain size, not an assertion that the zero-residue fibre has
  size at most one or that source-conditioned identities cannot force
  another admitted word.
status: proved
tier: 0
depends_on: ["L328"]
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10605_sparse_cycle_word_bound

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10605_sparse_cycle_word_bound/_proof|_proof]]: Conditional on the stated effective logarithm measure, positive unit cycle words are fewer than full determinant residues for K at least 2000; this does not bound the zero fibre.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.

**Dependency role.** [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the effective measure]] with its published Rhin-premise qualification. The statement keeps that input explicit.

The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
