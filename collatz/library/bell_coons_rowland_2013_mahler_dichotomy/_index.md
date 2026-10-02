---
name: library/bell_coons_rowland_2013_mahler_dichotomy
desc: |
  D-finite Mahler functions are rational; function transcendence needs a value bridge.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# library/bell_coons_rowland_2013_mahler_dichotomy

[[library/_index|..]]

[[library/bell_coons_rowland_2013_mahler_dichotomy/bell_coons_rowland_2013_mahler_dichotomy.pdf|bell_coons_rowland_2013_mahler_dichotomy.pdf]]: ...

[[library/bell_coons_rowland_2013_mahler_dichotomy/theorem_1|theorem_1]]: The simultaneous differential and Mahler conditions imply rationality.

***

Jason P. Bell, Michael Coons, and Eric Rowland, *The rational-transcendental
dichotomy of Mahler functions*, Journal of Integer Sequences **16** (2013),
Article 13.2.10. [Journal article](https://cs.uwaterloo.ca/journals/JIS/VOL16/Bell/bell2.html).
The Theorem 1 extraction uses [arXiv:1210.2070v2](https://arxiv.org/abs/1210.2070v2),
16 October 2012, [PDF](https://arxiv.org/pdf/1210.2070v2).
The Corollary 8 reading below uses the
[published journal PDF](https://cs.uwaterloo.ca/journals/JIS/VOL16/Bell/bell2.pdf),
11 pages, whose printed page numbers are its PDF page numbers. A DOI is not
asserted. No explicit redistribution license was established. Held as
[bell_coons_rowland_2013_mahler_dichotomy.pdf](bell_coons_rowland_2013_mahler_dichotomy.pdf):
162,623 bytes, SHA-256
`30f18ea08b996f607243206d29497ba98d4d9522eed392a098f122af10ca56cb`. The journal
file prints no notice; the journal's home page states "Authors retain the
copyright of their submitted papers." and grants no reuse
(https://cs.uwaterloo.ca/journals/JIS/, read 2026-10-02). The arXiv v2 file (10
pages) and the [author-hosted
preprint](https://ericrowland.github.io/papers/The_rational--transcendental_dichotomy_of_Mahler_functions.pdf)
(10 pages, paginated differently from the journal) are earlier forms of the same
paper; neither is held.

Read status: **claims checked** for the Mahler definition (equation (2)),
D-finiteness, and Theorem 1 on manuscript pp. 2–3, and for Corollary 8 of the
published journal PDF (p. 8): a k-Mahler formal power series over C that is
algebraic is rational, with the definition (p. 3) allowing polynomial
coefficients a_0, ..., a_d subject only to a_0 a_d nonzero; the sentence
introducing it attributes the result to Nishioka, LNM 1631, Theorem 5.1.7.
Proofs not verified. This corollary is the rational/transcendental bridge
consumed by [[theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]]'s
prior-art note.
The [[library/bell_coons_rowland_2013_mahler_dichotomy/theorem_1|Theorem 1 page]]
records the D-finite rationality statement, attributed by the paper to Bézivin.
The natural-boundary theorem is contextual reading, not a separately extracted
analytic theorem. Nishioka's Theorem 5.1.7 is carded unread at
[[library/nishioka_1996_lnm1631/theorem_5_1_7|Theorem 5.1.7]]; its statement
is recorded there only through this card and Adamczewski–Bell–Smertnig's.

The practical mechanism is to reduce a function-transcendence question to a
rationality question inside the Mahler class. Algebraic power series are
D-finite, so the stated theorem rules out an algebraic but nonrational Mahler
series. An exact differential equation and an exact Mahler equation would
likewise force rationality. This can constrain a proposed generating-function
approach before a special value is considered.

The conclusion concerns a formal series over the complex numbers and
rationality in the variable. A transcendental function can still have algebraic
values. Consequently an application to an arithmetic seed requires an
appropriate value theorem, such as the regular-point system theorem in
[[library/adamczewski_faverjon_2023_nishioka/_index|Adamczewski–Faverjon]], plus
an identification of the seed with that value. Natural-boundary intuition alone
provides neither identification nor a p-adic transcendence theorem.
