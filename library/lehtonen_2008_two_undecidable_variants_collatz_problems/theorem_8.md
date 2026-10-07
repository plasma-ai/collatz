---
name: lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_8
title: "Theorem 8: a recursive bijection of N with an undecidable finite-cycle question"
desc: |
  There is a recursive bijection f of N such that it is undecidable, given n,
  whether f^(k)(n) = n for some k > 1, that is, whether n lies on a finite
  cycle of f. Built on the ternary coding of Turing machine computations: the
  orbit of the code of a start configuration closes iff the machine halts.
  Posed after Collatz's 1932 permutation. Page 599; proof read, not verified.
tags: []
sources: []
created: 2026-10-07T02:02:46Z
updated: 2026-10-07T19:35:39Z
---

# Theorem 8: a recursive bijection of N with an undecidable finite-cycle question

[[lehtonen_2008_two_undecidable_variants_collatz_problems/_index|Source digest]]

***

## Conventions and statement

Section 3 (page 599) recalls Collatz's 1932 permutation of N, the paper's
(6), f(3n) = 2n, f(3n − 1) = 4n − 1, f(3n − 2) = 4n − 3, and his question
whether the cycle containing 8 is finite. Problem 7 (page 599): given a
recursive bijection f : N → N and n ∈ N, decide whether there is k ∈ N,
k > 1, with f^(k)(n) = n. The coding C of Turing machine computations is
Definition 4 (page 597), as on
[[lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_6|the
Theorem 6 page]]; numbers are treated as words over the ternary alphabet
where prefixes are mentioned.

Theorem 8 (page 599): there exists a recursive bijection f for which
Problem 7 is undecidable.

## Proof and role

**Read status: claims checked; proof not verified.** The statement and its
proof were read on pages 599–600 of the held PDF on 2026-10-07. The proof
defines f in four cases. (1) On the code of an unfinished computation, f
appends the next ternary digit, as in Theorem 6. (2) On the code
C(M # w_0 # ... # w_l #) of a halted computation, f(n) is the code of the
start, C(M # w_0 #), followed by the digit 1 repeated to the same length as
n. (3) On a number of that padded shape, C(M # w_0 #) followed by ones, for
which no halting computation of M from w_0 has a code shorter than the
number, f(n) is the largest proper prefix of n. (4) Every other number is
fixed. The paper argues surjectivity and injectivity case by case
(pages 599–600). For instance, the start code m = C(M # w_0 #) is the image
of that code padded by one 1 (f(m1) = m, page 599); and if f(n_1) = f(n_2)
with n_1 < n_2 and f lengthens n_1, then n_1 is of the form (3), n_2 cannot
be, because the computation is deterministic, and f(n_2) is then either n_2
or a number with at least two digits 1, which the definition of f and the
coding exclude. For n = C(M # w_0 #): if M does not halt on w_0, the iterates
grow without bound and never return; if it halts, the iterates run up the
computation to its halting code, jump to the padded start of the same length,
and descend prefix by prefix back to n, so f^(k)(n) = n for some k > 1. Hence
Problem 7 for this f decides the halting problem. Nothing was verified here.

Role in the corpus: prior art for
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|the
ct_cycle_finiteness_fence lead, whose target, Kourovka 21.74 (b), asks
whether a given element of CT(Z) has only finite cycles]]. The two questions
differ in both respects that matter there: here the permutation is fixed and
the input is the point n, while 21.74 (b) takes the element as input and
asks about all of its cycles; and this f is defined through the coding and
is not residue-class-wise affine, so it lies outside CT(Z) and outside the
rcwa permutations the lead's doubling lemma accepts. The theorem therefore
settles nothing about 21.74, and its technique, a single permutation whose
affine steps extend a coded computation, is the pointwise cousin of the
machine encodings the lead proposes.
