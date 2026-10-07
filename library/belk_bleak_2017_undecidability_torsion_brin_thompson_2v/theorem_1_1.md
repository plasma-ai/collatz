---
name: belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1
title: "Theorem 1.1: the torsion problem in nV is unsolvable for n ≥ 2"
desc: |
  For n ≥ 2 the Brin–Thompson group nV has unsolvable torsion problem: no
  algorithm decides whether a word in its generators has finite order. Proved
  for 2V by conjugating a complete reversible Turing machine to an element
  whose order is finite iff the machine is uniformly periodic, and citing
  Kari–Ollinger's undecidability of uniform periodicity. Claims checked;
  proof not verified.
tags: []
sources: []
created: 2026-10-06T00:00:00Z
updated: 2026-10-07T13:53:54Z
---

# Theorem 1.1: the torsion problem in nV is unsolvable for n ≥ 2

[[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/_index|Source digest]]

***

## Conventions and statement

The Brin–Thompson group 2V is the group of homeomorphisms of the square
C × C of the Cantor set that act by prefix replacement on each rectangle of
some dyadic subdivision (Definition 3.1, page 5); nV is Brin's analogue on n
copies of the Cantor set, with 1V = V, and mV embeds in nV for m ≤ n. The
torsion problem for a finitely presented group asks, for a word in the
generators, whether it represents an element of finite order. A Turing
machine here is a triple (S, A, T) with move and write instructions acting on
two-sided tapes; it is complete when every configuration has a successor and
reversible when it is deterministic with at most one predecessor per
configuration, so that its transition relation is a bijection F of S × A^Z
(Definition 2.2, Proposition 2.3, page 4); it is uniformly periodic when F^n
is the identity for some n.

Theorem 1.1 (page 1): for every n ≥ 2 the torsion problem for nV is
unsolvable. It says nothing about V itself, whose torsion problem the
introduction records as solvable, citing Belk–Matucci.

## Proof and role

**Read status: claims checked; proof not verified.** The statement was read
on page 1 of the held arXiv v1 and its proof on pages 6–8 (Section 4) with
the source theorem on page 4. The proof reduces to n = 2 through the
embeddings mV ≤ nV. For a complete reversible machine it encodes
configurations into C² by a bijection Φ that carries the state and the left
half-tape in the first coordinate and the right half-tape in the second,
shows that f_T = Φ ∘ F ∘ Φ^{-1} lies in 2V by exhibiting a dyadic subdivision
with one rectangle per state and tape symbol on which f_T is a prefix
replacement (Theorem 4.2), makes the construction and a word for f_T effective
(Proposition 4.3), and observes that (f_T)^p = Φ ∘ F^p ∘ Φ^{-1}, so f_T has
finite order iff the machine is uniformly periodic (Proposition 4.4). The
undecidability then rests on Theorem 2.4, Kari–Ollinger's theorem that
uniform periodicity of complete reversible Turing machines is undecidable,
which the paper cites to MFCS 2008 and does not prove; that theorem is
[[kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8|Theorem
8 of the held preprint, stated there for periodicity, which its Lemma 1 makes
uniform on the compact configuration space; claims checked, proof not
verified]], so the restatement matches its source. The embedding and the
two lemmas were read as exposition; nothing was verified here.

Role in the corpus: the compact model for
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead, whose target, Kourovka 21.74 (b), asks the
pointwise question "every cycle finite" on the non-compact set Z, where
pointwise and uniform periodicity differ]]. On the compact configuration
space the two notions coincide, by Kari–Ollinger's Lemma 1 (page 7 of the
held preprint: a DTM all of whose configurations are periodic has a uniform
period, "a periodic DTM is uniformly periodic"; the source here defines and
uses only uniform periodicity). The corpus's own proof note (author-recorded)
restricts the open cover of their short proof to zero net head
displacement, a step that proof leaves implicit: under Lemma 1's hypothesis
that every configuration is periodic, a periodic configuration cannot drift,
since a symbol changed at a cell that a drifting head never revisits gives a
configuration whose iterates never return; the set of configurations with
F^p x = x and zero net head displacement over those p steps depends on
finitely many cells, so it is clopen; when every
configuration is periodic these sets cover the compact space, a finite
subcover gives finitely many periods, and their least common multiple is a
uniform period. That is why torsion is the right target here and not there.
The lead consumes this theorem for its shape only; its own reduction needs the
counter-machine periodicity theorem, which is not in this paper.
