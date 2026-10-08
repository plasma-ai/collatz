---
name: adamczewski_bugeaud_2007_digit_complexity
title: "Adamczewski–Bugeaud (2007): algebraic digit complexity"
desc: |
  Subspace-theorem restrictions on actual Hensel digit sequences, distinct from Collatz parity words.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-08T03:40:38Z
---

# Adamczewski–Bugeaud (2007): algebraic digit complexity

[[_index|..]]

[[adamczewski_bugeaud_2007_digit_complexity/adamczewski_bugeaud_2007_digit_complexity.pdf|adamczewski_bugeaud_2007_digit_complexity.pdf]]: ...

[[adamczewski_bugeaud_2007_digit_complexity/theorem_1b|theorem_1b]]: Irrational algebraic p-adic numbers have superlinear block complexity in their actual Hensel digits.

***

Boris Adamczewski and Yann Bugeaud, *On the complexity of algebraic numbers
I. Expansions in integer bases*, Annals of Mathematics **165** (2007),
547–565. [DOI](https://doi.org/10.4007/annals.2007.165.547).
The version read is the [author-hosted published PDF](https://adamczewski.perso.math.cnrs.fr/ComplexityI.pdf),
with journal pagination, rather than arXiv:math/0511674v1. No explicit
redistribution license was established for this copy. Held as
[adamczewski_bugeaud_2007_digit_complexity.pdf](adamczewski_bugeaud_2007_digit_complexity.pdf):
374,668 bytes. No notice is printed; the journal's article page shows only the
footer "Copyright © 2026 Annals of Mathematics" and names no license
(https://annals.math.princeton.edu/2007/165-2/p04, read 2026-10-02).

**Read status: claims checked** for Theorem 1B, printed p. 561, and the
block-complexity definition in the introduction. Theorem 6's statement and
proof outline (printed p. 562) were consulted for the proof pointer, but its
combinatorial criterion, Condition (∗)_w, is not extracted here. No proof is
verified.

The main method turns repetitions in a digit sequence into unusually good
rational approximants and applies a form of the Subspace Theorem. Section 6
uses the p-adic form to constrain Hensel expansions. The extracted
[[adamczewski_bugeaud_2007_digit_complexity/theorem_1b|Theorem 1B]]
says that the number of distinct length-`n` digit blocks of an irrational
algebraic p-adic number grows faster than every constant multiple of `n`.
This is a structural obstruction to very simple actual digit expansions,
rather than an estimate on arbitrary formal encodings.

The distinction is especially important for Collatz applications. The
ordinary binary digits of an origin and the parity digits of its orbit are
different sequences, related through a nonlinear conjugacy. A series with
powers of three in its coefficients is not automatically the normalized
Hensel expansion required here. One must establish the connection to the
actual digits before importing the complexity conclusion. Moreover,
irrationality is a hypothesis: rational values, including integer origins,
are allowed by the theorem. Low complexity by itself therefore cannot
exclude rational origin. This card records a potential arithmetic tool and
its interface conditions, not a Collatz transcendence argument.
