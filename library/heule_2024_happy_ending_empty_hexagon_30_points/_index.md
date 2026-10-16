---
name: heule_2024_happy_ending_empty_hexagon_30_points
title: "Heule and Scheucher (2024): Happy Ending: An Empty Hexagon in Every Set of 30 Points"
desc: |
  Heule-Scheucher (2024): every set of 30 points in general position in the
  plane contains an empty hexagon, so h(6) = 30, by a compact SAT encoding,
  symmetry breaking, a partitioned parallel search and clausal proof checking.
  A technique reference for SAT-based Collatz work and certified computation.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Heule and Scheucher (2024): Happy Ending: An Empty Hexagon in Every Set of 30 Points

[[_index|..]]

[[heule_2024_happy_ending_empty_hexagon_30_points/heule_2024_happy_ending_empty_hexagon_30_points.pdf|heule_2024_happy_ending_empty_hexagon_30_points.pdf]]: ...

***

M. Heule and M. Scheucher, Happy Ending: An Empty Hexagon in Every Set of $30$
Points. Tools and Algorithms for the Construction and Analysis of Systems,
Lecture Notes in Computer Science (2024), 61-80.
doi:10.1007/978-3-031-57246-3_5. The copy read for this card is arXiv v1 (1
March 2024). The arXiv record (https://arxiv.org/abs/2403.00737, read
2026-10-02) names the Creative Commons Attribution 4.0 license.

Theorem 1 establishes h(6) = 30: every set of 30 points in general position in
the plane contains six points in convex position with no point of the set
inside, and the known 29-point example of Overmars shows this is optimal.
Theorem 2 adds that any 24 points in general position in the plane include a
6-hole or a 7-gon. The proof is a satisfiability argument: the authors give a
compact encoding of k-gon and k-hole existence using O(n^4) clauses rather than
the usual O(n^k), partition the search space so that solving scales with linear
speedups across thousands of cores, and verify most of the results by clausal
proof checking, with a new validation method that checks the proof while the
problem is being solved. The 6-hole result is stated more strongly for
counterclockwise systems, so for 6-holes the combinatorial abstraction gives the
same bounds as the geometric one. This closes the gap between Gerken's upper
bound h(6) <= g(9) <= 1717 (every convex 9-gon yields a 6-hole, and 1717 is Tóth
and Valtr's bound on the number of points forcing a convex 9-gon; Nicolás proved
independently that h(6) is finite) and Overmars's lower bound h(6) >= 30.

Source: <https://arxiv.org/abs/2403.00737v1>.

**Results.**

- Theorem 1: h(6) = 30: every set of 30 points in general position in the plane
  contains an empty hexagon (6-hole), and 29 points do not suffice.
- Theorem 2: "Every set of 24 points in the plane in general position contains
  a 6-hole or a 7-gon." (p. 2)
- SAT encoding: A compact encoding of k-gon and k-hole problems using O(n^4)
  clauses, with a search-space partitioning giving linear-time parallel
  speedups, and clausal proofs checking most of the results.

## Bears on

**Bears on.** Context only, as a technique reference for SAT-based Collatz
work. The paper shows how a SAT computation of this size is made feasible and
trustworthy: a compact encoding, symmetry breaking, a partition of the search
space into many cubes solved in parallel, and clausal proof checking for most
of the results, with a validation method that checks the proof while the
problem is being solved. The corpus's SAT route is the program, with Heule
among its authors, carded at
[[yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule (2021)]],
which searches by SAT for termination certificates of a rewriting system
encoding the Collatz map;
[[../wiki/research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary/_index|the encoding-boundary lead on L41]]
asks whether L41's kills cover that search space, and
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/yah_termination_certificates/_index|the termination-certificate route on L568]]
holds a SAT gate at its stage (c), still waiting on an encoding lemma. The
paper's methods are a reference for running and certifying such a gate at
scale. It proves nothing about Collatz maps, rewriting systems or
termination; no lead or claim consumes it, and no verdict changes.
