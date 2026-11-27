---
name: aaronson_2020_busy_beaver_frontier
title: "Aaronson (2020): the busy beaver frontier"
desc: |
  Aaronson, ACM SIGACT News 51(3) (2020) 32–54, read in the author's copy: a
  survey of the busy beaver function. Theorem 9 states, without proof, an
  explicit 744-state Turing machine, by Matiyasevich, O'Rear and the author,
  that halts iff the Riemann hypothesis is false; the program is in O'Rear's
  public repository and its compilation is not verified. Section 4 also
  notes the Collatz-like maps that record machines iterate. Claims checked;
  nothing verified.
tags: []
sources: []
license: unstated
created: 2026-11-25T05:23:46Z
updated: 2026-11-25T05:23:46Z
---

# Aaronson (2020): the busy beaver frontier

[[_index|..]]

***

## Source and access

Scott Aaronson, *The Busy Beaver Frontier*, ACM SIGACT News 51 (2020), no. 3,
32–54, DOI [10.1145/3427361.3427369](https://doi.org/10.1145/3427361.3427369).
The copy read is the author's PDF at
<https://www.scottaaronson.com/papers/bb.pdf>, fetched on 2026-11-25: 24 pages
with their own page numbers, a file creation date of 2023-09-05 in its
metadata, and a table of values given "as of July 2020" (page 9). It was not
compared with the SIGACT News print. It prints no copyright or license notice;
the term is unstated.

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

## Digest and reading status

Section 4 (pages 9–12) surveys the known values of BB(n). It warns that recent
bounds come mostly from online forums and code repositories rather than
refereed papers, that bugs may remain, and that better vetting and "ideally
formal verification" would help (page 9). Pages 10–11 note that the
Marxen–Buntrock five-state champion iterates a partial Collatz-like map,
x ↦ (5x + 18)/3 or (5x + 22)/3 on the classes 0 and 1 mod 3 and undefined on
the class 2, and that Conway showed a generalized Collatz problem
undecidable.

**Section 4.2, Theorems 6–9 (page 12).** Theorem 6 is Yedidia and Aaronson's
7,910-state machine that halts iff ZF plus the stationary Ramsey property is
inconsistent. Theorem 7 is O'Rear's 748-state machine for the inconsistency of
ZF, introduced with the words "Assuming O'Rear's construction is sound".
Theorem 8 is a 27-state
machine for Goldbach's conjecture. Theorem 9, credited to Matiyasevich,
O'Rear and the author: "There's an explicit 744-state Turing machine that
halts iff the Riemann Hypothesis is false." No proof is printed; footnote 25
points to a program file in O'Rear's repository
<https://github.com/sorear/metamath-turing-machines>, and footnote 22 explains
that "explicit" is needed, since otherwise such statements hold vacuously.
On 2026-11-25 the link of footnote 25 no longer resolved; the repository,
under the MIT license, holds the program at
`machines/2016-riemann-matiyasevich-aaronson-744/` as a source file and a
744-state machine table. Its README says that compiling each source file must
reproduce its machine table, and it states no proof that the compiler or the
program is correct.
[[matiyasevich_2020_riemann_hypothesis_computer_science/_index|Matiyasevich's
2018 preprint]] (page 6) says that the 744-state machine uses the
reformulation of his book's Section 6.4, and
[[matiyasevich_2018_riemann_hypothesis_parity_binomial_coefficients/_index|his
2018 paper]] (page 49) credits the reduction to Schoenfeld's explicit form of
the hypothesis.

**What is not proved.** Theorem 9 is stated, not proved: neither the
arithmetic criterion that the program checks nor the compilation of the
program into 744 states is argued in the survey, and neither was checked here.
With the Riemann hypothesis a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof that the corpus accepts on its public verification record]], the
744-state machine never halts if Theorem 9's machine does what the theorem
says.

**Read status: claims checked; nothing verified.** The abstract, Section 1's
definitions and Section 4 through Section 4.2 were read; Theorems 6–9 and
their footnotes were read on the page image of page 12. The repository's
README, its file listing and the program's source file were read on
2026-11-25; the program was not compiled or run.

**Hooks.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's
hardness_frontier_register]] lists Theorem 9's machine among the settled
programmed instances of the Riemann hypothesis, settled only if its
compilation is right, and gives the reasons such instances give no leverage
on the 3x+1 problem. Its earlier
[[yedidia_aaronson_2016_small_turing_machine_independent_set_theory/_index|5,372-state
counterpart]] has its own card. No claim consumes the survey.
