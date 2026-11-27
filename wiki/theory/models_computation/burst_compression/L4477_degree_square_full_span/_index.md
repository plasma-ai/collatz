---
name: theory/models_computation/burst_compression/L4477_degree_square_full_span
title: "Degree n squared does not always specialize onto the full kernel"
desc: "The local word 001000000 at n=3 has polynomial basis degrees 2,4,5,10, so degree nine specializes to dimension three instead of four."
tags: []
sources: []
id: L4477
statement: |
  For every n>=1 and binary word on [6n,9n), let A(Y) and K_L be the
  Toeplitz polynomial matrix and degree-filtered kernel of L4476, with M=8n.
  Then evaluation at Y=8/9 of K_{n^2} spans the full rational kernel of A(8/9).
status: refuted
tier: 0
depends_on: ["L4471", "L4476"]
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:39:26Z
---

# Degree n squared does not always specialize onto the full kernel

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4477_degree_square_full_span/_refutation|_refutation]]: Exact small coefficient matrices give a rank-three image in a rank-four local kernel.

***

**Statement.** For every n>=1 and binary word on [6n,9n), let A(Y) and K_L be the Toeplitz polynomial matrix and degree-filtered kernel of L4476, with M=8n. Then evaluation at Y=8/9 of K_{n^2} spans the full rational kernel of A(8/9).

**Current verification record.** Author-recorded, tier 0. The complete refutation has no independent review or formal verification.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|exact refinements checker]] retains the local words, complete coefficients, denominators, full evaluated gcds and finite coverage. Finite tests do not replace the infinite argument.

The [exact refutation](_refutation.md) keeps its quantifier: this is an
all-word, all-order assertion. It does not refute a cofinal full-spanning
supplier, a degree-$2n^2$ supplier, or the weaker paired supplier.

**Dependency roles.** [[theory/models_computation/burst_compression/L4471_rectangular_evaluation_rank/_index|L4471 supplies the full local kernel dimension]]. [[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies the filtered evaluation-rank identity]].

## Roadmap

At the same witness, degree nine already yields two independent evaluated
pairs with a positive complete margin. This motivates
[[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/_index|the paired repair]], whose cofinal height bound is open.
