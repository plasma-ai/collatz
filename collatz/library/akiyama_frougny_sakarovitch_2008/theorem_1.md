---
name: library/akiyama_frougny_sakarovitch_2008/theorem_1
title: "Theorem 1: unique finite p/q-expansion of every non-negative integer"
desc: |
  Every non-negative integer N has a p/q-expansion, produced by the
  modified division algorithm, which is an integer representation, and it
  is the unique finite p/q-representation of N (Israel J. Math. 168 (2008),
  pages 55 and 63).
tags: []
sources: []
created: 2026-09-09T20:37:38Z
updated: 2026-09-09T20:37:38Z
---

# Theorem 1: unique finite p/q-expansion of every non-negative integer

[[library/akiyama_frougny_sakarovitch_2008/_index|Source digest]]

## Statement

Setting (Section 3.1, pages 61–63). Let p > q ≥ 1 be coprime integers and
A = {0, 1, …, p − 1}. For a positive integer N the modified division (MD)
algorithm puts N_0 = N and, for i ≥ 0,

    q N_i = p N_{i+1} + a_i,   a_i ∈ A,                                (1)

a_i being the remainder of the division of q N_i by p; since N_{i+1} < N_i
the process stops with N_{k+1} = 0, and

    N = Σ_{i=0}^{k} (a_i / q) (p/q)^i.                                  (2)

The word a_k ⋯ a_0, computed least significant digit first, is a
p/q-representation of N in the system U = {(1/q)(p/q)^i : i ∈ Z} with
alphabet A — the p/q number system (page 63) — and once unique it is
called the p/q-expansion ⟨N⟩_{p/q}; the expansion of 0 is the empty word.
A representation is finite when it ends in infinitely many zeros (then
omitted) and an integer representation when every digit to the right of
the radix point is 0 (Section 2.3, page 61). Lemma 5 (page 63): the
evaluation map π is injective on A^k for every k.

Theorem 1. Every nonnegative integer N has a p/q-expansion which is an
integer representation. It is the unique finite p/q-representation of N.
(Page 63; announced in the same words, with "non-negative", on page 55.)

## Proof and use

**Read status: claims checked; proof not verified.** The theorem was read
on the page images of pages 55 and 63 of the held copy (SHA-256
`be565d94…`, identified on the source digest), the MD algorithm and the
definition of the system on the page images of pages 62–63. The printed
proof (pages 63–64), read but not verified, compares a second finite
representation e_{ℓ−1} ⋯ e_0 . e_{−1} ⋯ e_{−m} with e_{−m} ≠ 0 against
the MD word shifted by m places and contradicts (3), the consequence of
Lemma 5 that equal values with different lengths differ only by leading
zeros.

In the corpus,
[[research/spine_potential/g1_tower_kill_l527/routes/afs_tape_dichotomy/_index|L527's
afs_tape_dichotomy route]] lists "unique finite expansions of integers" as
the first fact of its printed base and takes the words ⟨n⟩_{3/2} as its
second tape; the statement is consumed at its printed strength. The
route's append-1 law for odd n is attributed there to Eliahou and
Verger-Gaugry, not to this paper.
