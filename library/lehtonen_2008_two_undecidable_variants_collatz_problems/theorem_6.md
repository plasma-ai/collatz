---
name: lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_6
title: "Theorem 6: reaching 1 is undecidable for 3n + t on recursive odd sets"
desc: |
  There are recursive sets A_t, t = −9, ..., 9, partitioning the odd natural
  numbers, such that for f(n) = 3n + t on A_t and n/2 on even n it is
  undecidable, given n, whether some iterate f^(k)(n) equals 1. The sets code
  Turing machine computations in ternary; reaching 1 from the code of a start
  configuration is halting. Page 598; proof read, not verified.
tags: []
sources: []
created: 2026-10-07T02:02:46Z
updated: 2026-10-07T19:35:39Z
---

# Theorem 6: reaching 1 is undecidable for 3n + t on recursive odd sets

[[lehtonen_2008_two_undecidable_variants_collatz_problems/_index|Source digest]]

***

## Conventions and statement

N is the set of natural numbers and f^(k) the k-fold iterate. Problem 1
(page 597): given f : N → N and n ∈ N, decide whether f^(k)(n) = 1 for some
k ∈ N. A set A ⊆ N is recursive when membership in it is decidable. The
coding C (Definition 4, page 597) writes a Turing machine M, an initial
instantaneous description w_0 and a computation w_0 ⊢ w_1 ⊢ ... ⊢ w_l as a
ternary word C(M # w_0 # w_1 # ... # w_l # α) read as an odd natural number.
The paper's form (3) (page 597) is such an n with α free of # and n, as a
word, a prefix of C(M # w_0 # ... # w_l # w_(l+1) #) for a next step
w_l ⊢ w_(l+1): the incomplete code of an unfinished computation. Lemma 5
(page 598) gives, for every natural m, some t with |t| ≤ 9 such that 3m + t
is divisible by four but not by eight and (3m + t)/4 is not of the form (3).

Theorem 6 (page 598): there exists a choice of recursive sets A_t,
t = −9, −8, ..., 8, 9, such that Problem 1 is undecidable for

    f(n) = 3n + t if n ∈ A_t,   f(n) = n/2 if n is even.

That the sets A_t of the proof partition the odd natural numbers is stated in
the sentence before the theorem (page 598) and in the introduction (page 596),
not in the theorem's own words.

## Proof and role

**Read status: claims checked; proof not verified.** The statement and its
proof were read on pages 598–599 of the held PDF on 2026-10-07. The proof
defines f on the odd numbers case by case. On an odd n of the form (3) that
codes an unfinished computation, f(n) is the number one ternary digit longer
whose digits extend the code by the next digit of the computation, so
f(n) = 3n or 3n + 2 (after the leading 1 every digit is 0 or 2, and each
codeword begins with 2). On any other odd n > 9, f(n) = 3n + t with the
smallest t from Lemma 5, so that f(n) is divisible by four but not by eight
and the descent f(n)/2, f(n)/4 lands below n on a number that codes no
computation; for odd n ≤ 9 the values are fixed small numbers reaching 1. For
n of the form C(M # w_0 #): if M does not halt on w_0 the iterates grow
without bound; if it halts, the iterate that codes the complete computation
is followed by a step 3n + t, which is ≡ 4 (mod 8), and two halvings to a
smaller number, and the same argument repeats from every later odd value
above 9, so the orbit reaches 1. Hence some iterate of n is 1 iff M halts on
its initial description, and the halting problem is undecidable. The proof
does not argue separately that the sets A_t are recursive; membership turns
on recognising the form (3), computing the next step and choosing t, each
effective. Nothing was verified here.

Role in the corpus: a hardness fence on a Collatz-like family whose branch
sets are recursive rather than residue classes, recorded on
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|the
hardness_frontier_register beside Conway 1972 and Kurtz–Simon 2007, whose
families branch on residue classes and so are the sharper fences for the
affine residue-branch family]]. The theorem fixes the slopes 3 and 1/2 and
the offsets |t| ≤ 9 and moves the undecidability into the choice of the
sets; it says nothing about the 3n + 1 map itself.
