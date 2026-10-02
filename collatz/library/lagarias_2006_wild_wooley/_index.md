---
name: library/lagarias_2006_wild_wooley
title: "Wild and Wooley Numbers"
desc: |
  Wooley membership decidability and the distinction between two rational semigroups.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# Wild and Wooley Numbers

[[library/_index|..]]

[[library/lagarias_2006_wild_wooley/lagarias_2006_wild_wooley.pdf|lagarias_2006_wild_wooley.pdf]]: ...

[[library/lagarias_2006_wild_wooley/theorem_2_1|theorem_2_1]]: Decidability and a generator-product witness for each positive rational in the Wooley semigroup.

***

Jeffrey C. Lagarias, *Wild and Wooley Numbers*, American Mathematical Monthly
**113** (2006), 97–108; published identity recorded in the
[author's bibliography](https://websites.umich.edu/~lagarias/3x%2B1.html).
The inspected [primary full text](https://arxiv.org/pdf/math/0411141v2) is
[arXiv:math/0411141v2](https://arxiv.org/abs/math/0411141v2), deposited May 4,
2005 and internally dated May 1. All result references here use this version.
No general redistribution permission was verified under the legacy arXiv
license: the abstract page reads "assumed 1991-2003 license"
(https://arxiv.org/abs/math/0411141v2, read 2026-10-02), every other right
reserved. Held as
[lagarias_2006_wild_wooley.pdf](lagarias_2006_wild_wooley.pdf): 141,602 bytes,
SHA-256 `1456ac1b98bc800f27cecadbe1289d64700c3bf3b00be53fa2e24a70df3734e0`.

**Read status: claims checked for Theorem 2.1, preprint p. 4**, and the
semigroup and irreducibility definitions in Section 1. The proof structure was
read for a pointer, not independently verified. Other theorems and examples
are not imported as checked results.

The Wooley semigroup uses only ratios `(3n+2)/(2n+1)` for nonnegative integers
`n`; the wild semigroup additionally allows `1/2`. The distinction between an
integer belonging to either semigroup and an irreducible integer in it is
essential: the paper calls the latter objects Wooley or wild *numbers*.

The extracted [[library/lagarias_2006_wild_wooley/theorem_2_1|Theorem 2.1]]
is a decision result for positive rational membership in the smaller semigroup.
Its argument exploits that every generator exceeds `3/2`, which bounds the
number of factors in a representation. This makes the paper useful for
research on effective relaxations of the orbit problem and finite certificates
for rational identities.

Adjoining a contracting generator changes that elementary search argument.
The companion [[library/applegate_lagarias_2006_semigroup/_index|The 3x+1 Semigroup]]
gives the completed characterization relevant to wild integers. Neither
semigroup membership nor integer irreducibility by itself specifies a valid
ordered Collatz trajectory.
