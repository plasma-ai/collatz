---
name: lehtonen_2008_two_undecidable_variants_collatz_problems
title: "Lehtonen (2008): two undecidable variants of Collatz's problems"
desc: |
  Lehtonen, Theoret. Comput. Sci. 407 (2008) 596–600, held as the publisher
  PDF (term reserved). Theorem 6: with recursive sets A_t partitioning the odd
  numbers, whether some iterate reaches 1 is undecidable for f(n) = 3n + t on
  A_t, |t| ≤ 9, and n/2 on even n; Theorem 8: a recursive bijection of N for
  which whether n lies on a finite cycle is undecidable, posed after Collatz's
  1932 permutation. Both by a ternary coding of Turing machine computations.
  Claims checked; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-10-07T02:02:46Z
updated: 2026-10-07T19:35:39Z
---

# Lehtonen (2008): two undecidable variants of Collatz's problems

[[_index|..]]

[[lehtonen_2008_two_undecidable_variants_collatz_problems/lehtonen_2008_two_undecidable_variants_collatz_problems.pdf|lehtonen_2008_two_undecidable_variants_collatz_problems.pdf]]: ...

[[lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_6|theorem_6]]: There are recursive sets A_t, t = −9, ..., 9, partitioning the odd natural
numbers, such that for f(n) = 3n + t on A_t and n/2 on even n it is
undecidable, given n, whether some iterate f^(k)(n) equals 1. The sets code
Turing machine computations in ternary; reaching 1 from the code of a start
configuration is halting. Page 598; proof read, not verified.

[[lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_8|theorem_8]]: There is a recursive bijection f of N such that it is undecidable, given n,
whether f^(k)(n) = n for some k > 1, that is, whether n lies on a finite
cycle of f. Built on the ternary coding of Turing machine computations: the
orbit of the code of a start configuration closes iff the machine halts.
Posed after Collatz's 1932 permutation. Page 599; proof read, not verified.

***

## Source and access

Eero Lehtonen, *Two undecidable variants of Collatz's problems*, Theoretical
Computer Science 407 (2008), 596–600, a Note (received 21 September 2007,
revised 5 August 2008, accepted 25 August 2008; doi
10.1016/j.tcs.2008.08.029). Held as
[lehtonen_2008_two_undecidable_variants_collatz_problems.pdf](lehtonen_2008_two_undecidable_variants_collatz_problems.pdf),
the publisher's PDF of the journal article, five pages numbered 596–600,
retrieved from the publisher's site on 2026-10-07 (the fetch URL was not
recorded; the DOI link is https://doi.org/10.1016/j.tcs.2008.08.029); page
numbers below are the journal's. Terms: the first page prints "© 2008
Elsevier B.V. All rights reserved." under the abstract and in its front-matter
line, so the term is `reserved`. The held Lagarias bibliography
([[lagarias_2006_annotated_bibliography_2/_index|part 2, item 57]]) prints
the title as "Two undecidable versions of Collatz's problems"; the article's
own title reads "variants", which this card follows. The author's 2009
conference paper
([[lehtonen_2009_undecidable_permutation_natural_numbers/_index|held as page
captures]]) continues Section 3 with a binary coding and five affine pieces.

## Digest and reading status

Section 1 (page 596) states the 3n + 1 conjecture and the method, a coding of
Turing machine computations as natural numbers; Section 2 writes the codes in
ternary, so that an affine step on a code extends the coded computation by one
digit.

Section 2 (pages 597–599). Problem 1: given f : N → N and n ∈ N, decide
whether f^(k)(n) = 1 for some k ∈ N. Conjecture 2 is Collatz's conjecture for
C(n) = 3n + 1 on odd n and n/2 on even n; Conjecture 3, that Problem 1 is
decidable for C, is recorded as open with it, and Conway's undecidable
variant of Problem 1 is cited. Definition 4 (page 597) codes the words that
describe a Turing machine M (alphabet, states, transition list) and its
instantaneous descriptions letter by letter into codewords over {0, 2} and
puts the digit 1 in front, so every code C(w), read in ternary, is odd. The
paper's form (3) (page 597) is n = C(M # w_0 # w_1 # ... # w_l # α), with
w_0 a legal initial description, w_0 ⊢ w_1 ⊢ ... ⊢ w_l, α free of #, and n,
as a word, a prefix of the code C(M # w_0 # ... # w_l # w_(l+1) #) of the
computation one step longer: the incomplete code of an unfinished
computation. Lemma 5 (page 598): for every natural m some t with |t| ≤ 9
makes 3m + t divisible by four and not by eight with (3m + t)/4 not of the
form (3).
[[lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_6|Theorem
6 (page 598): there is a choice of recursive sets A_t, t = −9, ..., 9,
partitioning the odd natural numbers, such that Problem 1 is undecidable for
f(n) = 3n + t when n ∈ A_t and f(n) = n/2 when n is even]]: on the code of
an unfinished computation f appends one ternary digit (3n or 3n + 2), on the
code of a halted computation Lemma 5 chooses the t that starts a descent by
halvings which never lands on another computation's code, and for n of the
form C(M # w_0 #) some iterate reaches 1 iff M halts on w_0.

Section 3 (pages 599–600) recalls Collatz's 1932 permutation of N, the
paper's (6): f(3n) = 2n, f(3n − 1) = 4n − 1, f(3n − 2) = 4n − 3, and
Collatz's question whether the cycle containing 8 is finite, which the paper
calls the original Collatz's problem. Problem 7: given a recursive bijection
f : N → N and n ∈ N, decide whether f^(k)(n) = n for some k > 1.
[[lehtonen_2008_two_undecidable_variants_collatz_problems/theorem_8|Theorem
8 (page 599): there is a recursive bijection f for which Problem 7 is
undecidable]]: f appends a digit to the code of an unfinished computation,
sends the code of a halted computation to the code of its start padded with
the digit 1 to the same length, sends such a padded number to its largest
proper prefix while no halting code of that start is shorter than it, and
fixes every other number; the orbit of C(M # w_0 #) returns to it iff M
halts on w_0.

**Read status: claims checked; proofs not verified.** The statements of
Problems 1 and 7, Conjectures 2 and 3, Definition 4, Lemma 5 and Theorems 6
and 8 were read clause by clause on the page images on 2026-10-07; the two
proofs (pages 598–600) were read as exposition, and the injectivity and
surjectivity case analysis of Theorem 8's f was not checked. The converter's
reading copy prints both bracket codes of Definition 4 as C′([ ]) where page
597 reads C′([) = 20 and C′(]) = 200, runs the first page's front matter
together, drops its footer and doi line, and spells Erdös as Erdős; the PDF
governs Definition 4.

**Bears on.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|The
ct_cycle_finiteness_fence lead read this paper first in its prior-art check:
Theorem 8 makes a pointwise cycle question undecidable for one fixed
recursive bijection with the point as input, while Kourovka 21.74 (b) asks
about the whole cycle structure of a varying element of CT(Z); the bijection
is not residue-class-wise affine, so neither the problem nor the permutation
is the lead's, and the paper settles nothing about 21.74]].
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|The
hardness_frontier_register records Theorem 6 beside Conway and Kurtz–Simon as
a fence on the family with recursive branch sets rather than residue
classes, computability-grade like every row there]].
