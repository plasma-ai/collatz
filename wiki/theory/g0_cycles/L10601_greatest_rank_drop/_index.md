---
name: theory/g0_cycles/L10601_greatest_rank_drop
desc: "Strict source-clock maximum and edge constraints admit a greatest feasible integer drop below any cap; modular admission requires a separate join."
tags: []
sources: []
id: L10601
statement: |
  Let G be a K by K matrix with strictly positive real entries, M>0,
  e a positive cyclic integer word, and p,U integer vectors with
  0<=U_i<=p_i. Put v0=e+Delta p. A drop t is feasible if 0<=t<=U,
  v0_i+t_i-t_(i+1)>=1 and (G2^(p-t))_i<M2^(p_i-t_i) for every i.
  The feasible set is closed under coordinatewise maximum. Starting at
  u=U, repeatedly lower u_(i+1) to v0_i+u_i-1 at any edge violation,
  or lower u_i by one when (G2^(p-u))_i>=M2^(p_i-u_i).
  A negative coordinate certifies emptiness. Otherwise the algorithm
  terminates at the unique greatest feasible drop, independently of the
  order of valid eliminations. The feasible family need not be a downset.
  Strict-rank forcing vectors are closed under coordinatewise minimum
  and positive scaling. Consequently, if p>=h are strict-rank heights
  with positive edge exponents, min(p,h+l) has both properties for
  every nonnegative integer l. None of these conclusions supplies
  full-determinant admission.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T23:11:44Z
updated: 2026-10-28T23:19:19Z
---

# theory/g0_cycles/L10601_greatest_rank_drop

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L10601_greatest_rank_drop/_proof|_proof]]: Strict source-clock maximum and edge constraints admit a greatest feasible integer drop below any cap; modular admission requires a separate join.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not
received independent whole-statement review. No ordinary unit-source
existence theorem or solution of L526 is claimed.



The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/_index|discrete-correction sketch]] states how this result
enters a proposed descent and identifies the remaining ordinary-unit gap.
The [[research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/_index|evidence contract]] specifies the exact finite
checks and their limits. Run `uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/source_transport/source_clocks/height_selection/discrete_corrections/evidence/main.py` from the repository root.
The checks use exact arithmetic and remain active under Python optimization.
Finite checks do not establish the universal clauses of a theorem.

## Roadmap

The stated result has no open clause. The ordinary-source supplier in the
linked sketch remains open.
