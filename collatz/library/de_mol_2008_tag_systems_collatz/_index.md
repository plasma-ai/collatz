---
name: library/de_mol_2008_tag_systems_collatz
desc: |
  De Mol (2008), held 22 October 2007 manuscript: Theorem 2.1's three-symbol
  tag construction, shortcut-valued displays, step counts and reachability
  target. Printed map names are distinguished from the account's interpretation;
  focused source comparison retained, source proofs unverified.
tags: []
sources: []
license: unstated
created: 2026-07-25T02:33:00Z
updated: 2026-09-17T00:52:45Z
---

# library/de_mol_2008_tag_systems_collatz

[[library/_index|..]]

[[library/de_mol_2008_tag_systems_collatz/de_mol_2008_tag_systems_collatz.pdf|de_mol_2008_tag_systems_collatz.pdf]]: ...

[[library/de_mol_2008_tag_systems_collatz/evidence/_index|evidence/]]: Retained source-comparison inputs, focused review and scope-check entry point.

[[library/de_mol_2008_tag_systems_collatz/theorem_2_1|theorem_2_1]]: Theorem 2.1 in the held 2007 manuscript: the three-symbol tag construction,
its parity displays and counts, with printed map names distinguished from
the account's shortcut-map and halt-endpoint interpretations.

***

## Source and version

Liesbeth De Mol, *Tag systems and Collatz-like functions*, Theoret.
Comput. Sci. 390 (2008), 92-101. The bibliographic pointer recorded for this
holding is the Ghent University academic bibliography, biblio.ugent.be
record 436211.

The [[library/de_mol_2008_tag_systems_collatz/de_mol_2008_tag_systems_collatz.pdf|held PDF]]
is the canonical text for this account: a 17-page manuscript whose first-page
footer says it was submitted to *Theoretical Computer Science* on 22 October
2007. The journal page range above identifies the publication; it is **not**
the pagination of this file. References here use one-based PDF page numbers.
The visible page numbers on the inspected PDF pages 2, 5, 6, 7 and 8 agree
with those file-page numbers; the title page is PDF page 1.

The copy's URL and retrieval date were not recorded. Held as
[de_mol_2008_tag_systems_collatz.pdf](de_mol_2008_tag_systems_collatz.pdf):
196,655 bytes, SHA-256
`72ddd0fbecb7b023a44c2b85b66d5163288701ddeac2fb76ce015ea1467ba9bc`. The
manuscript prints no copyright or license statement, and no publisher page
applies to it; the term is unstated. It is readable without a password and is
held under its original filename. The published journal layout has not been
inspected or collated with this manuscript; journal pagination and theorem
wording are not substituted for the held text. No separate erratum or revised
edition is part of this account.

## Digest and reading status

The [[library/de_mol_2008_tag_systems_collatz/theorem_2_1|Theorem 2.1 account]]
records the exact rules, notation translation, displayed endpoints and counts,
and halt qualification of section 2.1. It supplies the construction provenance
behind
[[theory/models_computation/L17_tag_system_equivalence/_index|L17's
self-contained tag-system bridge]]. L17 cites De Mol as provenance, not as a
proof dependency. Its exact word inventories, first-arrival assertions and
composition argument retain their own self-contained warrant.

**Read status: claims checked**, limited to the tag-step and length-based halt
definition in section 1.1 (PDF p. 2), the definitions of C and C-prime in the
opening of section 2 (PDF pp. 5-6), and Theorem 2.1 with its alphabet, production
rules, unary encoding, two parity displays, stated step counts and final
reachability paragraph (section 2.1, PDF pp. 7-8, ending before section 2.2).
These statements and conventions were read against the held page images, using
text extraction as an aid. This records the author's statement reading, not
proof verification. A separate
[[library/de_mol_2008_tag_systems_collatz/evidence/verify/source_fidelity/_index|focused source-fidelity examination]]
retains its exact subject, clause comparisons and attribution qualifications;
it does not verify the account's mathematical inferences or L17's proof.

PDF pages 1, 2, 5, 6, 7 and 8 were inspected in full for identity, layout and
notation context. The general Collatz-like-function definition and the opening
of section 2.2 visible on those pages are context only. The general Theorems
2.2/2.3, their constructions and universality claims are not extracted or
claims checked here. The remaining PDF pages (3-4 and 9-17) were read for the
Theorem 2.1 page's whole-manuscript comparison with L17's attribution only to
confirm that they name $T_C$ twice in passing (pp. 11 and 13) and add nothing
about its map, halting convention or step counts; they are context only. Source
proofs have not been verified.

The map names require a qualification: PDF p. 5 defines C with odd output
3n+1, whereas p. 6 defines C-prime by C-prime(2m) = m and
C-prime(2m+1) = 3m+2. Theorem 2.1 and its surrounding prose on pp. 7-8
repeatedly name C. The account interprets the displayed outputs as C-prime
outputs; those displays do not themselves carry a C-prime or corpus-T label.
The account also interprets the length-based halt rule as making the initial
one-letter word $\alpha$ a halt endpoint, with no further segment from n = 1.
The source does not separately state that endpoint exception or a time-zero
convention. These interpretations remain author-recorded; the focused review
classified their attribution without verifying their mathematical truth.
