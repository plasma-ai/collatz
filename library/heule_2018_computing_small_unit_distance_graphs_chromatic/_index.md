---
name: heule_2018_computing_small_unit_distance_graphs_chromatic
title: "Heule (2018): Computing Small Unit-Distance Graphs with Chromatic Number 5"
desc: |
  Computer-found unit-distance graphs on 553 vertices with chromatic number
  5, shrunk from larger ones by minimizing clausal refutations and keeping
  their unsatisfiable cores, and certified by DRAT proofs. Context and a
  possible technique for the SAT verdicts behind L347's
  automatic-certificate kills.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T15:54:55Z
---

# Heule (2018): Computing Small Unit-Distance Graphs with Chromatic Number 5

[[_index|..]]

[[heule_2018_computing_small_unit_distance_graphs_chromatic/main_theorem|main_theorem]]: A dozen unit-distance graphs in the plane, each with 553 vertices and on
average 2720 edges, have chromatic number 5; they were found and certified
by computer, with SAT proofs of non-4-colorability and exact edge checks.

***

Marijn J. H. Heule, Computing Small Unit-Distance Graphs with Chromatic
Number 5. arXiv preprint (2018). arXiv:1805.12181. The copy read for this card
is the arXiv v1 manuscript, whose p. 1 watermark reads "arXiv:1805.12181v1
[math.CO] 30 May 2018". The arXiv record names
arXiv's non-exclusive distribution license (arXiv:1805.12181), every other right
reserved.

The paper introduces graph shrinking by clausal proof minimization: encode the
existence of a 4-coloring of a known 5-chromatic unit-distance graph as an
unsatisfiable CNF, have a SAT solver emit a refutation, minimize it, and read
off the subgraph appearing in the resulting unsatisfiable core, iterating.
Section 4 applies it with three techniques: shrinking the 5-chromatic graphs
V_1939 union theta_4(V_1939) and V_1939 union theta_4(S_199), built by Minkowski
sums from de Grey's 31-vertex graph V_31 (Section 4.1), shrinking merged copies
of critical graphs (Section 4.2), and adding points farther than 2 from the
origin to eliminate points near it (Section 4.3). This produces a dozen unit-distance
graphs with 553 vertices and on average 2720 edges (de Grey's published graph
has 1581 vertices); they are vertex critical but not edge critical (p. 14).
Validation (Section 3.5, pp. 6--7) has two parts: the absence of a 4-coloring
is certified by DRAT proofs of between 14000 and 19000 clause addition steps,
validated with DRAT-trim and checkable in roughly a second, while every edge
length is verified to be exactly 1 by a Groebner-basis tool whose output files
can be validated with Singular and pactrim. No
theorem numbering is used; the contributions are the method, the graphs, and
the certificates, all released publicly. The Conclusions (p. 18) also report
that the graph (S_199 + S_199) union theta_4(S_199 + S_199), with + the
Minkowski sum, is 5-colorable, though a 5-coloring is expensive to compute.
The paper gives smaller computer-certified witnesses to the lower bound
chi(R^2) >= 5 and a search method: 4-coloring CNF encodings, DRAT proof
minimization, unsatisfiable-core graph trimming, and exact algebraic edge
checking.

Source: <https://arxiv.org/abs/1805.12181v1>.

**Results.**

- [[heule_2018_computing_small_unit_distance_graphs_chromatic/main_theorem|Main result]]
  (pp. 1, 14 and 18): a dozen unit-distance graphs with 553 vertices and on
  average 2720 edges, each of chromatic number 5, vertex critical but not edge
  critical, certified by DRAT proofs and exact edge checks.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. The
paper's method minimizes a clausal refutation, keeps the clauses of its
unsatisfiable core, and certifies each unsatisfiability verdict by a DRAT proof
that the DRAT-trim checker validates (Section 3, pp. 4--7).
[[../wiki/theory/models_computation/L347_automatic_certificate_kills/_index|L347]]
rests on unsatisfiability verdicts and works with unsatisfiable cores: its
Remark 2.1 shows that a minimal core extracted at one exponent kills only its
own residue class, and its Theorem K4 rests on twelve SAT-derived window
verdicts whose run records are pinned as evidence assets, not re-run, the gap
[[../wiki/research/models_computation/automatic_certificate_kills_l347/doors/n4_window_reverification/_index|the n4_window_reverification door]]
keeps open. A checkable DRAT proof per window point is one form a re-runnable
record of those verdicts could take; the door's own ways in name fresh solver
runs and a solver-free search, not proof checking. The author's later SAT work
on the Collatz problem itself is carded at
[[yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu–Aaronson–Heule (2021/2023)]],
and the sequel to this method, which optimizes each proof against the original
formula as well, at
[[heule_2019_trimming_graphs_using_clausal_proof_optimization/_index|Heule (2019)]].
The paper says nothing about the Collatz problem or automatic certificates, and
no lead or claim consumes it.
