---
name: chamberland_2015_averaging_structure
title: "Chamberland (2015): Averaging Structure in the 3x+1 Problem"
desc: |
  Chamberland (2015): the generating functions of the iterates of the qx+r
  maps are rational with poles at the 2^n-th roots of unity, and their
  residue data at a fixed root other than 1 scale by (q+1)/4 per iterate,
  fixed for q = 3.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-10-07T19:24:25Z
---

# Chamberland (2015): Averaging Structure in the 3x+1 Problem

[[_index|..]]

[[chamberland_2015_averaging_structure/chamberland_2015_averaging_structure.pdf|chamberland_2015_averaging_structure.pdf]]: ...

***

## Source

[[chamberland_2015_averaging_structure/chamberland_2015_averaging_structure.pdf|chamberland_2015_averaging_structure.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[chamberland_2015_averaging_structure.pdf](chamberland_2015_averaging_structure.pdf):
133,022 bytes. The file is the author's 2014 manuscript from his own site, not
the journal edition, and prints no notice; no publisher page applies, and the
term is unstated.

## Digest and reading status

Marc Chamberland, *Averaging Structure in the 3x+1 Problem*, J. Number
Theory 148 (2015) 384-397 (author's version; 14 pp.). Studies the
generating functions f_{n,q,r}(x) = sum_{k >= 1} T_{q,r}^{(n)}(k) x^k
of the n-th iterates of the maps T_{q,r}(n) = n/2 for n even and
(qn + r)/2 for n odd, q and r odd, with T = T_{3,1}. They are rational
functions P_{n,q,r}(x)/(1 - x^{2^n})^2 (Theorem 2.2) with
f_{n,q,r}(x) = f_{n,q,-r}(1/x) (Theorem 2.3), and their partial
fractions at the 2^n-th roots of unity s carry residue data
A_{n,q,r}(s) and B_{n,q,r}(s), normalized sums over j = 1, ..., 2^n of
T_{q,r}^{(n)}(j) s^j, q^{O(j)} j s^j and q^{O(j)} s^j, where O(j)
counts the odd terms among j, T(j), ..., T^{(n-1)}(j) (Theorem 3.1);
Theorem 3.2 (for odd q > r > 0) generalizes Berg and Meinardus's
formula linking f_n to f_{n+1}. The averaging structure of the title is
Theorem 4.1: at a fixed 2^N-th root of unity s, B_{n+1,q,r}(s) =
((q+1)/4) B_{n,q,r}(s) for all n >= N, and likewise for A_{n,q,r}(s)
when s != 1, so for q = 3 the data at s != 1 stay fixed in n while
A_{n,3,r}(1) = -rn/4, and for q >= 5 they grow geometrically when
nonzero; Theorem 4.2 recovers T_{q,r}^{(n)}(m) from them. The paper then
argues heuristically, through Montel's theorem, that for q = 3 every
T-orbit eventually enters a cycle, and illustrates the theorems on the
x+1 map.
Hook prospective -- consumed nowhere: no corpus page runs this
generating-function machinery, and the corpus's stochastic heuristics
enter through the falsifier discipline grounded on the
kontorovich_lagarias_2009 card instead. Vocabulary caution:
"Chamberland" in corpus prose means the entire extension f_C of the
shortcut map (the smooth-flow claims L171/L177/L178), sourced from
[[chamberland_1996_continuous_extension_real_line/_index|Chamberland's
1996 continuous-extension paper]], a different source.

Read status: unread — no theory claim or research note consumes this paper's generating-function machinery, and no consumed statement has been read against the text. The smooth-flow claims' Chamberland dependency is the distinct 1996 extension paper linked above. This card is a bibliographic summary; a use of its averaging theorems must discharge its own source-reading obligation.

Correction (2026-10-07): the desc and digest formerly described the paper as
treating weighted averages over 3x+1 orbits and the structure behind a
contracts-on-average heuristic; the print's averaging is the root-of-unity
residue data of Theorems 3.1 and 4.1 and its heuristic is the Montel
normal-family argument, so a page citing this card for an orbit-contraction
heuristic should re-read it.
