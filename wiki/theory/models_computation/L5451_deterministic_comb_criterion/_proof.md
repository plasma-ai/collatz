---
name: theory/models_computation/L5451_deterministic_comb_criterion/_proof
title: "The deterministic comb graph and its correctness"
desc: "A block graph simulates all earlier sources together; an interleaved Ramsey subsequence proves completeness."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# The deterministic comb graph and its correctness

Write \(\perp\) for the right-padding symbol and \(\delta(p,z)\)
for the partial deterministic run from state \(p\) on a finite paired
word \(z\). A missing transition makes that run undefined. Let \(q_0\)
be the initial state and \(F\) the final-state set.

## Exact finite construction

The initial boundary vertex is \((q_0,*)\), where \(*\notin Q\)
means that no source word has yet been selected. Other vertices are
\((p,q)\in Q^2\). Only vertices reachable from the initial vertex
are retained.

For a candidate block choose \(\alpha,\beta\in\{0,1\}^+\) with
\(a=|\alpha|\le b=|\beta|\). Put

\[
\begin{aligned}
p'&=\delta(p,(\beta,\beta)),\\
s'&=\delta(p,(\alpha\perp^{b-a},\beta)).
\end{aligned}
\]

Here parentheses denote a synchronous paired word of equal lengths.
From \((q_0,*)\), any such block for which both runs exist gives an
edge to \((p',s')\). From an ordinary vertex \((p,q)\), also put

\[
q'=\delta(q,(\perp^b,\beta)),\qquad
t'=\delta(q,(\perp^a,\alpha)).
\]

There is an edge to \((p',s')\) exactly when all four runs exist,
\(s'=q'\), and \(t'\in F\), for at least one block. The fourth
run stops when \(\alpha\) stops; it does not read extra
\((\perp,\perp)\) symbols. This matters for automata accepting only
minimal convolutions.

Each edge-existence test is finite. Simultaneously simulate the four
states, recording whether \(\alpha\) has started or ended. Each
column has a genuine bit of \(\beta\); \(\alpha\) starts with a
genuine bit and may switch once to padding. Freeze the fourth state
after that switch. Reachability in this finite product graph tests
all possible finite blocks. There are at most \(|Q|^2+1\) boundary
vertices. An internal cycle that never ends a block is not a boundary
cycle and is not an infinite-clique certificate.

## Soundness

Suppose there is an infinite path of boundary edges. Choose one finite
witness block \((\alpha_i,\beta_i)\) for each edge. Define

\[
B_i=\beta_1\cdots\beta_i,\qquad
w_i=B_{i-1}\alpha_i,\qquad B_0=\epsilon.
\]

The word lengths strictly increase, since
\(|w_i|>|B_{i-1}|\ge|w_{i-1}|\). At boundary \(i\), the first
state \(p_i\) is the run state on \((B_i,B_i)\). The second state
\(q_i\) is the common state of the runs on

\[
(w_h\perp^{|B_i|-|w_h|},B_i),\qquad 1\le h\le i.
\]

This invariant holds after the first block by the definition of \(s'\).
For the next block, the old sources all follow the \(q'\) run and
the new source follows the \(s'\) run. The equality \(s'=q'\)
preserves the invariant. The \(t'\) run is the suffix of the run
on the minimal convolution of \((w_h,w_i)\) for each \(h<i\),
so its final-state test gives \(R(w_h,w_i)\). Consequently these
distinct words form an infinite directed clique.

## Completeness

First, every infinite sequence of distinct words over a finite alphabet
has a subsequence of the displayed comb form. Consider the tree of
prefixes shared by infinitely many of its words. Starting at the empty
prefix, at least one child always remains in that tree, since only
finitely many children and at most one word terminate at a node. Choose
an infinite branch. Given a cut on it, choose a later word extending
that cut, then extend the cut along the branch beyond the chosen word's
length. Repetition constructs strictly increasing cut lengths and words
between successive cuts. Their differences are the nonempty
\(\alpha_i,\beta_i\) with \(|\alpha_i|\le|\beta_i|\).
The subsequence retains the original order of indices.

Apply this to an infinite directed clique. It yields words
\(w_i=B_{i-1}\alpha_i\) and branch cuts \(B_i\). For \(i<j\),
color the pair \((i,j)\) by the DFA state after

\[
(w_i\perp^{|B_j|-|w_i|},B_j).
\]

This run is defined: for any \(k>j\), it is a prefix of the
accepting run on \((w_i,w_k)\). The colors lie in finite \(Q\).
There are indices \(h_1<h_2<\cdots\) and a state \(q\) for
which every pair \((h_r,h_s)\), \(r<s\), has color \(q\).
For completeness, the elementary infinite Ramsey argument is to choose
successively an index and an infinite tail on which all pairs from
that index have one color. An infinite subsequence of the chosen indices
has the same selected color, because there are finitely many colors;
all its pairs then have that color.

Interleave selected words and later cuts:

\[
v_i=w_{h_{2i-1}},\qquad C_i=B_{h_{2i}},\qquad C_0=\epsilon.
\]

Each \(v_i\) extends \(C_{i-1}\), and its length is greater than
\(|C_{i-1}|\) and at most \(|C_i|\). Let \(\alpha'_i\) be its suffix
after \(C_{i-1}\), and \(\beta'_i\) the suffix of \(C_i\)
after \(C_{i-1}\). These are permissible blocks. At each cut
\(C_i\), every selected source through \(v_i\) has run state
\(q\), by the homogeneous coloring and
\(h_{2r-1}<h_{2i}\) for \(r\le i\). The runs from the previous
cut therefore satisfy \(s'=q'\). The old-source/new-word runs
accept because the \(v_i\) remain a directed clique. The blocks
thus form an infinite path of boundary edges.

This argument uses different words and later cuts deliberately. Equality
of run states at one cut does not assert a Cartesian-product
decomposition of the original relation.

## Cycle criterion and strict orders

A finite directed graph has an infinite path from its initial vertex
exactly when its reachable part contains a directed cycle. Soundness
and completeness therefore prove the first assertion. If the graph
is acyclic, a topological ordering is a finite certificate that it has
no infinite boundary path, once its block edges have been computed.

For irreflexive transitive \(R\), every infinite \(R\)-path has
distinct vertices: a repeated vertex would give a reflexive pair by
transitivity. Transitivity also turns every earlier/later pair on the
path into an \(R\)-edge. Hence such a path is a directed clique.
Conversely a directed clique is an infinite path. This proves the
well-foundedness criterion under the stated algebraic guards.

Without those guards the implication fails. A relation consisting of a
finite directed cycle has an infinite path but no infinite sequence of
distinct related vertices. Its comb graph is acyclic. Testing only this
graph would therefore misclassify the cycle as well founded. Conversely,
the singleton relation \(\{(1,1)\}\) is transitive and has no infinite
clique of distinct words, but repeats forever. This shows separately why
irreflexivity cannot be dropped.

## Source interface and verification record

The published mechanism is Proposition 4.4 and Theorem 2.2 of
[Bergsträßer, Ganardi, Lin, and Zetzsche, arXiv:2205.09015v3](https://arxiv.org/abs/2205.09015v3)
(the LICS 2022 paper's revision of 13 February 2023). Definition 2.1
and Theorem 2.2 on PDF/printed page 3, and Lemma 4.3 and Proposition 4.4
on page 6, were checked against page images; the word-case
proof was read in the accompanying TeX. The general NFA proof and its
complexity analysis have not been independently verified here. The
argument above re-derives the deterministic special case and its finite
graph without requiring that general result as a premise.

The implementation is
[[research/models_computation/automatic_order_exploration/evidence/_index|the automatic-order calibration evidence]].
Its block search follows the four runs literally, and its acyclicity
check uses only boundary edges. The mathematical proof and implementation
remain author-recorded; the finite calibrations do not constitute an
independent audit of the universal criterion.
