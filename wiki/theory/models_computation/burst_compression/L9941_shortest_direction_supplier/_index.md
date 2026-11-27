---
name: theory/models_computation/burst_compression/L9941_shortest_direction_supplier
title: "A shortest projected ternary gap supplies a paid integral certificate"
desc: "The full projected area forces a cheap integral vector onto a shortest direction; zero numerator cannot minimize any local cut."
tags: []
sources: []
id: L9941
statement: |
  Use L9936's original binary-word forms at n>=2, with E=68n^2+46n, V=120n^2+75n+7, N=2n+1, beta=36n^2+36n, E_j=j^2+4j+2C_j, and B_n^(n+1)=N^n 3^((7n^3+3n^2+2n)/3). Let Gamma be the full orthogonal projection of its integral kernel and let A,B descend to Gamma. For 0<=j<=6n, Gamma_j={u in Gamma:v3(A(u))>=beta-E_j}. If area(Gamma_j)>(2/sqrt(3))N B_n^2 and some shortest nonzero vector y of Gamma_j satisfies v3(A(y))<v3(B(y)), then an original integral kernel vector r with 0<||r||_infinity<=B_n satisfies that same ternary gap. The area hypothesis holds uniformly at j=3n. No shortest vector of any Gamma_j has A=0. Consequently any shortest vector of Gamma_(3n) failing the gap has both A and B nonzero, is primitive in the unrestricted Gamma, and has v3(A)>=v3(B)>=beta and v3(A)-(beta-E_(3n))>=E_(3n). Cofinal shortest-direction gaps for one fixed word exclude every rational value integral at three for its two-adic F(z). No cheap integral lift of the minimizing projected direction is assumed.
status: proved
tier: 0
depends_on: ["L4470", "L9933", "L9936"]
created: 2026-10-28T09:00:00Z
updated: 2026-10-28T09:06:33Z
---

# A shortest projected ternary gap supplies a paid integral certificate

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9941_shortest_direction_supplier/_proof|_proof]]: The full area excludes a bad short integral projection when a shortest direction is good; two coprime divisibilities exclude zero numerator.

***

**Statement.** The proposition uses the complete lattice and Euclidean metric
of L9936. Valuations of zero are infinity. The [proof](_proof.md) includes
the exact scaling law in the ternary congruence flag and rigidity under a
fixed rational source hypothesis.

**Current verification record.** Author-recorded proof, tier 0. The sixteen
finite shortest-direction tests and the retained persistence counterexample
are supporting computations only.

**Dependency roles.**
[[theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_index|L4470 supplies an already integral short vector, its original price and precision]];
[[theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion/_index|L9936 supplies the complete quotient lattices and their charged area bound]];
[[theory/models_computation/burst_compression/L9933_ternary_valuation_consumer/_index|L9933 consumes a paid ternary gap at one fixed rational source]].

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/_index|shared exact evidence, which reconstructs the saturated original quotients]].

## Roadmap

The conditional implication and the zero-numerator exclusion are proved at
author standing. The universal arithmetic input is the
[[theory/models_computation/burst_compression/L9943_cofinal_shortest_gap/_index|open cofinal shortest-direction assertion]].

- [x] Avoid the unproved cheap-lift assumption.
- [x] Exclude the infinite-valuation case $A=0$ from all cut minima.
- [ ] Exclude primitive minimizing directions with the stated finite excess valuation.
