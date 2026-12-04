---
name: theory/models_computation/L9632_source_winding_carry_graph
title: "L9632: complete source-winding carry graph"
desc: "A finite source-coupled graph decides all pointwise-lower pure-J edits across every source winding, without a period cutoff."
tags: []
sources: []
id: L9632
statement: |
  Let w be a complete ordinary positive cycle for T_d(x)=(3x+d)/2 on odd x and x/2 on even x, where d is positive and odd. Write its cyclic phases x_i, length p, odd count k, maximum M, and assume min x_i>2d and E=2k-p>0. Form a directed graph on (i,y), i modulo p, with 0<y<x_i, y congruent to x_i modulo 2, and y not in {d,2d}. An edge consumes bit i of w and then r copies of J=01, ending at the next vertex. If z=T_d(y) and b=z-2d is nonzero, all possible r are exactly the integers 0<=r<=floor(v_2(abs(b))/2) whose endpoint 2d+3^r*b/4^r is a next vertex; terminal transitions are discarded. This finite graph has a directed cycle iff some positive repetition w^n admits a pointwise-lower native pure-J edit. Every decoded graph cycle has all phases strictly between 0 and M, pays its full affine divisor, and has excess nE>0, hence is nonterminal. It uses at least one insertion. With N=sum_i floor((x_i-1)/2)-p and B=max(2d-1,M-2d-1), some witness, if one exists, has n<=floor(N/p) and displayed length at most N*(1+2*floor(log_4(B))); no least-period increase is asserted. For (w,d)=(11100,235) the graph has 4997 vertices and 3322 edges and produces the cycle (365,665,1115,1790,895,1460,730). For (w,d)=(0101011011011,233) it has 24236 vertices and 16128 edges and is acyclic, with a decreasing rank at most 15. Universal success for unit sources is not asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T14:35:15Z
---

# L9632: complete source-winding carry graph

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9632_source_winding_carry_graph/_proof|_proof]]: Local valuations give every native edge; finite directed cycles give exactly the accepted source-winding edits.

***

**Standing.** Proved at author tier 0, without independent examination.
The [complete argument](_proof.md) establishes a decoder and its two
declared finite tests. It does not prove existence from a hypothetical
ordinary unit source.

The construction keeps all phase labels of one source and pays native
integrality, the complete maximum and nonterminality together. Its finite
witness bound covers every source winding; it is not an existence bound.
The source display and the output display may both be repetitions.

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/_index|The source-conditioned selection sketch]] uses this
decoder at its open existence link. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/carry_placements|placement witnesses and proper-arc costs]]
record the full arithmetic and canonical seed costs separately from
the small output height.

## Verification

[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/_index|The exact local evidence]] regenerates both
graphs, checks literal native cycles or a rank decreasing on every edge,
and includes the fixed local and whole-word controls. From the repository root:

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/source_quotients/selection/evidence/main.py

## Roadmap

The stated decoder and finite results are closed at author standing.
Forcing a graph cycle from every complete nonterminal unit source remains
open and is equivalent to the unit-cycle target by descent and vacuity.
