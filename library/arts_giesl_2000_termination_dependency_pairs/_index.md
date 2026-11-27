---
name: arts_giesl_2000_termination_dependency_pairs
title: "Arts–Giesl (2000): Termination of term rewriting using dependency pairs"
desc: |
  Arts–Giesl (2000): dependency pairs, which compare a rule's left side with
  the subterms of its right side headed by defined symbols, so that a term
  rewriting system terminates if and only if no infinite chain of them
  exists (Theorem 6) and standard orderings prove termination where a
  direct proof fails; the same for innermost termination. Refereed; unread.
tags: []
sources: []
license: reserved
created: 2026-10-25T18:42:08Z
updated: 2026-10-25T18:42:08Z
---

# Arts–Giesl (2000): Termination of term rewriting using dependency pairs

[[_index|..]]

***

## Source and access

Thomas Arts and Jürgen Giesl, *Termination of term rewriting using dependency
pairs*, Theoretical Computer Science **236** (2000), no. 1–2, 133–178. DOI
[10.1016/S0304-3975(99)00207-8](https://doi.org/10.1016/S0304-3975(99)00207-8).
The file read is the publisher's PDF from Elsevier's open archive on
ScienceDirect, from the article's page
`https://www.sciencedirect.com/science/article/pii/S0304397599002078`: 46 PDF
pages carrying printed pages 133–178 (printed page = file page + 132), a
typeset file with a text layer that drops some ligatures. The abstract and the
foot of printed page 133 print "© 2000 Elsevier Science B.V. All rights
reserved." The Crossref record for the DOI (read 2026-10-25) names, for the
version of record, Elsevier's open-archive user license
(https://www.elsevier.com/open-access/userlicense/1.0/) from 17 July 2013, and
Elsevier's text-and-data-mining license; neither is a Creative Commons license,
and free reading in the open archive is not an open license. The printed notice
gives the term reserved.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The paper gives techniques for proving termination and innermost termination
of term rewriting systems automatically. Rather than comparing the left and
right sides of each rule, it forms dependency pairs, which pair a rule's left
side with each subterm of its right side headed by a defined symbol. A system
terminates if and only if no infinite chain of dependency pairs exists
(Theorem 6, the termination criterion), and it terminates if and only if a
well-founded weakly monotonic quasi-ordering, closed under substitution,
weakly decreases every rule and strictly decreases every dependency pair
(Theorem 7). Since the rules need only weak decrease, simplification
orderings such as the recursive path ordering, polynomial orderings and the
Knuth–Bendix ordering, combined with argument filterings, prove termination
of many systems where no direct proof with them exists. The dependency graph
(Theorem 18) and narrowing (Theorem 27) refine the method. Section 3 carries
it over to innermost termination (Theorem 31, the innermost termination
criterion), which applies to systems that are not terminating and, for
certain classes of systems, implies termination.

Read status: unread. Nothing here is consumed yet; the statements above follow
the abstract and the statements of the named theorems, read on the text layer,
and no proof was checked.
The dependency-pair transformation is the setting of
[[yolcu_aaronson_heule_2021_automated_collatz/theorem_3_10|Yolcu–Aaronson–Heule's Theorem 3.10]],
that natural matrix interpretations cannot prove the termination of
Zantema's unary Collatz system even through its dependency pairs.
