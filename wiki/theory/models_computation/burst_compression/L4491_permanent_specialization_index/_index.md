---
name: theory/models_computation/burst_compression/L4491_permanent_specialization_index
title: "A permanent index-seven polynomial specialization obstruction"
desc: "A differentiated congruence cuts out the polynomial image at every degree; exact degree-42 preimages prove the eventual index is seven."
tags: []
sources: []
id: L4491
statement: |
  Set M=108 and (epsilon_(M-11),...,epsilon_(M+1))=0011010011010.
  For any compatible prefix sums C, put u_h=h(h-1)/2+C_(M+h)-C_M and
  A_ik(Y)=Y^u_(i-k), 1<=i<=6, 4<=k<=12. Let Lambda=ker A(8/9) intersect Z^9
  and J_L={9^L R(8/9): R in Z[Y]^9, A(Y)R(Y)=0, deg R<=L} for L>=0.
  For f=(3,1,1,5,6,0,6,1,0), every J_L lies in {r in Lambda: f*r=0 mod 7},
  a proper index-seven subgroup of Lambda. Equality holds for every L>=42.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:22:50Z
---

# A permanent index-seven polynomial specialization obstruction

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4491_permanent_specialization_index/_proof|_proof]]: A modulo-seven derivative identity persists at every degree, while three explicit degree-42 preimages give equality.

***

**Statement.** Set M=108 and (epsilon_(M-11),...,epsilon_(M+1))=0011010011010. For any compatible prefix sums C, put u_h=h(h-1)/2+C_(M+h)-C_M and A_ik(Y)=Y^u_(i-k), 1<=i<=6, 4<=k<=12. Let Lambda=ker A(8/9) intersect Z^9 and J_L={9^L R(8/9): R in Z[Y]^9, A(Y)R(Y)=0, deg R<=L} for L>=0. For f=(3,1,1,5,6,0,6,1,0), every J_L lies in {r in Lambda: f*r=0 mod 7}, a proper index-seven subgroup of Lambda. Equality holds for every L>=42.

**Current verification record.** Author-recorded, tier 0. The argument and its exact finite inputs have author checks only; no independent review or formal verification is claimed.

[The proof](_proof.md) derives the obstruction and reduces the eventual equality to retained integer polynomial certificates. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evidence/_index|The exact evidence checker]] reconstructs the word, kernel, derivative, polynomial preimages and both lattice indices.

This is an integral-image obstruction. It loses no rational direction once the image has full rank, and its odd index does not force an even first-tail character.

## Roadmap

The stated obstruction and eventual image are closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/degree_slack|The arithmetic repair]] keeps the index and asks for a short useful vector instead of integral surjectivity. [[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|Primitive exterior specialization]] gives several priced directions without claiming to remove this index.
