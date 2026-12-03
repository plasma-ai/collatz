---
name: vandehey_2016_differencing_methods_korobov_type_exponential_sums
title: 'Vandehey (2016): differencing methods for Korobov-type exponential sums'
desc: |
  arXiv preprint bounding the sums of e(a b^n/m) over n <= N by a variant of
  Weyl differencing, with every constant given by a recursion. Its Theorem 5.1
  is the estimate that the entropy route's routing theorem imports for powers
  of 2 modulo powers of 3. Theorem 5.1 checked against an HTML rendering of
  the arXiv version and against the page images of its PDF; proof not
  verified.
tags: []
sources:
- https://arxiv.org/abs/1606.07911
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T23:22:46Z
---

# Vandehey (2016): differencing methods for Korobov-type exponential sums

[[_index|..]]

[[vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|theorem_5_1]]: For m with prime factors in a finite set P, gcd(a, m) = 1 and every k >= 0
and N >= 1, the sum of e(a b^n/m) over n <= N is at most
(A_k m^(alpha_k) N^(gamma_k) + B_k m^(-alpha_k) N^(nu_k)) (1 + log m)^(2^-k),
alpha_k = 1/(2^(k+2) - 2), with gamma_k, nu_k, A_k, B_k given by explicit
recursions.

***

## Source and access

Joseph Vandehey, *Differencing methods for Korobov-type exponential sums*,
arXiv:1606.07911, version 1, submitted 25 June 2016, the only version on the
arXiv record (https://arxiv.org/abs/1606.07911, read 2026-12-02). The record
gives no journal reference. The text read is the HTML rendering of that
version at https://ar5iv.labs.arxiv.org/html/1606.07911 (read 2026-12-02). The
consumed statements were also read on pages 4, 9, 13 and 14 of the PDF of that
version, https://arxiv.org/pdf/1606.07911v1 (read 2026-12-02). The record's
license link was not followed. No file of this source is held.

## Digest

The paper bounds S = Σ_(n ≤ N) e(a b^n/m), where e(z) = e^(2πiz), b ≥ 2 and
gcd(a, m) = gcd(b, m) = 1, for moduli m whose prime factors lie in a fixed
finite set P. Korobov's classical bound is nontrivial for N above about
√m, and his bound for powers of one prime for N above about
exp((log m)^(2/3)). The paper's differencing lemma turns one bound of the
shape (A m^α N^γ + B m^(−α) N^ν)(1 + log m)^r into another with smaller α
(Proposition 4.1), and iterating it from the classical bound gives
[[vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|Theorem 5.1]],
with all constants explicit. Theorem 1.1 and Corollaries 1.2 and 1.3 are its
asymptotic forms.

## Read status

**Claims checked** for Theorem 5.1, the constant C_(P,α) of Lemma 4.2 and
the quantity M(P) of display (3): each was read clause by clause in the HTML
rendering. The rendering sets each formula as separate glyphs, so there the
stacked exponents were read from their order. Each was then read on the page
images of the PDF, Theorem 5.1 on pages 13 and 14, Lemma 4.2 on page 9 and
display (3) on page 4, where the exponents and recursions are as
[[vandehey_2016_differencing_methods_korobov_type_exponential_sums/theorem_5_1|the result page]]
states them. No proof was read. Theorem 2.4, Korobov's bound as the paper
quotes it, was not checked.
