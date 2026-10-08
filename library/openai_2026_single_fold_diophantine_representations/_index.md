---
name: openai_2026_single_fold_diophantine_representations
title: "OpenAI (2026): Single-fold Diophantine representations"
desc: |
  Theorem 1.1: every recursively enumerable S in N^n has a polynomial P over
  Z with exactly one auxiliary tuple w in N^m solving P(a, w) = 0 for each a
  in S and none otherwise, every subsidiary variable counted: the
  single-fold conjecture, hence the finite-fold one; Corollary 1.2:
  solvability of bounded-degree integer polynomials in N^m is undecidable
  under an at-most-one-solution promise. No Collatz content. Unrefereed;
  claims checked; Theorem 1.1 formally verified, the rest not.
tags: []
sources: []
license: Apache-2.0
created: 2026-10-06T23:54:31Z
updated: 2026-10-07T19:38:48Z
---

# OpenAI (2026): Single-fold Diophantine representations

[[_index|..]]

[[openai_2026_single_fold_diophantine_representations/openai_2026_single_fold_diophantine_representations.pdf|openai_2026_single_fold_diophantine_representations.pdf]]: ...

***

OpenAI, *Single-fold Diophantine representations*, OpenAI Math Release preprint,
September 24, 2026. Released under the Apache License 2.0 at
<https://github.com/openai/math> (revision adc7f1241), folder
`preprints/Single-fold-Diophantine-representations-September-24-2026`; the held
PDF, `paper.pdf` in the release, is retained as
[openai_2026_single_fold_diophantine_representations.pdf](openai_2026_single_fold_diophantine_representations.pdf),
and the release's TeX bundle sits beside it as the
`.tex/openai_2026_single_fold_diophantine_representations/` sidecar. The term
was read in the release's root LICENSE file (Apache License 2.0) on 2026-10-06;
the PDF prints no license notice; the PDF and the TeX bundle were copied from
the release at that revision.

```bibtex
@misc{OAI:Single-fold-Diophantine-representations-September-24-2026,
  author = {{OpenAI}},
  title = {{Single-fold Diophantine representations}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Single-fold-Diophantine-representations-September-24-2026/paper.pdf}{OAI:Single-fold-Diophantine-representations-September-24-2026}},
  year = {2026}
}
```

**Read status: claims checked** for Theorem 1.1 and Corollary 1.2 (Section 1,
pages 2–3; lines 11–26), Definition 2.1 and Lemma 2.2 (page 4; lines 49–55),
Proposition 3.1 (page 5; line 80), Lemma 7.1 (page 16; line 350) and
Proposition 7.2 (page 17; line 371), read clause by clause in the converter's
reading copy. Read as exposition and not verified: the proof overview
(pages 3–4; lines 30–43), the proof of Lemma 2.2 (pages 4–5; lines 57–63),
the proof of Theorem 1.1 (pages 20–21; lines 454–456) and the proof of
Corollary 1.2 (page 21; lines 462–466). Not read: the proofs in Sections 3–7
and Appendices A–B (lines 72–348, 372–452 and 468–562). The paper numbers its
results by section and letters its appendices; the reading copy numbers the
results consecutively (Theorem 1, Corollary 2, Definition 3, Lemma 4,
Proposition 5, Lemmas 6 and 7, Lemma 13, Proposition 14) and leaves its
section headings unnumbered. The labels and statements were read on the page
images of the held PDF; locations give the print's page and the
reading copy's line. The paper's proofs are not checked here; Theorem 1.1
is formally verified instead, as recorded below.

## Contents

A release preprint, not refereed; the release's README warns that some
unformalized results could have issues. Statement-grade throughout; the
paper mentions neither Collatz nor Conway's generalized maps (checked by a
text search of the canonical).

**Objects (Section 1, page 2; canonical line 11).** N = {0, 1, 2, ...}. A set
S ⊆ N^n is recursively enumerable when a deterministic computation accepts
exactly its members. A Diophantine representation of S is a polynomial
P ∈ Z[A_1, ..., A_n, W_1, ..., W_m] with a ∈ S if and only if P(a, w) = 0
for some w ∈ N^m; it is single-fold when that complete tuple w is unique
whenever it exists, and finite-fold when the set of such tuples is finite
for every input. The count includes every auxiliary variable, those used
for subsidiary arithmetic operations included.

**Theorem 1.1 (page 2; line 13).** For every integer n ≥ 1 and every
recursively enumerable S ⊆ N^n there are an integer m ≥ 1 and a polynomial
P ∈ Z[A_1, ..., A_n, W_1, ..., W_m] such that for every a ∈ N^n the number
of w ∈ N^m with P(a, w) = 0 is 1 when a ∈ S and 0 when a ∉ S. The paper
presents this as the proof of Matiyasevich's single-fold conjecture over N
and, consequently, of the finite-fold conjecture (pages 1–2; lines 7 and 18).
The arithmetic constants are fixed once for all S and all inputs but are
existential: the theorem "gives existence of an integer polynomial without
displaying its coefficients or a procedure for numerically choosing those
constants" (page 3; line 24). **Corollary 1.2 (page 3; line 26):** there
exist integers m, D ≥ 1 for which no algorithm has the following property:
on every input polynomial F ∈ Z[W_1, ..., W_m] of total degree at most D
satisfying the promise that F has at most one zero in N^m, the algorithm
halts and correctly decides whether that zero set is nonempty. Its proof
(Section 8, page 21; lines 462–464) specializes one fixed single-fold
polynomial representing a nonrecursive recursively enumerable subset of N;
the bounds m, D are existential, the coefficients of the specialized
polynomials may grow with the input, the promise allows zero or one
solution, and nothing is claimed about the analogous promises over Z or Q
(page 21; line 466).

**Route (Sections 2–7 and Appendices A–B, pages 4–26).** Definition 2.1 and
Lemma 2.2 (page 4; lines 49–55) fix single-fold polynomial systems and show
that conjunction, composition and disjoint unions with case selectors
preserve uniqueness, after Matiyasevich's 1974 constructions.
Proposition 3.1 (page 5; line 80): the curve E : y^2 = x^3 − 25x has E(Q) of
rank one with torsion {O, (0, 0), (5, 0), (−5, 0)}, so every rational point
is uniquely nP + t; Lemma 3.2 and Lemma 3.3 (page 6; lines 91 and 99) give
unique codes for rational numbers and for the group law. Section 4 selects a
point for each index, takes the integer height W_j of a fixed multiple, and
uses the Néron–Tate height to get log W_j = a_E j^2 + O(1) with a bounded
error, a difference identity that singles out the index r = k^2, and a
uniquely represented function g with δ (log u)^2 < log g(u) < u log u for
large u (page 3; lines 34–39). Section 5 recovers exponentiation with unique
Pell witnesses from these two bounds and Section 6 tests binary digit
containment through Lucas's congruence (page 4; line 41). Section 7 encodes
the run of a deterministic counter machine with INC and TESTDEC
instructions: Lemma 7.1 (page 16; line 350) builds, for each recursively
enumerable S ⊆ N^n, a counter machine that halts from the input counters
exactly when a ∈ S; Proposition 7.2 (page 17; line 371) gives a finite
system of integer polynomial equations whose complete auxiliary tuple has
exactly one solution when the initialized machine halts and none otherwise,
a clock fixing one power-of-two base for the whole run; the sum of the
squares of the equations is P (page 21; line 454).

**Formal verification.** Theorem 1.1 is formally verified. This corpus's
verification built `OAI.SingleFold.main` from the release's Lean development
at revision adc7f1241 with toolchain `leanprover/lean4:v4.34.1` on 2026-10-08
and checked its axioms, which are exactly `propext`, `Classical.choice` and
`Quot.sound`; the release's comparator challenge
`lean/ComparatorChallenges/SingleFold.lean` pins the declaration, and its
fingerprint was found identical to the challenge. An audit of the Lean
statement clause by clause against this card found Theorem 1.1 exact: for
every `n >= 1` and every recursively enumerable `S` in `N^n` there are `m >=
1` and an integer polynomial `P` in `n` inputs and `m` witnesses such that an
input lies in `S` exactly when some witness tuple in `N^m` is a zero, and two
zeros for the same input are equal, the whole witness tuple counted. Not
certified: Corollary 1.2 and the finite-fold consequence, which the Lean
development does not state.

## Bears on

**Bears on.** Background only; no verdict changes. On
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's hardness-frontier register]]
and on
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity-transfer ledger]]
with its
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417 short copy]],
Corollary 1.2 is a non-descending undecidability row: hardness of a family of
polynomial equations under a uniqueness promise, with no residue-class map
involved, which says that a witness-uniqueness property buys no
decidability in general and transfers nothing to the single 3n + 1 map.
Prospective: the ct_cycle_finiteness_fence lead,
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/ct_cycle_finiteness_fence/_index|L19's class-transposition cycle-finiteness fence]]
on Kourovka 21.74 (whether it is decidable if a given element of Kohl's group
CT(Z) has only finite cycles, or no finite cycles), names this paper as at most
a method source, a
promise-unique undecidable set for a construction its route as drafted does
not need; nothing is consumed and no reduction is claimed. The shelf's held problem-side fence is
[[kurtz_simon_2007_generalized_collatz_undecidability/_index|Kurtz–Simon (2007)]].
