---
name: library/everett_1977_iteration
title: "Iteration of the number-theoretic function"
desc: |
  Everett 1977 density-of-descent paper; the publisher's open-archive PDF
  is held, its Theorem 2 (page 45) located, the statements unread.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-22T09:30:58Z
---

# Iteration of the number-theoretic function

[[library/_index|..]]

[[library/everett_1977_iteration/everett_1977_iteration.pdf|everett_1977_iteration.pdf]]: ...

***

C. J. Everett, *Iteration of the number-theoretic function f(2n)=n,
f(2n+1)=3n+2*, Advances in Mathematics **25**(1) (July 1977), 42–45,
[DOI 10.1016/0001-8708(77)90087-1](https://doi.org/10.1016/0001-8708(77)90087-1).
The [publisher record](https://www.sciencedirect.com/science/article/pii/0001870877900871)
provides the citation and abstract and advertises an open-archive PDF under an
Elsevier user license. No separate deposited version was inspected.

The publisher's PDF is held: fetched 2026-09-22 from
`https://www.sciencedirect.com/science/article/pii/0001870877900871/pdf` (the
article's open-archive PDF link on ScienceDirect, whose per-request query
string is not recorded), served without charge. It has 4 PDF pages carrying the
printed pages 42–45, a 2003 Acrobat Capture scan with an OCR text layer that
garbles the displays; the first page prints the running head "ADVANCES IN
MATHEMATICS 25, 42-45 (1977)", the author's affiliation at the Los Alamos
Scientific Laboratory, and "Copyright © 1977 by Academic Press, Inc. All rights
of reproduction in any form reserved.", with no license notice. Held as
[everett_1977_iteration.pdf](everett_1977_iteration.pdf): 186,114 bytes,
SHA-256 `eda7d22bbcdedb3aab650a5602fa08cf8281ccf15f7d29b2ef4890cb19c45f7b`.

**Read status: unread.** The first page was read and the theorem statements
were located in the text layer when the file was filed: Section II states
Theorem 1 (page 43), that an arbitrary diadic sequence {x_0, ..., x_{N−1}}
arises via the parity correspondence (3) from a unique integer m < 2^N, and
Section III, "A density theorem", defines A(M) as the number of positive
integers m < M having some iterate f^k(m) < m (page 44) and states Theorem 2
(page 45): "almost every" integer m has some iterate m_k = f^k(m) < m, in the
sense that the density A(M)/M of such integers approaches unity. These
statements were located and read at statement level, not checked clause by
clause; no proof is extracted. No redistribution permission is inferred from
the open-archive label.

The title's function is the shortcut Collatz map: writing an odd input as
`m=2n+1` gives `f(m)=(3m+1)/2`, while even inputs are halved.
The abstract reports that almost every starting integer has an iterate smaller
than itself. This is a lead to a density result about eventual descent; it is
not an abstract-level warrant for almost-everywhere arrival at 1.

The source belongs beside Terras's work when tracing the original literature on
finite stopping time. It can help prevent conflating a downward excursion with
finite total stopping time. Before using its theorem quantitatively, a reader
must recover the full statement, its meaning of almost every, and the order of
its limiting quantifiers. This card preserves that outstanding reading boundary
instead of substituting a later survey for Everett's original argument.
