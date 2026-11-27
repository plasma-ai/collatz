---
name: theory/models_computation/L5451_deterministic_comb_criterion
title: "A finite comb graph for deterministic automatic relations"
desc: |
  An explicit finite graph detects infinite directed cliques in a binary
  synchronous relation. For an irreflexive transitive relation, its
  acyclicity certifies well-foundedness.
tags: []
sources: []
id: L5451
statement: |
  Let D be an epsilon-free partial DFA over paired symbols from
  {0,1,pad}, recognizing a binary relation R on finite binary words
  by synchronous convolution, with the shorter word padded on the right
  and no (pad,pad) column. Form the finite reachable boundary graph
  defined in _proof.md, with initial vertex (q0,*) and other vertices
  (p,q) in Q x Q. A block uses nonempty binary alpha,beta with
  |alpha| <= |beta|, simulates the four specified runs, merges the old
  and new source states, and tests acceptance against the new word.
  R has an infinite sequence of pairwise distinct words w_i satisfying
  R(w_i,w_j) for every i<j iff this graph contains a directed cycle.
  In particular, if R is irreflexive and transitive, R is well founded
  iff this finite graph is acyclic. Both algebraic hypotheses are
  required for this stated use as a well-foundedness test.
status: proved
tier: 0
lean: Collatz.L5451.claim
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-11-22T20:45:43Z
---

# A finite comb graph for deterministic automatic relations

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5451_deterministic_comb_criterion/_proof|_proof]]: A block graph simulates all earlier sources together; an interleaved Ramsey subsequence proves completeness.

***

This is a deterministic specialization of the infinite-clique construction
of Bergsträßer, Ganardi, Lin, and Zetzsche,
[*Ramsey Quantifiers over Automatic Structures*](https://arxiv.org/abs/2205.09015v3),
Proposition 4.4. The general source result is stronger, allowing NFAs and
parameters with a logarithmic-space construction. No new general
decidability theorem or complexity bound is claimed here.

[The proof](_proof.md) defines the particular finite graph used by the
[[research/models_computation/automatic_order_exploration/evidence/_index|executable calibration]]
and gives a self-contained correctness argument using a homogeneous
subsequence of run states. The proof uses interleaved word indices and
later cut indices; it does not identify arbitrary pairwise runs.

**Standing.** Author-recorded, tier 0. The declaration named in the
`lean:` field, `Collatz.L5451.claim`, exists in the Lean corpus and
passes the axiom audit (propext, Classical.choice, Quot.sound; no sorry,
no native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, and no
independent verification record is retained, so the tier stays as
recorded. The evidence tests four infinite-domain
order calibrations and finite-cycle controls; it is not an exhaustive
test of arbitrary input automata. This criterion supplies a finite
well-foundedness test for a presented strict order. It supplies no
automatic order containing every Collatz edge.

## Roadmap

The stated graph criterion has a complete author-recorded proof. Its use
in a Collatz certificate still needs a concrete relation satisfying
irreflexivity, transitivity, and all required edge inclusions; see the
[[research/models_computation/automatic_order_exploration/_index|automatic-order exploration]].
