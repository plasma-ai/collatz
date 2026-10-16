---
name: badea_1993_theorem_irrationality_infinite_series_applications
title: "Badea (1993): A theorem on irrationality of infinite series and applications"
desc: |
  Extends an earlier irrationality criterion for series of positive rationals
  and applies it to reciprocal sums of second-order recurrence sequences along
  sparse indices. Context for the irrationality of lacunary series values in
  the corpus's Mahler line (L699).
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Badea (1993): A theorem on irrationality of infinite series and applications

[[_index|..]]

[[badea_1993_theorem_irrationality_infinite_series_applications/badea_1993_theorem_irrationality_infinite_series_applications.pdf|badea_1993_theorem_irrationality_infinite_series_applications.pdf]]: ...

***

Badea, C., A theorem on irrationality of infinite series and applications. Acta
Arith. 63 (1993), no. 4, 313--323. DOI: 10.4064/aa-63-4-313-323.

The paper generalizes the author's 1987 criterion (Theorem A: a_{n+1} >
(b_{n+1}/b_n)a_n^2 - (b_{n+1}/b_n)a_n + 1 forces sum b_n/a_n irrational), first
showing that criterion is in a sense best possible via the sequence w_1 = 1 + t
b_1, w_{n+1} = 1 + t b_{n+1} w_1...w_n, for which sum b_n/w_n = 1/t is rational
with equality in (1.1). Theorem 2.1 is the general result: for blocked products
S_k(N) and remainders R_k(N) attached to an increasing sequence N = n(k), at
least one of three situations holds, one of them being irrationality of sum
b_n/a_n, so that inequalities among the blocked terms decide (ir)rationality.
Applications in Section 3 treat the sequences x_0 = 0, x_1 = 1, x_{n+2} = a
x_{n+1} + b x_n and y_n = x_{n-1} + x_{n+1} (which give the Fibonacci and Lucas
numbers when a = b = 1), using the identities of Lemma 3.1: Corollary 3.2 shows
sum 1/x_{n(k)} is irrational whenever n(k+1) >= 2n(k) - 1 for large k, and
Corollary 3.4 shows sum 1/y_{n(k)} is irrational whenever n(k+1) >= 2n(k).
Taking a = b = 1 and n(k) = 2^k + 1 or n(k) = 2^k recovers the irrationality of
sum 1/F_{2^n + 1} and sum 1/L_{2^n}, the two series of the Erdős-Graham Problem
A, which the author's 1987 paper had already settled; Corollary 3.2 also
answers their Problem B affirmatively for the ratio constant c >= 2;
Section 3.2 further improves a 1911 result of Sierpinski on alternating
series.

Source: <https://matwbn.icm.edu.pl/ksiazki/aa/aa63/aa6342.pdf>. The file's text
layer carries no copyright or license line; the journal's record offers the PDF
under the download link "Pobierz zgodnie z CC-BY", rendered "Free download under
CC-BY license" on the English site, and names no version or URL for it
(https://www.impan.pl/get/doi/10.4064/aa-63-4-313-323, read 2026-10-02): the
Creative Commons Attribution license, with no version stated.

**Results.**

- Theorem 2.1: For convergent sum b_n/a_n, at least one of three situations
  holds, including irrationality of the series, relating (ir)rationality to
  inequalities among the blocked quantities S_k(N) and R_k(N).
- Corollary 3.2: If n(k+1) >= 2n(k) - 1 for all large k, then sum_{k>=1}
  1/x_{n(k)} is irrational; with a = b = 1 and n(k) = 2^k + 1 this gives
  irrationality of sum 1/F_{2^k + 1}.
- Corollary 3.4: If n(k+1) >= 2n(k) for all large k, then sum_{k>=1} 1/y_{n(k)}
  is irrational, covering the Lucas series sum 1/L_{2^k}.
- Lemma 3.1: For x_{n+2} = a x_{n+1} + b x_n one has x_{2n+1} = x_{n+1}^2 + b
  x_n^2 and x_{n+1}x_{n-1} - x_n^2 = -(-b)^{n-1}, proved by a matrix argument.

## Bears on

**Bears on.** Context, not a consumed result. The corpus's Mahler line proves
irrationality for values of lacunary series:
[[../wiki/theory/g1_tower/L699_mahler_genre_no_escape_strip/_index|L699]]
shows that every nonrational integer solution of H(x) = P(x) + c H(x^s),
s >= 2, has an irrational 2-adic value at q = (2/3)^D, and
[[badea_1987_irrationality_certain_infinite_series/_index|Badea (1987)]],
whose criterion this paper extends, is carded as context for the library's
Mahler-value reading. Theorem 2.1 here decides the irrationality of a
convergent series sum b_n/a_n from inequalities among blocked products of its
terms, and Corollaries 3.2 and 3.4 apply it to reciprocal sums of second-order
recurrences along index sequences that at least roughly double, such as
sum 1/F_{2^k + 1}. These are growth criteria for real series: they conclude
irrationality of a real sum whose denominators grow fast enough, they do not
reach 2-adic values such as L699's, and no series built from a Collatz orbit
is shown to meet them. No lead or claim consumes the paper.
