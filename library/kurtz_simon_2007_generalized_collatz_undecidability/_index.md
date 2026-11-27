---
name: kurtz_simon_2007_generalized_collatz_undecidability
title: "Kurtz–Simon (2007): the undecidability of the generalized Collatz problem"
desc: |
  Kurtz–Simon (2007), TAMC 2007, LNCS 4484: for a Collatz function in the
  affine residue-branch sense of its Definition 1.2, whether every input
  reaches 1 is undecidable (Theorem 1.4) and Π_2-complete (Theorem 1.5),
  strengthening Conway's form over inputs 2^k; the problem-side hardness
  fence the L19, L566, L417 and L527 pages cite. Author's copy read (26
  December 2006, six pages, main-result section empty, so the theorems
  come without proof); claims checked; LNCS print not held.
tags: []
sources: []
license: unstated
created: 2026-09-22T05:58:28Z
updated: 2026-10-13T21:44:54Z
---

# Kurtz–Simon (2007): the undecidability of the generalized Collatz problem

[[_index|..]]

***

## Source and access

Stuart A. Kurtz and Janos Simon, *The Undecidability of the Generalized Collatz
Problem*, in Theory and Applications of Models of Computation (TAMC 2007),
Lecture Notes in Computer Science **4484**, Springer, 2007, 542–553. DOI
[10.1007/978-3-540-72504-6_49](https://doi.org/10.1007/978-3-540-72504-6_49).
The copy read is the authors' copy from the second author's university page,
`https://people.cs.uchicago.edu/~simon/RES/collatz.pdf`, fetched 2026-09-21: 6
letter-size PDF pages with a text layer, dated "December 26, 2006" on the first
page, giving both authors' affiliation as the Department of Computer Science,
The University of Chicago, and carrying neither the LNCS pagination nor the
volume's front matter; the published chapter's text and numbering were not
compared with it. No license notice is printed, and no publisher page applies to
the authors' copy; the term is unstated. The copy read was
`kurtz_simon_2007_generalized_collatz_undecidability.pdf` (69,284 bytes).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The author's copy read is a six-page draft whose printed page numbers equal
its file pages. It states the paper's results on page 2 and proves none of
them: Section 3, headed "The Main Result" (page 5), has a heading and no
text; every reference except Minsky 1961 (printed Minski) is an empty entry;
and the introduction's citations print as unresolved marks. What the file
does carry is the family definition, the two main theorems, the theorem of
Conway's they strengthen, and the register-machine half of the method
(Theorem 2.3, with a partly printed proof). The twelve-page LNCS chapter is
not held, so whether its text differs from this draft is not recorded here.

**The family (Definition 1.2, page 2).** A Collatz function is given by an
integer n and rational numbers a_i, b_i for i < n such that, in the print's
words, "whenever x ≅ i mod p, then g(x) = a_i x + b_i is integral" (page 2).
The modulus letter p is never introduced; the note that follows says the
original problem has p = 2, so the definition reads with p = n: one rational
affine rule per residue class modulo n, each required to return an integer
on its class. That note writes the two original branches as b_0 = n/2 and
b_1 = 3n + 1, reusing the letter of the additive constants for the branch
functions and n for the variable; the paper's own map on page 1 is g : ω → ω
with g(x) = x/2 for even and 3x + 1 for odd arguments (the case conditions
there are written on n while the argument is x). The definition asks for
integrality only; it says nothing about positivity or about the values
staying in ω, and the paper attributes the definition to Conway through two
unresolved citations. Problem 1.3 (page 2) asks whether it can be decided,
from a representation of a Collatz function g, whether every integer x > 0
has an iterate g^(i)(x) = 1.

**The results (page 2).** Theorem 1.4: for a given Collatz function g it is
undecidable whether every integer x has an i with g^(i)(x) = 1. Theorem 1.5
sharpens this to a classification: writing range−g() for the set of x with
some g^(i)(x) = 1, the problem whether range−g() = ω is, in the print's
words, "Π_2complete" (page 2), which this card reads as Π_2-complete in the
arithmetical hierarchy, the class the corpus writes Π^0_2. The paper calls
Theorem 1.5 the somewhat stronger version of Theorem 1.4. Both build on
Theorem 1.6 (page 2), which the paper attributes to Conway with no reference
attached: for a given Collatz function g it is undecidable whether every x
of the form 2^k reaches 1. The quantifier ranges differ across the three
statements: Problem 1.3 asks about x > 0, Theorem 1.4 about all integers x,
and Theorem 1.5 about all of ω, zero included; the copy read does not
reconcile them, and the consumers below lean on none of the three readings.

**The method (pages 3–5).** Page 3 explains why Conway's construction does
not settle Problem 1.3: there the integers encode instantaneous descriptions
of a register machine and the iterates of g carry out its steps, but only
the integers 2^k encode initial configurations (input k), so what g does
from every other start says nothing about whether the machine is total. The
remedy is a double simulation: an outer run of the machine, which halts if
and only if the machine does, and an inner run that checks the outer for
consistency and always halts, the outer advancing only when the inner
agrees. Section 2 defines register machines (registers holding naturals;
increment, two-way decrement and halt instructions; ψ_M(i) = j when the
machine started in state 0 with i in register 0 halts with j there), states
Theorem 2.1 (the partial recursive functions are exactly the ψ_M) and
Minsky's Theorem 2.2 (two registers suffice; not used), and states Theorem
2.3 (page 4) with a partly printed proof: from any register machine M one
can effectively build a second register machine M′ so that M is total
exactly when M′, started in any configuration whatsoever, eventually reaches
a halting configuration. The proof lists M′'s registers (inner and outer
copies of each register of M, an input register, an inner and an outer
clock, temporaries) and argues that the inner loop always terminates because
its clock decreases; Figure 1 (page 5), which should list the program's
lines, prints only its first line, while the text refers to lines (4), (5),
(10) and (11), and the half of the argument tying the outer loop to the
totality of M is not on the page. The step from M′ to a Collatz function,
which would give Theorems 1.4 and 1.5, would belong to the empty Section 3.

**Hooks.**
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/minimal_gap_object/_index|L19's minimal_gap_object lead]]
lists the paper by DOI among its anchors for Π^0_2-completeness, beside
Conway's 1972 definition of the generalized family: that is Theorem 1.5,
which the copy read states in the subscript-only notation Π_2 and does not
prove. The lead's own definition of a generalized Collatz function, which it
attributes to Conway, asks for positive-integer values; Definition 1.2 here
asks for integer values only, a difference between two records that the
lead's attribution to Conway, not to this paper, keeps outside this card.
[[../wiki/research/models_computation/immortal_tag_configurations_l19/leads/hardness_frontier_register/_index|Its hardness_frontier_register lead]]
records that Kurtz–Simon's exact branch-form hypotheses are held at
secondary grade and must be pinned against the primary source before any
corpus row consumes them; this card pins them to Definition 1.2 of the author's copy read, not to the LNCS print, and the lead's sentence stands as
written. The same register also carries, beside this paper's
family-level fence, undecidability rows from an unrefereed release
(forced-flow particle machines, single-fold Diophantine representations,
Hilbert's tenth problem over Q), each read as a stronger-family or
non-descending result that reaches the 3n + 1 instance no more than
Theorem 1.4 does. Its row on settled programmed instances cites Theorem 1.5,
stated but not proved in the copy read, for the Π^0_2-completeness of the
family's question, against which one settled Π^0_1 instance of the family
decides nothing.
[[../wiki/research/models_computation/immortal_tag_configurations_l19/doors/minimal_programmable_extension/_index|L19's minimal_programmable_extension door]]
poses its boundary question against the published one, Conway 1972 with
Kurtz–Simon 2007 for the programmable generalized family and De Mol 2008
for the tag costume of the instance; the Π^0_2-completeness it names is
Theorem 1.5.
[[../wiki/research/g2_divergence/carry_four_gap_reduction_l566/leads/complexity_transfer_ledger/_index|L566's complexity_transfer_ledger lead]]
and [[../wiki/research/g2_divergence/carry_four_gap_reduction_l417/leads/complexity_transfer_ledger/_index|L417's]]
cite it as the strengthened form of Conway's undecidability of the
generalized halting problem and file it as a stronger-family fence that
does not descend to the 3n + 1 instance: that is Theorem 1.4 against
Theorem 1.6 (every input instead of the inputs 2^k), with Theorem 1.5 as
the classification L566's costume table calls the stronger Kurtz–Simon
classification, and the print agrees.
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/descriptive_axis_wall/_index|L527's descriptive_axis_wall lead]]
names Conway 1972 with Kurtz–Simon 2007 as the problem-side Π^0_2 family
hardness in its located-in-spirit triple, again Theorem 1.5. Every consumer
cites the paper by name or DOI and none transcribes a statement, so the only
difference between what the consumers attribute to this paper and the print
is the superscript 0 the corpus supplies for the print's Π_2. No claim
consumes the paper, and no result page is extracted. The shelf's related cards are
[[de_mol_2008_tag_systems_collatz/_index|De Mol (2008)]] and
[[de_mol_2009_solvability_boundaries_tag_systems/_index|De Mol (2009)]].

**Read status: claims checked.** The map and Problem 1.1 (page 1);
Definition 1.2 with its note, Problem 1.3, Theorems 1.4 and 1.5 with the
definition of range−g(), and Theorem 1.6 as the authors restate it (page 2);
and Theorems 2.1 and 2.3, with Theorem 2.2 as the authors restate Minsky's
result (page 4), were read clause by clause on the page images of the author's copy, and all six of its pages were read in full, text layer and
image. No proof grade applies: the copy read has no proof of Theorems 1.4
and 1.5, and the proof of Theorem 2.3 was read as exposition, not verified,
with its Figure 1 truncated. Unread: the LNCS chapter of record, which is
not held; its wording, numbering and Section 3 have not been compared with
the draft.
