---
name: fatou_1906_series_trigonometriques
title: "Fatou (1906): Séries trigonométriques et séries de Taylor"
desc: |
  Fatou (1906): the Acta Mathematica memoir whose pages 368-371 show that a
  power series with integer coefficients representing a rational function has
  a denominator with constant term 1, the normalization L172 cites.
tags: []
sources: []
license: unstated
created: 2026-09-09T15:23:06Z
updated: 2026-10-13T05:32:04Z
---

# Fatou (1906): Séries trigonométriques et séries de Taylor

[[_index|..]]

[[fatou_1906_series_trigonometriques/integer_coefficients_lemma|integer_coefficients_lemma]]: Fatou's unnumbered argument of pages 369-370: a rational fraction A/B in
lowest terms with integer coefficients that expands in a power series with
integer coefficients has, up to a constant factor, B = 1 + beta z + ... +
lambda z^q with integer beta, ..., lambda.

***

## Source and access

Pierre Fatou, *Séries trigonométriques et séries de Taylor*, Acta
Mathematica **30** (1906), 335–400. DOI
[10.1007/BF02418579](https://doi.org/10.1007/BF02418579) (Crossref). The
inspected copy is the Project Euclid scan of the article, reached from
the
[article page](https://projecteuclid.org/journals/acta-mathematica/volume-30/issue-none/S%C3%A9ries-trigonom%C3%A9triques-et-s%C3%A9ries-de-Taylor/10.1007/BF02418579.full)
through its download link
(`https://projecteuclid.org/journalArticle/Download?urlid=10.1007%2FBF02418579`).
The copy's retrieval date was not recorded. The copy read was
`fatou_1906_series_trigonometriques.pdf`
(2,801,936 bytes). It has 66 pages, the printed pages 335–400 with no cover
sheet (printed page n is PDF page n − 334). Page 335 carries the imprint "Acta
mathematica. 30. Imprimé le 23 novembre 1906" and page 369 "Imprimé le 4
décembre 1906". The OCR text layer is unreliable for formulas and accents, so
the passage below was read on the page images. The pages carry no usage notice
and no license is inferred. The Crossref record carries no license field, and
the publisher's page could not be read on 2026-10-02 (DOI 10.1007/BF02418579);
the term is unstated. Springer's copy of the same DOI was not reachable by
the fetch used here.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Fatou's memoir studies trigonometric series and Taylor series by means
of the then-new theory of measure and of the generalized definite
integral, as its introduction (page 335) announces; only the passage on
pages 368–371 was read for this card. There, after Eisenstein's theorem
in Hermite's form (a Taylor series with rational coefficients
representing a branch of an algebraic function can be given integer
coefficients, except the first, by scaling the variable), Fatou states
in italics that a Taylor series with integer coefficients can represent
an algebraic function only if its radius of convergence is smaller than
one, unless it equals a rational fraction all of whose poles are roots of
unity (page 368), and shows that such a series of radius one
representing an algebraic function is a rational fraction, by clearing
the algebraic equation's leading coefficient to reach a series bounded
in the unit disc, whose integer coefficients must tend to zero and so
vanish from some rank on (pages 368–369). He then determines all
rational fractions A(z)/B(z) expandable in a power series with integer
coefficients and radius of convergence one (pages 369–371): with A and
B integer polynomials without common divisor, AA_1 + BB_1 = N ≠ 0 shows
that N/B, written ν/(α + βz + ⋯ + λz^q) with (α, β, …, λ, ν) coprime as
a set, also has an integer expansion (display (7)), and a congruence
argument shows that a prime dividing α would divide β, γ, …, λ as well;
hence α is a unit (printed "égal à l'unité", the sign not tracked), and
"B(z) est égal à un facteur constant près à:
1 + βz + γz² + … + λz^q où β, γ, …, λ sont des entiers" (page 370). Only
then does the radius hypothesis enter: λ = ±1, all zeros of B have
modulus one, and by Kronecker's theorem B is a product of cyclotomic
polynomials, so A/B has the form (8), P(z)/(1 − z^k)^h, and page 371
concludes that these are the only rational fractions with an integer
expansion of radius one. The page continues with series whose
coefficients take finitely many values and a footnote recalling Borel's
earlier result on integer-coefficient series.

The corpus consumes the normalization of page 370:
[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof|Step 1
of L172's proof of Lemma A]] cites "Fatou 1906" for the statement that a
power series with integer coefficients that is a rational function equals
P(z)/Q(z) with P, Q ∈ Z[z] coprime and Q(0) = 1, cited and not
re-derived, with Everest–van der Poorten–Shparlinski–Ward and van der
Poorten 1989 as modern references, and applies it to orbit generating
functions of positive radius of convergence;
[[../wiki/theory/g2_divergence/gf/L172_rational_genfun_periodicity/_index|L172's
claim page]] lists the citation as one of the two published inputs of
its otherwise self-contained proof and records that its Lean kernel route
does not consume it. The
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|prior_art_positioning
door]] and the
[[../wiki/research/g2_divergence/gf/rational_genfun_periodicity_l172/leads/lagarias_1990_cor21b/_index|lagarias_1990_cor21b
lead]] name the step, with the mod-2 companion-matrix pigeonhole, as the
front half of the argument whose novelty the door fences.

**Read status: claims checked.** The passage of pages 368–371 — the
italic proposition, the determination of the rational fractions with
integer expansions, the normalization sentence on page 370 and the
conclusion (8) — was read clause by clause on the page images; the short
printed argument was read but is not independently verified, and the
remaining pages of the memoir were not read. The statement L172 cites is
printed inside the radius-one determination and is not isolated as a
lemma; its congruence argument uses only the integrality of the expansion
and the coprimality of the coefficients, not the radius, but a consumer
that needs the general statement is reading the argument, not a printed
clause.

## Extracted result

- [[fatou_1906_series_trigonometriques/integer_coefficients_lemma|Fatou's normalization (pages 369–370): the denominator has constant term ±1]].
