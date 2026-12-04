---
name: waldmann_2010_polynomially_bounded_matrix_interpretations
title: "Waldmann (2010): Polynomially bounded matrix interpretations"
desc: |
  A criterion that exactly characterizes the matrix interpretations giving
  polynomially bounded derivational complexity, strictly containing upper
  triangular interpretations, expressible as a finite-domain and then a
  polynomial-size Boolean constraint system. Refereed (RTA 2010); Sections 4, 5 and 7 read for the stated use.
tags: []
sources: []
license: CC-BY-NC-ND-3.0
created: 2026-10-24T00:01:50Z
updated: 2026-10-29T05:22:16Z
---

# Waldmann (2010): Polynomially bounded matrix interpretations

[[_index|..]]

***

## Source and access

Johannes Waldmann, *Polynomially bounded matrix interpretations*, in
Proceedings of the 21st International Conference on Rewriting Techniques and
Applications (RTA 2010), Leibniz International Proceedings in Informatics
(LIPIcs) 6 (2010), 357–372, https://doi.org/10.4230/LIPIcs.RTA.2010.357. The
copy read is the publisher's PDF from the Dagstuhl Research Online Publication
Server, fetched from
https://drops.dagstuhl.de/storage/00lipics/lipics-vol006-rta2010/LIPIcs.RTA.2010.357/LIPIcs.RTA.2010.357.pdf
(16 pages) and held as
`waldmann_2010_polynomially_bounded_matrix_interpretations.pdf`. Its first
page names the "Creative Commons Non-Commercial No Derivatives License", and
the article's page on that server, read 2026-10-23, links the Creative Commons
Attribution-NonCommercial-NoDerivs 3.0 license.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Matrix interpretations prove termination and, through the growth of the
matrices, bound derivational complexity, the length of a longest derivation
as a function of the size of the initial term. The paper gives a criterion
that completely characterizes the matrix interpretations that are
polynomially bounded. It includes the method of upper triangular
interpretations as a special case, and the paper proves the inclusion
strict. The criterion is a finite-domain constraint system and translates to
a Boolean constraint system of size polynomial in the dimension; the paper
reports on an implementation.

Read status: Sections 4, 5 and 7 read. Theorem 7.1 (printed p.365)
is used only as a pointer to the polynomial ambiguity criterion, not as an
independently reconstructed premise. Its displayed condition omits that
the two states of each ambiguity pair must be distinct; the transcription
follows the print. The exact premise consumed by
[[../wiki/theory/models_computation/L10957_payer_polynomial_degree_transfer/_index|L10957's degree transfer]]
and [[../wiki/theory/models_computation/L10958_linear_natural_payer_obstruction/_index|L10958's additive path representation]]
is the original published statement in
[[weber_seidl_1991_degree_ambiguity/_index|Weber–Seidl, Theorems 3.1 and 4.2]].
The application of matrix interpretations to rewriting is background here;
no termination conclusion is imported into the Collatz argument.
