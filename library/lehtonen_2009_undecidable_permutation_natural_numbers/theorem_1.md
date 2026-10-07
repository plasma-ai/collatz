---
name: lehtonen_2009_undecidable_permutation_natural_numbers/theorem_1
title: "Theorem 1: five affine pieces on recursive sets with an undecidable finite-cycle question"
desc: |
  There are recursive sets A_1, ..., A_5 partitioning N such that the map
  n ↦ (1/2)n − 1/2, (1/2)n, (1/2)n + 1/2, 2n, 2n + 1 on A_1, ..., A_5 is a
  permutation of N for which it is undecidable, given n, whether n lies on a
  finite cycle. A binary coding of Turing machine computations, run upward
  by f and downward by f^{-1}, closes the orbit iff the machine halts. Page
  121; proof read, not verified.
tags: []
sources: []
created: 2026-10-07T02:02:46Z
updated: 2026-10-07T12:40:50Z
---

# Theorem 1: five affine pieces on recursive sets with an undecidable finite-cycle question

[[lehtonen_2009_undecidable_permutation_natural_numbers/_index|Source digest]]

***

## Conventions and statement

N = {1, 2, 3, ...}. Problem 2 (page 121): f is a permutation of N given on
finitely many recursive sets A_i, which partition N, by affine pieces
a_i n + b_i with rational a_i, b_i; for a given n ∈ N, decide whether
f^(k)(n) = n for some k ∈ N, that is, whether n belongs to a finite cycle of
f. A set is recursive when membership in it is decidable.

Theorem 1 (page 121), restated: five recursive sets A_1, ..., A_5 partition
N, and the pieces (1/2)n − 1/2, (1/2)n, (1/2)n + 1/2, 2n and 2n + 1 on them
define a permutation f of N; for this f, Problem 2 is undecidable.

## Proof and role

**Read status: claims checked; proof not verified.** The statement and
proof sketch were read on page 121 and the construction and proof on pages
122–126 of the held page captures on 2026-10-07; the lemmas were read as
exposition. The construction, in the corpus's words: a prefix-free binary
coding turns a machine, its initial description and a computation into a
natural number. On codes of unfinished computations f appends the next bit of
the computation, a step of the form 2n or 2n + 1. On the mirror numbers, a
code whose next bit is 0, with that bit flipped to 1, or whose next two bits
are 01 and do not complete the code of a start description, with them swapped
to 10, f removes a bit by one of the three halving pieces, arranged so that the
inverse map run from the code of a start description continues the computation
downward in the same way. On the code of a halted computation f steps across
into the mirror side. Lemma 2 (page 124) shows f is a bijection of the set S of
all these codes; its proof traces the orbit of a start description's code (f
upward, f^{-1} downward), one cycle, finite exactly when both reach the code of
the halting computation. Algorithm 1 with Lemmas 3–5 (pages 124–125) extends f
to the complement of S using only the pieces 2m + 1 and m/2 on blocks indexed
by their least element, keeping f a permutation. Section 5 (page 126)
concludes: the five pieces used are the five of the statement, the sets are
recursive, and for the code n of a machine with its initial description the
orbit of n closes iff the machine halts on it, so Problem 2 for f decides the
halting problem. Nothing was verified here.

Role in the corpus: prior art for
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead and its target, Kourovka 21.74 (b)]]. The
sets A_i are recursive but not finite unions of residue classes, so f is not
residue-class-wise affine and is no element of CT(Z); and the undecidable
question is about one point of this one permutation, with the point as
input, whereas 21.74 (b) takes the element as input and asks whether every
one of its cycles is finite. The theorem shows that pointwise cycle
finiteness is already undecidable for five affine pieces when the pieces'
domains may be arbitrary recursive sets; it settles nothing about CT(Z), and
the lead's route goes through machine encodings into class transpositions
that this paper does not attempt.
