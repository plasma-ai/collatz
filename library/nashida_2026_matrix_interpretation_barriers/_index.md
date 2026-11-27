---
name: nashida_2026_matrix_interpretation_barriers
title: "Nashida (2026): Dimension-free barriers for matrix interpretations of the Collatz rewriting system"
desc: |
  Part II of two: a non-negative affine matrix interpretation of any dimension
  weakly orienting all 11 rules of the Yolcu–Aaronson–Heule system has
  growth rate at most 0 on a primitive relevant block of maximal growth; also
  the maximal one-class weakenings of their modulo-8 conjectures provable by
  finite abstractions. Unrefereed, AI-assisted preprint; unread.
tags: []
sources: []
license:
  collatz_matrix_interpretation_barriers.tar.gz: Apache-2.0
  nashida_2026_matrix_interpretation_barriers.pdf: CC-BY-4.0
created: 2026-10-24T00:01:50Z
updated: 2026-11-25T14:39:13Z
---

# Nashida (2026): Dimension-free barriers for matrix interpretations of the Collatz rewriting system

[[_index|..]]

[[nashida_2026_matrix_interpretation_barriers/collatz_matrix_interpretation_barriers.tar.gz|collatz_matrix_interpretation_barriers.tar.gz]]: ...

[[nashida_2026_matrix_interpretation_barriers/nashida_2026_matrix_interpretation_barriers.pdf|nashida_2026_matrix_interpretation_barriers.pdf]]: ...

***

## Source and access

Hiroyuki Nashida, *Dimension-free barriers for matrix interpretations of the
Collatz rewriting system, and the maximal one-class weakenings of the
modulo-8 conjectures of Yolcu, Aaronson and Heule provable by finite
abstractions*, preprint, revision r3 dated October 2, 2026, 27 pages. Zenodo
record https://doi.org/10.5281/zenodo.23081492, published 2026-10-01
(concept DOI 10.5281/zenodo.23081491, which has this one version). It is
Part II of two companion papers and relies on Part I,
[[nashida_2026_termination_certificate_dichotomy/_index|Nashida's certificate dichotomy]].

The held PDF is the file the record serves,
`collatz-matrix-interpretation-barriers-r3.pdf`, fetched from
https://zenodo.org/api/records/23081492/files/collatz-matrix-interpretation-barriers-r3.pdf/content
and held as `nashida_2026_matrix_interpretation_barriers.pdf`. The Zenodo
record, read 2026-10-23, names the Creative Commons Attribution 4.0 license
(`cc-by-4.0`); the PDF prints no terms.

The Lean 4 development the record points to is held as
[collatz_matrix_interpretation_barriers.tar.gz](collatz_matrix_interpretation_barriers.tar.gz): GitHub's archive of the repository
https://github.com/harappa/collatz-matrix-interpretation-barriers at commit
8e7d6da6319c1c1b36ce3549fe06e00d0586a025, fetched from
https://codeload.github.com/harappa/collatz-matrix-interpretation-barriers/tar.gz/8e7d6da6319c1c1b36ce3549fe06e00d0586a025.
The repository's LICENSE file at that commit is the Apache License, Version
2.0. Holding the archive is not a build, a kernel replay or a proof check.

Standing: an unrefereed preprint. Its first page discloses that generative AI
contributed substantially to the mathematics, the proofs, the Lean code and the
text, and the record says it has not been reviewed by human experts. The corpus
reads it as a lead to audit and re-derive, never as a premise.

## Digest and reading status

[[yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule]] encoded the Collatz map as an 11-rule string rewriting system $T$ and
left four conjectures on the classes 1, 5 and 7 modulo 8 open. The paper
claims that if a non-negative affine matrix interpretation of any dimension
weakly orients all 11 rules of $T$, or of the reversed system, then a
primitive relevant block of maximal growth rate on the canonical binary
strings has growth rate at most 0. So, if the claim is right, an interpretation
with such a block of positive growth cannot serve in the first stage of rule
removal or in their relative top-termination argument, and upper triangular
interpretations satisfy $(M_f)_{ii}(M_t)_{ii}\le 1$ at relevant indices. The
proof rests on Part I's value-level barrier. The paper also claims to
determine, for each of the four conjectures, the maximal weakenings obtained
by adding one residue class that staged valuation certificates prove (for
instance 4089 and 10913 modulo $2^{14}$ for Conjecture 4.14); by the author's
account the seven weakenings are checked in Lean 4 and their maximality
follows from a table of 22 witnesses.

Read status: unread. Nothing here is consumed yet; the statements above follow
the abstract and were not checked against the body.
