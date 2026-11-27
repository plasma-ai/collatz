---
name: nashida_2026_termination_certificate_dichotomy
title: "Nashida (2026): Expanding cycles are not enough, a dichotomy for termination certificates of generalized Collatz maps"
desc: |
  Part I of two: for generalized Collatz maps branching modulo a power of 2
  into affine branches (Ax+b)/2^e with A odd, termination of a disentangled
  map is decidable and certified by a staged valuation ranking; an entangled
  map, Collatz included, has no such certificate. Unrefereed, AI-assisted
  preprint, with its Lean code; unread.
tags: []
sources: []
license:
  collatz_termination_certificate_dichotomy.tar.gz: Apache-2.0
  nashida_2026_termination_certificate_dichotomy.pdf: CC-BY-4.0
created: 2026-10-24T00:01:50Z
updated: 2026-10-24T03:58:00Z
---

# Nashida (2026): Expanding cycles are not enough, a dichotomy for termination certificates of generalized Collatz maps

[[_index|..]]

[[nashida_2026_termination_certificate_dichotomy/collatz_termination_certificate_dichotomy.tar.gz|collatz_termination_certificate_dichotomy.tar.gz]]: ...

[[nashida_2026_termination_certificate_dichotomy/nashida_2026_termination_certificate_dichotomy.pdf|nashida_2026_termination_certificate_dichotomy.pdf]]: ...

***

## Source and access

Hiroyuki Nashida, *Expanding cycles are not enough: a dichotomy for
termination certificates of generalized Collatz maps*, preprint, revision r3
dated October 2, 2026, 34 pages. Zenodo record
https://doi.org/10.5281/zenodo.23081448, published 2026-10-01 (concept DOI
10.5281/zenodo.23081447, which has this one version). It is Part I of two
companion papers; Part II is
[[nashida_2026_matrix_interpretation_barriers/_index|Nashida's dimension-free barriers]].

The held PDF is the file the record serves,
`collatz-termination-certificate-dichotomy-r3.pdf`, fetched from
https://zenodo.org/api/records/23081448/files/collatz-termination-certificate-dichotomy-r3.pdf/content
and held as `nashida_2026_termination_certificate_dichotomy.pdf`. The Zenodo
record, read 2026-10-23, names the Creative Commons Attribution 4.0 license
(`cc-by-4.0`); the PDF prints no terms.

The Lean 4 development the record points to is held as
[collatz_termination_certificate_dichotomy.tar.gz](collatz_termination_certificate_dichotomy.tar.gz): GitHub's archive of the repository
https://github.com/harappa/collatz-termination-certificate-dichotomy at commit
a138adb7c7efaec8addd06722f40f015c7f2d9be, fetched from
https://codeload.github.com/harappa/collatz-termination-certificate-dichotomy/tar.gz/a138adb7c7efaec8addd06722f40f015c7f2d9be.
The repository's LICENSE file at that commit is the Apache License, Version
2.0. Holding the archive is not a build, a kernel replay or a proof check.

Standing: an unrefereed preprint. Its first page discloses that generative AI
contributed substantially to the mathematics, the proofs, the Lean code and the
text, and the record says it has not been reviewed by human experts. The corpus
reads it as a lead to audit and re-derive, never as a premise.

## Digest and reading status

The paper studies the positivity-preserving generalized Collatz maps that
branch on residues modulo a power of 2 and apply affine branches
$x\mapsto(Ax+b)/2^e$ with $A$ odd, the class behind the rewriting systems of
[[yolcu_aaronson_heule_2021_automated_collatz/_index|Yolcu, Aaronson and Heule]]. Call a map entangled when some strongly connected component of its
finite residue graph holds both an expanding cycle and a branching vertex,
and disentangled otherwise. For a disentangled map, termination is decided by
a finite computation, and every terminating one has a staged valuation
certificate: a lexicographic ranking built from the logarithm, 2-adic
valuations at finitely many rational periodic points and finite-state
weights. For an entangled map, the Collatz map included, no such certificate
exists even with bounded corrections, and no ranking computed from the binary
digits by positive, finite arctic or primitive non-negative weighted automata
of positive growth decreases at every step; the abstract names an
equidistribution property of the binary digits of Terras preimages as the
key. By the author's account, the soundness of the certificates and five
examples are checked in Lean 4.

Read status: unread. Nothing here is consumed yet; the statements above follow
the abstract and were not checked against the body.
