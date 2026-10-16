---
name: basu_pollack_roy_2006_algorithms_real_algebraic_geometry
title: "Basu–Pollack–Roy (2006): Algorithms in real algebraic geometry"
desc: |
  Basu, Pollack and Roy's algorithms text, carded for Chapter 1 only: over an
  algebraically closed field the projection of a constructible set is
  constructible (Theorem 1.22), and every formula of the language of fields
  is equivalent to a quantifier-free one (Theorem 1.23). Context for the
  corpus's definability and polynomial-certificate questions.
tags: []
sources: []
license: reserved
created: 2026-09-06T00:03:55Z
updated: 2026-10-08T18:28:39Z
---

# Basu–Pollack–Roy (2006): Algorithms in real algebraic geometry

[[_index|..]]

[[basu_pollack_roy_2006_algorithms_real_algebraic_geometry/theorem_1_22|theorem_1_22]]: Basu, Pollack and Roy's projection theorem for constructible sets: over an
algebraically closed field C, the projection to C^k of a constructible set
in C^{k+1} defined by polynomials with coefficients in a subring D is a
constructible set defined by polynomials with coefficients in D.

[[basu_pollack_roy_2006_algorithms_real_algebraic_geometry/theorem_1_23|theorem_1_23]]: Basu, Pollack and Roy's quantifier elimination over an algebraically closed
field C: every formula of the language of fields with free variables
Y_1, ..., Y_l and coefficients in a subring D of C is C-equivalent to a
quantifier-free formula in the same variables with coefficients in D.

***

Saugata Basu, Richard Pollack, and Marie-Françoise Roy, *Algorithms in Real
Algebraic Geometry*, 2nd ed., Springer, 2006, Algorithms and Computation in
Mathematics 10, X+662 pages, DOI
[10.1007/3-540-33099-2](https://doi.org/10.1007/3-540-33099-2).

The copy read for this card is a 672-page scan including front matter, whose
title page displays the authors and title but no edition or year. Springer
metadata identifies the second edition and its X+662 book pages.  This
correspondence establishes a catalog match, not publisher-facsimile byte
identity. That scan prints a Springer title page but a blank copyright page
and no notice, so it may be the authors' posted version rather than the
publisher's facsimile; the publisher's book page states "© Springer-Verlag
Berlin Heidelberg 2006" and carries no open access statement
(https://link.springer.com/book/10.1007/3-540-33099-2), every other right
reserved.

The page numbers cited on this card and its result pages are those printed
in the copy read. That copy numbers its pages continuously from the title
page (Introduction p. 9, Chapter 1 p. 19), and its introduction points to an
errata list for the second edition (p. 17), so its pagination need not match
the Springer print.

Chapter 1 works over an algebraically closed field \(\mathrm C\) (p. 19),
and Section 1.2 fixes a subring \(D\) of \(\mathrm C\) with quotient field
\(K\) (p. 22); the field \(\mathbb C\) of complex numbers is the typical
example, not the standing hypothesis. Constructible sets are the smallest
family containing the algebraic sets and closed under complement, finite
union and finite intersection (p. 20).
[[basu_pollack_roy_2006_algorithms_real_algebraic_geometry/theorem_1_22|Theorem 1.22]]
(p. 33) states that a constructible set in \(\mathrm C^{k+1}\) defined by
polynomials with coefficients in \(D\) has a projection to
\(\mathrm C^k\) that is constructible and defined by polynomials with
coefficients in \(D\).
[[basu_pollack_roy_2006_algorithms_real_algebraic_geometry/theorem_1_23|Theorem 1.23]]
on the same page states quantifier elimination over the algebraically
closed field \(\mathrm C\): for a subring \(D\) of \(\mathrm C\), every
formula \(\Phi(Y_1,\ldots,Y_\ell)\) of the language of fields whose free
variables are \(\{Y_1,\ldots,Y_\ell\}\) and whose coefficients lie in
\(D\) is \(\mathrm C\)-equivalent to some quantifier-free formula
\(\Psi(Y_1,\ldots,Y_\ell)\) with coefficients in \(D\). The book
derives from it the Lefschetz principle (Theorem 1.26, p. 34).

Read status: claims checked for Theorems 1.22 and 1.23 and the definitions
of Section 1.1 they use, read clause by clause on the page images; the
induction proving Theorem 1.23 was followed, and the proof of Theorem 1.22
was read for structure only. Nothing here is independently reviewed. The
rest of the book was not read for this card.

**Results.**

- [[basu_pollack_roy_2006_algorithms_real_algebraic_geometry/theorem_1_22|Theorem 1.22]]
  (p. 33): the projection of a constructible set is constructible, with
  coefficients kept in \(D\).
- [[basu_pollack_roy_2006_algorithms_real_algebraic_geometry/theorem_1_23|Theorem 1.23]]
  (p. 33): quantifier elimination over algebraically closed fields, with
  coefficients kept in \(D\).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** No corpus page consumes quantifier elimination; three lines sit
nearest to it.
[[../wiki/theory/models_computation/L274_per_r_buchi_definability/_index|L274]]
gets automaticity and decidability from definability: each per-r realized
register set is defined by one existential FO(N, +, V_2) formula.
[[../wiki/theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
rules out strictly T-monotone potentials that are eventually polynomial on
residue classes, arguing through polynomial inequalities
\(P_s(n)\ge P_{s'}(T(n))\) along progressions. The
[[../wiki/theory/wall/smooth_flow/_index|smooth-flow family]] studies
[[chamberland_1996_continuous_extension_real_line/_index|Chamberland's real extension]],
which involves \(\cos(\pi x)\) and so is not given by polynomials. A
decision procedure for first-order statements over a field is the kind of
tool that could check definability or polynomial-certificate questions
mechanically. The carded Theorems 1.22 and 1.23 are the algebraically closed
case only: they decide nothing over the reals, where orderings and sign
conditions live, and the real closed field material the book's title names
was not read for this card. The source is context and a possible technique,
not a consumed result.
