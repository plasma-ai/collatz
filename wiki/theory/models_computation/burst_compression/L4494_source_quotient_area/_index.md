---
name: theory/models_computation/burst_compression/L4494_source_quotient_area
title: "Uniform quotient area and at most one paid source line"
desc: "Uniform quotient area and at most one paid source line."
tags: []
sources: []
id: L4494
statement: |
  For every n>=2 and every binary word, use the full-support lattice, pair map,
  E, R_n and pair-zero lattice Lambda_0 of L4493. Let g_A,g_B generate
  the two integral image ideals, alpha=v3(g_A), beta=v3(g_B), and
  Lambda_3={r in Lambda:3^beta divides A_r}. For L=16n and
  D_L=L^2+4L+2C_L, beta-alpha >= D_L-floor(8n^2/3)>0.
  The Euclidean area of Lambda_3 projected orthogonally away from
  the real span of Lambda_0 is at least the quantity (3) in the proof
  and is strictly greater than (2n+1)R_n^2. Consequently the nonzero
  pair images of all r in Lambda_3 with ||r||_infinity<=R_n span
  at most one rational line. That line is not classified by this statement.
status: proved
tier: 0
depends_on: ["L4493"]
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:56:15Z
---

# Uniform quotient area and at most one paid source line

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4494_source_quotient_area/_proof|_proof]]: Exact arguments with the original prefix costs and all integrality conditions retained.

***

**Statement.** For every n>=2 and every binary word, use the full-support lattice, pair map,
E, R_n and pair-zero lattice Lambda_0 of L4493. Let g_A,g_B generate
the two integral image ideals, alpha=v3(g_A), beta=v3(g_B), and
Lambda_3={r in Lambda:3^beta divides A_r}. For L=16n and
D_L=L^2+4L+2C_L, beta-alpha >= D_L-floor(8n^2/3)>0.
The Euclidean area of Lambda_3 projected orthogonally away from
the real span of Lambda_0 is at least the quantity (3) in the proof
and is strictly greater than (2n+1)R_n^2. Consequently the nonzero
pair images of all r in Lambda_3 with ||r||_infinity<=R_n span
at most one rational line. That line is not classified by this statement.

**Current verification record.** Author-recorded, tier 0. No independent review or formal verification is claimed. [The proof](_proof.md) gives the uniform argument; finite checks do not replace it.

**Evidence and scope.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/evidence/_index|The exact evidence]] retains both failed automatic rules and their tested repairs. No infinite positive ordinary source is supplied by a finite word.

## Roadmap

The area bound is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/source_quotient/selection|Classifying the remaining line]] or pricing an adaptive companion packet cofinally remains open. No first-minimum bound follows from area alone.
