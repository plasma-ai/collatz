---
name: heule_2019_trimming_graphs_using_clausal_proof_optimization
title: "Heule (2019): Trimming Graphs Using Clausal Proof Optimization"
desc: |
  A method that shrinks unsatisfiable CNF formulas to small cores by
  repeatedly optimizing clausal proofs of unsatisfiability, applied to
  reach a 529-vertex unit-distance graph of chromatic number 5. At one
  remove a SAT technique for Collatz computation and the SAT-searched
  certificates of Yolcu-Aaronson-Heule; not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T15:54:55Z
---

# Heule (2019): Trimming Graphs Using Clausal Proof Optimization

[[_index|..]]

[[heule_2019_trimming_graphs_using_clausal_proof_optimization/section_4_2|section_4_2]]: The paper's trimming method, TrimFormulaInteract, which shrinks an
unsatisfiable formula by repeatedly computing a proof of unsatisfiability,
optimizing it against both the current core and the original formula, and
extracting a new core, so that removed clauses can return.

[[heule_2019_trimming_graphs_using_clausal_proof_optimization/section_6_3|section_6_3]]: A unit-distance graph G_529 in the plane with 529 vertices and 2670 edges
and chromatic number 5, smaller than the 553-vertex, 2720-edge record it
replaced; it is vertex critical and its non-4-colorability is certified by
a published proof of unsatisfiability.

***

Marijn J. H. Heule, Trimming Graphs Using Clausal Proof Optimization.
Principles and Practice of Constraint Programming (CP 2019), Lecture Notes in
Computer Science, Springer (2019), 251-267. doi:10.1007/978-3-030-30048-7_15.
arXiv:1907.00929. The copy read for this card is the arXiv v2 version, whose
p. 1 watermark reads "arXiv:1907.00929v2 [cs.LO] 15 Jul 2019"; its pages carry
no printed numbers, and the page numbers here count them from p. 1. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:1907.00929),
every other right reserved.

The paper computes small unsatisfiable cores by repeatedly shrinking proofs of
unsatisfiability rather than deleting clauses greedily, postponing deletion of
arbitrary clauses as long as possible; the two ingredients are
justification-order shuffling (Section 4.1), which recomputes a justification,
removes redundancy, and reshuffles the proof while progress continues, and
iterative formula trimming (Section 4.2), whose TrimFormulaInteract variant
optimizes each proof against both the current core and the original formula.
Applied to the Polymath project on the smallest unit-distance graph with
chromatic number 5, it constructs a large unit-distance graph and from it a
5-chromatic graph with 529 vertices and 2670 edges, improving the previous
553-vertex, 2720-edge record and yielding a markedly more symmetric graph; the
computation cost roughly 100000 CPU hours. Section 5 records patterns observed
in 4-colorings of Minkowski sums of hexagon graphs and builds from them the
2167-vertex, 16512-edge starting graph G_2167, which is itself 4-colorable
(Fig. 8). Section 6.2 trims its 4-colorability formula, with 19 added clauses
blocking the 4-colorings that remain in the large part, and reruns the
trimming on the union of the result with its copies rotated by 120 degrees,
reaching a 393-vertex large part L_393; Section 6.3 joins L_393 to a small
part built from that of G_553 and reduces the union to the 529-vertex graph
G_529, with a small part of 137 vertices. Results are stated as algorithms and
experiments, not numbered theorems. The paper gives a smaller, certified
witness to the known lower bound chi(R^2) >= 5; it gives no new bound on the
chromatic number of the plane.

Source: <https://arxiv.org/abs/1907.00929v2>.

**Results.**

- [[heule_2019_trimming_graphs_using_clausal_proof_optimization/section_6_3|Section 6.3]]
  (p. 14; Fig. 11, p. 15; abstract, p. 1): the unit-distance graph G_529 with
  529 vertices, 2670 edges and chromatic number 5, vertex critical, down from
  553 vertices and 2720 edges, almost mapping onto itself under rotation by
  120 degrees; built from the 393-vertex large part L_393 of Section 6.2
  (pp. 12-14) and a 137-vertex small part.
- [[heule_2019_trimming_graphs_using_clausal_proof_optimization/section_4_2|Section 4.2]]
  (pp. 6-7, Fig. 4; with Section 4.1, pp. 5-6, Fig. 3): proof optimization by
  justification-order shuffling, and the trimming algorithms
  TrimFormulaPlain and TrimFormulaInteract, the latter optimizing each proof
  against the original formula too, so that removed clauses can return.
- Section 5 (pp. 7-10, not given a page here): patterns observed in
  4-colorings of Minkowski sums of the hexagon graphs H_{1/3} and
  H'_{(sqrt(3)+sqrt(11))/6}, leading to the starting graph G_2167 (2167
  vertices, 16512 edges, p. 9).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.**
[[yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu-Aaronson-Heule (2021)]]
search for termination proofs of Collatz rewriting systems with a SAT solver,
and
[[../wiki/research/models_computation/trajectory_forcing_kill_l41/leads/yah_encoding_boundary/_index|L41's yah_encoding_boundary lead]]
asks whether the models_computation kills cover that search space and names
its SAT-search harness as a positive-control battery; the
[[collatz_computation|computation shelf]] files that paper among the
library's Collatz computation sources. This paper is at one remove from
both: where such a computation ends in an unsatisfiable formula, its
trimming method
([[heule_2019_trimming_graphs_using_clausal_proof_optimization/section_4_2|Section 4.2]])
could shrink the formula to a small core whose unsatisfiability a clausal
proof certifies. That is a possible technique, not a consumed result: the
paper proves no bound on the cores it finds, says nothing about rewriting
systems, termination or the Collatz map, and verifies none of the
Yolcu-Aaronson-Heule certificates, and no page of the corpus consumes it.
