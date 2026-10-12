---
name: lehtonen_2009_undecidable_permutation_natural_numbers
title: "Lehtonen (2009): an undecidable permutation of the natural numbers"
desc: |
  Lehtonen, RP 2009, LNCS 5797, 120–126, held as a PDF assembled from page
  captures of the publisher's chapter (term reserved). Theorem 1: recursive
  sets A_1, ..., A_5 partitioning N make f(n) = n/2 − 1/2, n/2, n/2 + 1/2,
  2n, 2n + 1 on A_1, ..., A_5 a permutation for which it is undecidable
  whether a given n lies on a finite cycle, by a binary coding of Turing
  machine computations run upward by f and downward by its inverse; posed
  after Collatz's 1932 permutation. Claims checked; proof not verified.
tags: []
sources: []
license: reserved
transcription: terms
created: 2026-10-07T02:02:46Z
updated: 2026-10-07T19:34:40Z
---

# Lehtonen (2009): an undecidable permutation of the natural numbers

[[_index|..]]

[[lehtonen_2009_undecidable_permutation_natural_numbers/lehtonen_2009_undecidable_permutation_natural_numbers.pdf|lehtonen_2009_undecidable_permutation_natural_numbers.pdf]]: ...

[[lehtonen_2009_undecidable_permutation_natural_numbers/theorem_1|theorem_1]]: There are recursive sets A_1, ..., A_5 partitioning N such that the map
n ↦ (1/2)n − 1/2, (1/2)n, (1/2)n + 1/2, 2n, 2n + 1 on A_1, ..., A_5 is a
permutation of N for which it is undecidable, given n, whether n lies on a
finite cycle. A binary coding of Turing machine computations, run upward
by f and downward by f^{-1}, closes the orbit iff the machine halts. Page
121; proof read, not verified.

***

## Source and access

Eero Lehtonen, *An undecidable permutation of the natural numbers*, in
Reachability Problems (RP 2009), O. Bournez and I. Potapov (eds.), Lecture
Notes in Computer Science 5797, Springer, 2009, 120–126. Held as
[lehtonen_2009_undecidable_permutation_natural_numbers.pdf](lehtonen_2009_undecidable_permutation_natural_numbers.pdf):
a PDF assembled, without recompression, from four screen captures of the
publisher's online chapter; PDF page 1 shows the chapter's pages 120–121,
page 2 shows 122–123, page 3 shows
124–125 and page 4 shows page 126, and every page cited below is the
chapter's printed page. The publisher's PDF is not held, and the chapter's
URL and DOI were not recorded when the captures were made. No transcription
is kept beside the file, since the condition of provision below forbids
copying its text. Terms: the chapter's first page prints
"© Springer-Verlag Berlin Heidelberg 2009", so the term is `reserved`.
Beyond that term, the captures are held under a condition of their
provision: they stay in this repository and are not copied into any sibling
corpus, and pages that draw on them paraphrase and do not quote. The paper
continues Section 3 of
[[lehtonen_2008_two_undecidable_variants_collatz_problems/_index|the
author's 2008 note]], its reference [1], with a binary coding.

## Digest and reading status

Section 1 (pages 120–121). N is {1, 2, 3, ...}. Problem 1, Collatz's original
problem: for the permutation of N that sends n to (4/3)n − 1/3 on 3N − 2, to
(4/3)n + 1/3 on 3N − 1 and to (2/3)n on 3N, is the cycle containing 8 finite?
Problem 2 generalises it: for a permutation f of N given by finitely many
affine pieces a_i n + b_i with rational coefficients on recursive sets A_i,
and a given n, decide whether some positive iterate of f returns n to itself,
that is, whether n lies on a finite cycle (Remark 1 calls this a reachability
problem). The paper asks for such an f with as few affine pieces as possible
for which Problem 2 is undecidable.
[[lehtonen_2009_undecidable_permutation_natural_numbers/theorem_1|Theorem 1
(page 121): five recursive sets A_1, ..., A_5 partition N, and the pieces
(1/2)n − 1/2, (1/2)n, (1/2)n + 1/2, 2n and 2n + 1 on them define a
permutation f of N; for this f, Problem 2 is undecidable]].

Section 2 (page 122) defines a prefix-free binary coding of Turing machine
descriptions, instantaneous descriptions and computations; the code of a word
is read as a natural number through its binary representation, and the codes
biject with N. Section 3 (pages 122–124) defines the computing part of f on
the set S of codes: on the code of an unfinished computation (the set S_A of
ascending computations) f appends the next bit, so f(n) is 2n or 2n + 1; on
the mirror set S_D of descending computations, numbers whose binary form is a
code whose next bit is 0, with that bit flipped to 1, or whose next two bits
are 01 and do not complete the code of a start description, with them swapped
to 10, f removes a bit by one of the three halving pieces, chosen so that
iterating f^{-1} from the code of a start description runs the same computation
downward; on the code of a halted computation (the set S_H) f steps into S_D;
the section ends with Lemma 1 on prefixes in S and Lemma 2 (f is a bijection of
S; its proof traces the orbit from a start code). Section 4 (pages 124–125):
Algorithm 1 with Lemmas 3–5, which extend f to the complement of S by the same
pieces 2m + 1 and m/2 on blocks indexed by their smallest element, so that f
becomes a permutation of N. Section 5 (page 126) assembles the proof: f is a
recursive permutation of the stated five-piece form, and for the code n of a
machine with its initial description, the orbit of n returns to n iff the
machine halts on that description, so Problem 2 for this f decides the halting
problem. Section 6 asks how few affine pieces still allow an undecidable
general cycle-structure problem and suggests such an analysis may help in
analysing the decidability of iterative permutation problems like Collatz's
original one.

**Read status: claims checked; proof not verified.** Problems 1 and 2,
Theorem 1, the coding (Definition 1), the sets S_A, S_D, S_H and Algorithm 1
were read clause by clause on the page captures; Lemmas 1–5 and
the proof in Section 5 were read as exposition and are not verified.

**Bears on.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead read this paper in its prior-art check: the
five pieces are affine on recursive sets that are not residue classes, so f
is not residue-class-wise affine and lies outside CT(Z), and Problem 2 asks
about one point of one fixed permutation while Kourovka 21.74 (b) asks about
every cycle of a varying element; the paper settles nothing about 21.74 and
is the closest published relative of its target]].
