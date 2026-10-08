---
name: openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs
title: "OpenAI (2026): Nonuniqueness of percolation on nonamenable quasi-transitive graphs"
desc: |
  OpenAI (2026), unrefereed release preprint: Theorem 1.1, Bernoulli bond
  percolation on every nonamenable quasi-transitive graph has a bounded
  critical connection operator and p_c < p_{2->2} <= p_u, with a coupled
  nonuniqueness interval; Corollary 1.2 gives this on every Cayley graph of
  every nonamenable finitely generated group. Claims checked; Theorem 1.1
  and Corollaries 1.2 and 1.3 formally verified. Context on L526's
  Tarski-side leads; no claim consumes it.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:37:07Z
---

# OpenAI (2026): Nonuniqueness of percolation on nonamenable quasi-transitive graphs

[[_index|..]]

[[openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs/openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs.pdf|openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs.pdf]]: ...

***

OpenAI, *Nonuniqueness of percolation on nonamenable quasi-transitive graphs*,
OpenAI Math Release preprint, September 24, 2026. Released under the Apache
License 2.0 at <https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026`;
the held PDF, `paper.pdf` in the release, is retained as
[openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs.pdf](openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_nonuniqueness_percolation_nonamenable_quasi_transitive_graphs/`
sidecar. The term was read in the release's root LICENSE file (Apache License
2.0) on 2026-10-06; the PDF prints no license notice; the PDF and the TeX bundle
were copied from the release at that revision.

```bibtex
@misc{OAI:Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026,
  author = {{OpenAI}},
  title = {{Nonuniqueness of percolation on nonamenable quasi-transitive graphs}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026/paper.pdf}{OAI:Nonuniqueness-of-percolation-on-nonamenable-quasi-transitive-graphs-September-24-2026}},
  year = {2026}
}
```

**Read status: claims checked** for the definitions of Section 1.1 and
Theorem 1.1 (page 3), Corollary 1.2 with its proof (page 4), Corollary
1.3 as a statement (page 6), Lemmas 2.1 and 2.2 (page 9), and Lemma 2.4,
Proposition 2.5 and Theorem 2.6 (page 11), read clause by clause in the
canonical conversion beside the PDF, which renumbers results
consecutively, and on the page images of pages 1–12, with the section
bounds and references on pages 45–53. The proofs of
Lemma 2.1, Lemma 2.2 and Lemma 2.4 were read and are not verified.
Sections 3–10 (pages 15–51) were followed in the conversion for their
architecture only; no statement is transcribed from them and no proof is
checked here. Theorem 1.1 and Corollaries 1.2 and 1.3 are formally verified
instead, as recorded below. The cited inputs (Hutchcroft 2016 and 2019,
Häggström–Peres–Schonmann 1999) are not held.

## Contents

Setting (Section 1.1, page 3). G = (V, E) is an infinite connected
locally finite undirected graph, quasi-transitive when Aut(G) has
finitely many orbits on V, and nonamenable when its vertex isoperimetric
constant h_V(G), the infimum of |∂_V A|/|A| over finite nonempty A ⊂ V,
is positive; loops and multiple edges are allowed. Under P_p every edge is
open independently with probability p; p_c is the infimum of the p with
an infinite open cluster with positive probability and p_u the infimum of
the p with almost surely exactly one. T_p(x, y) = P_p(x ↔ y) acts on
ℓ²(V) with counting measure, and p_{2→2} is the supremum of the p at
which T_p is bounded. Theorem 1.1 (page 3): for every such nonamenable
quasi-transitive G, the supremum over p < p_c of the operator norm of T_p
equals the norm of T_{p_c} and is finite, and p_c(G) < p_{2→2}(G) ≤
p_u(G); moreover there are p_c < p_1 < p_2 < 1 such that, in the coupling
by independent uniform edge labels, almost surely there are infinitely
many infinite open clusters simultaneously for every p in [p_1, p_2]. The
bounds and the interval may depend on G. Corollary 1.2 (page 4): for a
nonamenable finitely generated group Λ and any finite symmetric
generating set S without the identity, the simple Cayley graph with edges
{x, xs} has a bounded critical connection operator and p_c < p_{2→2} ≤
p_u, with the simultaneous interval, and at every fixed p in (p_c, p_u)
almost surely infinitely many infinite clusters; the proof is the graph
form of the Følner criterion plus Theorem 1.1 and the Häggström–Peres–
Schonmann phase theorem, as cited. Corollary 1.3 (page 6) adds the
mean-field critical laws and p_c < p_{2→2} ≤ p_exp with exponential
two-point decay below p_{2→2}. The paper presents Theorem 1.1 as
resolving the bond percolation case of the Benjamini–Schramm
nonuniqueness conjecture and Hutchcroft's operator-threshold conjecture.

Architecture (Sections 2–9, pages 8–49). Lemma 2.1 (page 9) reduces to
simple graphs by subdividing edges, the subdivided graph's p_c and p_u
squaring to the original ones. Lemma 2.2
(page 9) gives 0 < p_c < 1 and almost surely finite critical clusters,
from Hutchcroft's 2016 critical-finiteness theorem for quasi-transitive
graphs of exponential growth, as cited. Lemma 2.4 (page 11) proves
p_{2→2} ≤ p_u directly: a unique infinite cluster forces T_p ≥ θ² at
every pair, which defeats ℓ² boundedness. Proposition 2.5 (page 11)
settles the nonunimodular case by Hutchcroft's 2019 operator theorem, as
cited. The new estimate is Theorem 2.6 (page 11): for a simple
nonamenable quasi-transitive G with unimodular Aut(G), T_{p_c} is bounded
on ℓ²; its proof runs through local endpoint maps that exchange finite
pieces between independent percolation fields (Sections 3–4), fractional
critical moments and an almost linear susceptibility bound (Section 5), a
subpower bound for the triangle trace (Section 6), a deformation by
pivotal corridors against a spectral gap of a symmetric walk (Sections
7–8), and the contradiction assembled in Section 9 (pages 45–49), after
which sprinkling opens the interval above p_c. Section 10 (pages 49–51)
deduces Corollary 1.3 from the operator conclusion and cited conditional
theorems.

What the paper does not claim. The theorem needs quasi-transitivity: finitely
many automorphism orbits on the vertices. It says nothing about Schreier graphs
or orbital graphs that are not quasi-transitive, and nothing about the amenable
side; uniqueness of the infinite cluster on amenable transitive graphs is the
classical Burton–Keane argument, which the paper does not restate and the corpus
has not carded. The thresholds and the interval are existential in G, with no
bounds. The paper is an unrefereed release preprint, and the release's README
warns that its unformalized results may have issues. The release's Lean
catalogue lists no formalization for this paper, but its Lean development
carries one, which the build recorded below covers.

**Formal verification.** Theorem 1.1 and Corollaries 1.2 and 1.3 are formally
verified. This corpus's verification built
`OAI.Percolation.BenjaminiSchramm.full_main`,
`OAI.Percolation.BenjaminiSchramm.cayley_main`,
`OAI.Percolation.BenjaminiSchramm.critical_laws` and
`OAI.Percolation.arbitrary_cayley` from the release's Lean development at
revision adc7f1241 with toolchain `leanprover/lean4:v4.34.1` on 2026-10-08 and
checked their axioms, which are exactly `propext`, `Classical.choice` and
`Quot.sound`; the release's comparator challenges
`lean/ComparatorChallenges/BenjaminiSchramm.lean` and
`lean/ComparatorChallenges/CayleyPercolation.lean` pin the declarations, and
their fingerprints were found identical to the challenges. An audit of each
Lean statement clause by clause against the paper found that the first states
Theorem 1.1 in full, for every infinite, connected, locally finite,
quasi-transitive graph with positive vertex isoperimetric constant, loops and
multiple edges allowed; the second and fourth state Corollary 1.2 on the
simple Cayley graph of every finitely generated nonamenable group, the second
with the rest of Theorem 1.1's conclusion added; and the third states
Corollary 1.3, the triangle condition, the mean-field critical laws and `p_c <
p_{2→2} <= p_exp` with exponential two-point decay below `p_{2→2}`, under
Theorem 1.1's hypotheses and with constants that may depend on the vertex.

## Bears on

**Bears on.** No claim consumes this paper; it is context for two L526
leads and changes no verdict, tier or lead state.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/gt_tarski_side/_index|L526's gt_tarski_side lead, which asks whether Kohl's three-involution group G_T is amenable or paradoxical]]
records Corollary 1.2 as a percolation test: if G_T is nonamenable, every
Cayley graph of G_T has a nonuniqueness phase, and with Burton–Keane's
uniqueness on amenable Cayley graphs the two are equivalent; the test
decides nothing and yields no finite-data instrument, and it does not
reach the Schreier graphs on Z of
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/schreier_spectral_measure/_index|the Schreier spectral measure lead]],
which are not quasi-transitive and where Kesten's criterion remains the
test.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/banach_tarski_gating_protocol/_index|The Banach–Tarski gating protocol]]
uses the Tarski verdict as its admissibility filter and records the same
reading of the filter.
[[openai_2026_thompsons_group_f_nonamenable/_index|The release's Thompson manuscript]]
applies Corollary 1.2 to F in its Corollary 3.2.
