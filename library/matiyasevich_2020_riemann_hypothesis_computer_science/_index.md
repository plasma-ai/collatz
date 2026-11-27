---
name: matiyasevich_2020_riemann_hypothesis_computer_science
title: "Matiyasevich (2020): the Riemann Hypothesis in computer science"
desc: |
  Matiyasevich, Theoret. Comput. Sci. 807 (2020) 257–265: the Riemann
  hypothesis holds iff an explicit register machine never halts, 29
  registers and 130 instructions by the published abstract. Read in the
  submitted version (CDMTCS-527, July 2018), whose machine has 24 registers
  and 128 increment and decrement instructions; the published text was not
  read. Claims checked in that version; its translation of the program into
  the machine is asserted, not proved.
tags: []
sources: []
license: unstated
created: 2026-11-25T05:23:46Z
updated: 2026-11-25T08:44:34Z
---

# Matiyasevich (2020): the Riemann Hypothesis in computer science

[[_index|..]]

***

## Source and access

Yu. Matiyasevich, *The Riemann Hypothesis in computer science*, Theoretical
Computer Science 807 (2020), 257–265, DOI
[10.1016/j.tcs.2019.07.028](https://doi.org/10.1016/j.tcs.2019.07.028). The
publisher's metadata record, read through Crossref on 2026-11-25, names
"© 2019 Elsevier B.V." and the publisher's open-archive user license for the
version of record from 2024-02-06. The published text was not read. Its
abstract, read on the author's publication list at
<https://logic.pdmi.ras.ru/~yumat/publications/> on 2026-11-25, reformulates
the hypothesis as the non-halting of a "register machine with 29 registers and
130 instructions".

The copy read is the submitted version, CDMTCS Research Report CDMTCS-527
(July 2018), from
<https://www.cs.auckland.ac.nz/research/groups/CDMTCS/researchreports/download.php?selected-id=692>:
a cover page and 14 pages numbered 1–14, footed "Preprint submitted to
Elsevier June 30, 2018". Its abstract and Figure 3 give a machine with 24
registers and 128 instructions, so the published machine differs from it; the
two texts were not compared. The report prints no license notice; the term of
the copy read is unstated. Page numbers below are the report's.

No file of this source is held: no license on record permits its
redistribution, and the card cites the editions it names above.

## Digest and reading status

Section 1 (pages 1–6) recalls Turing's Π^0_2 and Kreisel's Π^0_1 forms of
the hypothesis, the Diophantine equation that the DPRM theorem yields, the
Calude–Calude–Dinneen measure of a problem's difficulty as the size of the
simplest program that never halts iff the statement is true, and the earlier
machines (page 6): Yedidia–Aaronson's 5,372-state Turing machine, based on
the reformulation used by Davis–Matiyasevich–Robinson (1976), and a 744-state
one based on the reformulation of the author's book, Section 6.4.

Section 2 (pages 6–10) builds a new test. If the hypothesis holds, then
ψ(n) − n < (1/25) √n ln(n)^2 for every n > 1, (10), from Schoenfeld's bound
with constant 1/(8π) for n ≥ 74 and a direct check for n = 2, ..., 73; if
ψ(n) − n < C √n ln(n)^2 for some constant C and all large n, the hypothesis
holds, (11), by the Ω± theorem for ψ (page 6). Replacing ln of the least
common multiple of 1, ..., n by its integer binary logarithm, ln 2 by a
partial alternating sum, π(n) by Chebyshev-type bounds (19) and √n by a ratio
of double factorials (20), all for n ≥ 30, the paper derives an inequality in
integers, (21), and states that (21) holds for every n iff the hypothesis
holds, with n = 1, ..., 29 checked by direct calculation (page 8). Figure 2
(page 9) is a Python program that halts iff (21) fails for some n. Figure 3
(page 10) is a register machine with 24 registers, all empty at the start,
and 128 instructions of two kinds, increment a register, or decrement it and
jump if it is empty; it halts on a jump to instruction 0, and its caption
says it "never halts if and only the Riemann Hypothesis is true". The text
says the translation of Figure 2 into the machine "may be done quite
straightforwardly" (page 11) and gives no proof of it.

**What is proved and what is not.** In the version read, the direction the
corpus needs, from the hypothesis to non-halting, rests on (10), on the
explicit bounds (15), (19) and (20) and on finite computations, each argued or
cited in the text, and on the unproved agreement of Figure 3 with Figure 2.
With the Riemann hypothesis a theorem of
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the
Lean proof that the corpus accepts on its public verification record]], the
machine of Figure 3 never halts if it implements Figure 2 and the paper's
inequalities hold as stated; neither was checked here. The published
29-register machine stands at the grade of the published paper, which was
not read.

**Read status: claims checked in the submitted version; nothing verified.**
Inequalities (10), (11), (19)–(21) and the statements around them, and
Figures 2 and 3, were read on the page images of pages 6–10; the rest of the
report was read in the text layer. The derivations were read as exposition,
not verified, and Figure 3 was not compared with Figure 2. The published text
is unread.

**Hooks.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|L19's
hardness_frontier_register]] lists this machine among the settled programmed
instances of the Riemann hypothesis and composes it, as the corpus's own
step, with [[conway_1987_fractran/_index|Conway's FRACTRAN translation]] into
an unprinted partial generalized Collatz map; the register,
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's
complexity_transfer_ledger]] and
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|its
L417 copy]] record why that map gives no leverage on the 3x+1 problem. No
claim consumes the paper.
