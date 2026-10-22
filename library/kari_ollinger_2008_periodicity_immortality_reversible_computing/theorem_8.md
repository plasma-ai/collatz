---
name: kari_ollinger_2008_periodicity_immortality_reversible_computing/theorem_8
title: "Theorem 8: periodicity of complete reversible Turing machines is undecidable"
desc: |
  No algorithm decides whether a given complete reversible Turing machine
  (moving-tape model) is periodic; on this compact configuration space
  periodic means uniformly periodic (Lemma 1), the form Belk–Bleak restate as
  their Theorem 2.4. Proved from Theorem 7, undecidability of immortality for
  reversible Turing machines, by a complete machine that runs a given one
  forwards and backwards. Page 9, full proof page 19; read, not verified.
tags: []
sources: []
created: 2026-10-07T02:02:46Z
updated: 2026-10-19T01:45:17Z
---

# Theorem 8: periodicity of complete reversible Turing machines is undecidable

[[kari_ollinger_2008_periodicity_immortality_reversible_computing/_index|Source digest]]

***

## Conventions and statement

A Turing machine (S, Σ, T) (page 6) has move instructions (s, δ, t), which
shift the tape one cell in direction δ, and matching instructions
(s, a, t, b), which rewrite the symbol a under the head as b; in the
moving-tape model after Kůrka a configuration is a pair (s, c) with c ∈ Σ^Z
and the head fixed at cell 0, so the configuration space is compact. The
machine is deterministic (a DTM) when at most one instruction applies to any
configuration, reversible (an RTM) when its reverse machine, with the
reversed instructions, is deterministic too, and complete when every
configuration has a successor. Lemma 1 (page 7): if every configuration of a
DTM is periodic or mortal there is a uniform bound, so a periodic DTM is
uniformly periodic (some power of its transition map is the identity) and a
mortal one is uniformly mortal; Lemma 2 (page 7): periodicity is the same
property under the moving-head model; Lemma 5 (page 8): the reverse of a
complete RTM is complete, so a complete RTM is surjective, and, being
injective as a reversible machine, a bijection of its configuration space.

Theorem 8 (page 9): it is undecidable whether a given complete RTM is
periodic.

## Proof and role

**Read status: claims checked; proof not verified.** The statement and the
proof sketch were read on page 9 and the full proof on page 19 of the preprint, with Theorem 7 and its remarks (pages 8–9). The proof: for an RTM
A = (S, Σ, T) without periodic configurations, the complete RTM
A' = (S × {+, −}, Σ, T') runs A forwards in the states (s, +) and
backwards in the states (s, −), switching direction where the running copy
halts (the local rule is displayed on page 19); A' is complete and
reversible, and it is periodic iff every configuration of A is periodic or
mortal, hence, for an A without periodic configurations, iff A is mortal.
Theorem 7 (page 8; full proof pages 16–18), the paper's main result, makes
immortality of RTMs undecidable by a reversible form of Hooper's construction,
and its first remark (page 9) notes that the machines it constructs have no
periodic configurations. Hooper's cited result is not held. Morita's paper
is carded, but [[morita_1996_reversible_two_counter_machine/_index|its card]]
finds that it does not state the undecidability of halting for reversible
two-counter machines that Theorem 7's sketch takes from it; that follows from
its Theorem 4.2 (page 319) and the halting problem once its undefined
"simulates" is made precise. Nothing was verified here.

Role in the corpus: the theorem
[[belk_bleak_2017_undecidability_torsion_brin_thompson_2v/theorem_1_1|Belk–Bleak
restate as their Theorem 2.4, that uniform periodicity of complete
reversible Turing machines is undecidable, and consume for the torsion
problem in the Brin–Thompson group 2V]]; their uniform form is this
theorem's by Lemma 1. It is the compact-space model that
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead]] contrasts with its own non-compact target,
where Theorem 3 of this paper, not this one, is the source.
