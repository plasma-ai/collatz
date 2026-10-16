---
name: filaseta_2001_coverings_integers_schinzel_irreducibility
title: "Filaseta (2001): On coverings of the integers associated with an irreducibility theorem of A. Schinzel"
desc: |
  Relates uniform reducibility of the polynomials f(x)x^n + d to odd
  coverings and constructs a covering by odd moduli, each with at least two
  distinct prime factors and used at most three times. A possible technique
  for the congruence-cover design of L568's non-lift route and context for
  the odd-modulus covering relaxation on L527.
tags: []
sources: []
license: unstated
created: 2026-09-05T23:37:39Z
updated: 2026-10-08T16:10:33Z
---

# Filaseta (2001): On coverings of the integers associated with an irreducibility theorem of A. Schinzel

[[_index|..]]

[[filaseta_2001_coverings_integers_schinzel_irreducibility/open_problem_1|open_problem_1]]: Asks for finite distinct-modulus coverings with arbitrarily large minimum
modulus.

[[filaseta_2001_coverings_integers_schinzel_irreducibility/open_problem_2|open_problem_2]]: Asks whether finitely many congruences with distinct odd moduli greater
than one can cover every integer.

[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_1|theorem_1]]: Constructs a positive-coefficient polynomial whose lacunary shifts plus d
are reducible for every nonnegative exponent when four divides d.

[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_2|theorem_2]]: Shows that a nontrivial polynomial reducibility construction for odd d
would force an odd covering of the integers.

[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_3|theorem_3]]: Gives conditions on a covering, built from the classes 2^(j-1) mod 2^j and
further classes with distinct moduli, under which some positive-coefficient
f makes f(x)x^n+d reducible for every nonnegative n.

[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_4|theorem_4]]: Constructs a covering by odd composite moduli while allowing each modulus
to occur at most three times.

***

Michael Filaseta, *On coverings of the integers associated with an
irreducibility theorem of A. Schinzel*, in *Number Theory for the Millennium,
II* (Urbana, Illinois, 2000), A K Peters, Natick, Massachusetts (2002),
1--24.

The copy read for this card is a 24-page author manuscript dated 22 May 2001.
Filaseta's
[official publication list](https://people.math.sc.edu/filaseta/paperindex.html)
supplies the proceedings citation above, and the author's seminar list records a
talk with this title at the Millennial Conference on Number Theory on 23 April
2000. The result pages use the author manuscript and cite its printed page
numbers, which run one behind the PDF's physical pages (the title page is
unnumbered), giving the PDF page beside them; a published proceedings PDF
was not compared. The manuscript prints no copyright or license line, and the author's publication list that provides
it states no terms (https://people.math.sc.edu/filaseta/paperindex.html, read
2026-10-02); the term is unstated.

The introduction records two covering questions. Open Problem 1 is the
arbitrarily-large minimum-modulus question, and Open Problem 2 the distinct
odd-cover question. They are historical source statements, not evidence that
either question retained its 2001 status.

The polynomial part fixes a positive integer $d$ and asks for
$f\in\mathbb Z[x]$ with $f(1)\neq-d$ such that $f(x)x^n+d$ is reducible over
$\mathbb Q$ for every $n\geq0$.
[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_1|Theorem 1]]
constructs such behavior with positive coefficients whenever $4\mid d$.
[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_2|Theorem 2]]
shows that for odd $d$, a nontrivial example would imply an odd covering.
[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_3|Theorem 3]]
is the bridge: it lists conditions on a covering, combining the classes
$2^{j-1}\bmod 2^j$ with further classes of distinct moduli, under which a
suitable positive-coefficient $f$ exists, and Theorem 1 follows by applying it
to a system built from Theorem 4.

The preliminary
[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_4|Theorem 4]]
constructs a covering whose moduli are odd, greater than one, and have at
least two distinct prime factors, while allowing any given modulus to occur
up to three times. The repetition allowance is essential: the theorem does
not produce the distinct-modulus cover asked for in Open Problem 2.

## Compiled scope

The introduction and statements on printed pp. 1--4, Theorem 3 on printed
pp. 9--10 and Theorem 4 on printed p. 12 were read clause by clause against
the manuscript's page images. The six selected statements below are restated
from the author manuscript read. Open Problem 3 (p. 4) is not recorded
separately, nor are Lemmas 1--12, which serve the proofs. The proofs and the manuscript-to-proceedings text were
not independently checked.

## Results and questions

- [[filaseta_2001_coverings_integers_schinzel_irreducibility/open_problem_1|Open Problem 1]]
- [[filaseta_2001_coverings_integers_schinzel_irreducibility/open_problem_2|Open Problem 2]]
- [[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_1|Theorem 1]]
- [[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_2|Theorem 2]]
- [[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_3|Theorem 3]]
- [[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_4|Theorem 4]]

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|The non-lift congruence-cover route on L568]]
licenses anchors by residue classes modulo a certified divisor $m$ of the
period, chosen so that the classes cover $\mathbb Z/m$, and poses a
rung-uniform cover theorem with moduli drawn from certified orders and a
bounded design size. Its recorded designs use one small modulus ($m\le9$
through the recorded rungs), where covering $\mathbb Z/m$ needs no
covering-system theory. Constructions like
[[filaseta_2001_coverings_integers_schinzel_irreducibility/theorem_4|Theorem 4]],
a covering by odd moduli each used at most three times, would enter only if a
ladder-uniform design had to combine several moduli under restrictions on
which moduli occur, and Theorem 4's own covering uses 6928899 congruences
(p. 19), far from a bounded design. The
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/odd_frame_periodic_relaxation/_index|odd-frame relaxation lead on L527]]
carries, as a received object, a relaxation of covering systems at odd
moduli; Theorem 4 is an actual covering at odd moduli with repetition
allowed, and
[[filaseta_2001_coverings_integers_schinzel_irreducibility/open_problem_2|Open Problem 2]]
is the distinct-moduli question it relaxes. The manuscript says nothing about
Collatz orbits, anchors or frames, and no lead or claim consumes it.
