---
name: yedidia_aaronson_2016_small_turing_machine_independent_set_theory
title: "Yedidia–Aaronson (2016): a relatively small Turing machine whose behavior is independent of set theory"
desc: |
  Yedidia and Aaronson, arXiv:1605.04343 (v1, the only version; Complex
  Systems 25(4), 2016): one-tape two-symbol Turing machines of 7,910, 4,888
  and 5,372 states built with the Laconic compiler, the last meant to halt
  iff the Riemann hypothesis fails, through an arithmetic criterion
  credited to "Lagarias [5]" (the volume holding Davis–Matiyasevich–Robinson
  1976). No proof that the compilation is correct is given. Claims checked
  for Section 5; nothing verified.
tags: []
sources: []
license: reserved
created: 2026-11-25T05:23:46Z
updated: 2026-11-25T08:44:34Z
---

# Yedidia–Aaronson (2016): a relatively small Turing machine whose behavior is independent of set theory

[[_index|..]]

***

## Source and access

Adam Yedidia and Scott Aaronson, *A Relatively Small Turing Machine Whose
Behavior Is Independent of Set Theory*,
[arXiv:1605.04343](https://arxiv.org/abs/1605.04343), submitted 13 May 2016;
the arXiv record, read on 2026-11-25, lists v1 as the only version and the
arXiv non-exclusive distribution license, so the term is `reserved`. The
journal version, Complex Systems 25 (2016), no. 4, DOI
[10.25088/ComplexSystems.25.4.297](https://doi.org/10.25088/ComplexSystems.25.4.297),
was not read or compared. The copy read is the arXiv v1 PDF: 31 pages dated
May 17, 2016 on its first page; page numbers below are its own.

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Digest and reading status

The paper builds explicit one-tape Turing machines over a two-symbol alphabet
that run from a blank tape: Z, with 7,910 states, built on Friedman's
statements about order-invariant graphs, which by the abstract cannot be
proved in ZFC to run forever if ZFC is consistent (Section 3); G, with 4,888
states, for Goldbach's conjecture (Section 4); and R, with 5,372 states, for
the Riemann hypothesis (Section 5). It builds them with a chain of
compilers: the language Laconic, an intermediate multi-tape language TMD, and
an on-tape interpreter that turns a TMD program into a single-tape machine
(Sections 6–8). Footnote 3 (page 7) notes that a proved statement such as
Fermat's Last Theorem has "complexity" 1 in this sense, the size of the
smallest machine that runs forever.

**Section 5 (pages 11–12).** The machine R is said to encode the hypothesis,
"to know whether this machine halts is to know whether the Riemann Hypothesis
is true" (page 11), and its explicit description is placed in the first
author's public repository (reference [25], not read here). R checks Statement
4, which the paper says "was shown by Lagarias [5]" to be equivalent to the
hypothesis: for every integer n ≥ 1, the square of the difference between the
harmonic sum up to δ(n) and n^2/2 is below 36n^3, where δ(x) is the product
over n < x and j ≤ n of η(j), with η(j) = p when j is a power of the prime p
and 1 otherwise. Reference [5] is printed as F. Browder, *Mathematical
Developments Arising from Hilbert Problems*, American Mathematical Society,
Volume 28, Part 1: the volume that holds the Davis–Matiyasevich–Robinson
paper, with no paper of Lagarias named.
[[matiyasevich_2018_riemann_hypothesis_parity_binomial_coefficients/_index|Matiyasevich
(2018)]] (page 49) traces the criterion to H. Shapiro, as given in Section 2
of the Davis–Matiyasevich–Robinson paper. Section 5.2 rewrites Statement 4
in integers, l(n) < r(n) with factorial-cleared numerators, and footnote 7
asserts without proof that the divisions involved are exact. The program
halts at the first n with l(n) ≥ r(n). The state counts of R are 36,146 by a
direct compilation and 5,372 with the on-tape interpreter (Section 8.1), split
as 371 initializer, 1,141 printer and 3,860 processor states (Section 8.5).

**What is not proved.** The paper gives no proof that the compiled machine
implements the program, nor that the integer form matches Statement 4, and it
cites Statement 4's equivalence with the hypothesis without proof. The runs it
reports are of Z for ten billion steps and of a small test machine (Appendix
C, page 25). With the Riemann hypothesis a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof that the corpus accepts on its public verification record]], R
never halts if the direction from the hypothesis to Statement 4 holds, which rests on the 1976 paper, not read here, and if the compilation
chain is right.

**Read status: claims checked; nothing verified.** The abstract, Section 1.3,
the related-work section, the opening of Section 3, Section 5, the tables of
Sections 8.1 and 8.5, Section 9, Appendix C's preface and the reference list
were read; Statement 4, the definition of δ and the integer form were read on
the page image of page 11. No proof is
given for the compilation, and none was attempted here. The machine listings
and the repository were not read.

**Hooks.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's
hardness_frontier_register]] lists R among the settled programmed instances
of the Riemann hypothesis, at the standing above: settled if its compilation
is right, and giving no leverage on the 3x+1 problem. The
[[aaronson_2020_busy_beaver_frontier/_index|busy beaver survey]] records the
later 744-state machine for the same hypothesis. No claim consumes the paper.
