---
name: canales_chacon_vielhaber_2004_isometries_shift_commutators
title: "Canales Chacón–Vielhaber (2004): isometries and their shift commutators"
desc: |
  Canales Chacón–Vielhaber (2004), ECCC Report TR04-057, 24 pages,
  read at the series' address: isometries of the 2-adic integers as
  invertible transducers, tree complexity T(f,h) and the shift
  commutator C(f). Pages 1-2 and 15-17 claims checked: the Collatz
  parity map c of Definition 30 has T(c,h) >= h+1 while its
  commutator, a or 3a+2, is computed by five states (Theorem 34).
  The rest is listed by heading.
tags: []
sources: []
license: reserved
created: 2026-12-05T07:05:00Z
updated: 2026-12-05T07:53:16Z
---

# Canales Chacón–Vielhaber (2004): isometries and their shift commutators

[[_index|..]]

[[canales_chacon_vielhaber_2004_isometries_shift_commutators/definition_30|definition_30]]: Definition 30 of Canales Chacón–Vielhaber (2004), read on the page
image: the map a/2 for even a and (3a+1)/2 for odd a on the 2-adic
integers, and the map c that sends a to the sequence of parities
along its trajectory, called an isometry by citation of Lagarias
and Terras. With Proposition 31: the shift commutator of c is a
for even a and 3a+2 for odd a.

[[canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34|theorem_34]]: Theorem 34 of Canales Chacón–Vielhaber (2004), read on the page
image: for the parity map c of the shortcut Collatz map on the
2-adic integers, T(c,h) >= h+1, while its shift commutator has
T(C(c),h) <= 5, from a five-state transducer; part (iii) only
restates the two. The printed argument for (i) separates h
subtrees, not h+1; either bound is unbounded in h.

***

## Source and access

Mónica del Pilar Canales Chacón and Michael Vielhaber, *Structural and
Computational Complexity of Isometries and their Shift Commutators*,
Electronic Colloquium on Computational Complexity, Report TR04-057 (2004),
24 pages; ISSN 1433-8092. The series' page for the report
(https://eccc.weizmann.ac.il/report/2004/057/, read 2026-12-05) gives the
number TR04-057 with the date 16th May 2004, the title as above, the authors
as "Monica del Pilar Canales Chacon" and "Michael Johannes Vielhaber", the
line "Publication: 15th July 2004 17:45", the abstract, and the keywords "3N+1
conjecture, bit complexity, continued fraction expansion, isometry, shift
commutator, tree complexity".

The edition read for this card is the series' PDF of the report, at the
series' address https://eccc.weizmann.ac.il/report/2004/057/download/, where
it was read on 2026-12-05: 24 pages of A4, 274,614 bytes as served. Its first
page prints "Electronic Colloquium on Computational Complexity, Report No. 57
(2004)" beside the series' emblem, the title, the authors as "Mónica del
Pilar Canales Chacón" and "Michael Vielhaber" with "Instituto de Matemáticas,
Universidad Austral de Chile, Casilla 567, Valdivia, CHILE", the abstract,
the keywords, the footnote "Supported by Project FONDECYT 2001, No. 1010533
of CONICYT, Chile" and, at the foot, "ISSN 1433-8092". The pages print the
numbers 1 to 24, and the page numbers on this card are those. The fonts of
that PDF are bitmaps and it has no usable text layer, so every statement on
this card was read on images of its pages.

The first page prints no copyright line and names no license, and none was
seen on the other pages. The series' copyright
notice (https://eccc.weizmann.ac.il/static/colloquium/copyright_notice/, read
2026-12-05) says that the reports have the status of technical reports, that
authors permit the Colloquium to store their works in its digital library and
that "Except this, all rights are held by the authors, their institutions, or
their designees"; that "use of the ECCC reports for commercial purpose is
strictly forbidden"; and that "Access to ECCC reports is limited to
interactive viewing and/or printing for personal use." No open license is
named, and every other right is reserved: the term recorded is `reserved`.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

[[lagarias_2006_annotated_bibliography_2/_index|Lagarias's annotated bibliography for 2000–2009]]
lists the report as its item 23, with the same title, series and length. Its
annotation, which was not read against that print for this card, says that
Theorem 33 gives a five-state automaton for the shift commutator of the 3x+1
function and that Theorem 34 bounds the tree complexity of the parity map
$Q_\infty$ by a constant. The print's Theorem 34 bounds the commutator's tree
complexity by 5 and gives the parity map's a lower bound that grows with the
height ([[canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34|result page]]).

## Digest and reading status

The report studies the group $\mathbb P$ of isometries of $\{0,1\}^\infty$
for the 2-adic distance, seen at once as the maps computed by bijective
transducers, the isometries of formal power series over $\mathbb F_2$, the
isometries of $\mathbb Z_2$, the automorphisms of the rooted infinite binary
tree, and an infinite wreath product of $S_2$ (introduction, pp. 1–2). Its
subject is the shift commutator
$\mathbf C(f)=\sigma^{-1}\circ f^{-1}\circ\sigma\circ f$, with $\sigma$ the
one-sided shift, and two measures of an isometry: the tree complexity
$T(f,h)$ of Niederreiter and Vielhaber (1996), a structural measure in the
tree height $h$, and the bit complexity $B(f,n)$, the number of bit
operations for the first $n$ symbols. The digest below follows the print's
six sections. For Sections II, III, IV and VI and for Case Study II it gives
the headings, the label of each numbered item with its printed title or the
gist of its statement line, and what the introduction says of the section;
only the pages named under the read status were read clause by clause.

- **I. Introduction** (pp. 1–2). The five views of $\mathbb P$ and the plan.
  The announced results: $\mathbf C$ is a selfmap of $\mathbb P$; by a result
  of Christol, Kamae, Mendès France and Rauzy an isometry with
  $T(f,h)=O(1)$ is computed by a finite transducer, hence in $O(n)$ bit
  operations; going from $f$ to $\mathbf C(f)$ the tree complexity grows at
  most polynomially, $T(\mathbf C(f),h)\le T(f,h)^2-T(f,h)+2$, and
  $B(f,n)\le n\cdot B(\mathbf C(f),n)$; going back it can grow much faster,
  $T(f,h)=\Omega(\exp(\frac1{12}T(\mathbf C(f),h)))$ for the two examples of
  Section V. The page defines its order symbols: $y=\Omega(x)$ means that
  $y(t)/x(t)\to\infty$.
- **II. Five Isomorphic Groups** (pp. 2–8). Definitions 1–3: sequences over
  $A=\{0,1\}$, the 2-adic integer $a=a_1a_2a_3\ldots=\sum_i a_i2^{i-1}$ with
  its lowest digit first, the distance $d(a,b)=2^{-k}$ for sequences that
  first differ at index $k$, isometries, the group $\mathbb P$. Example 4
  (the identity, *plus1*, the odometer *inc*, *dec*). Definition 5
  (synchronous invertible binary transducers; an isometry is *finite* when a
  finite one computes it), Example 6, Definition 7 (the tree representation
  $\hat f$ of an isometry), Definition 8 (the wreath product), Examples 9 and
  10.
- **III. The Shift Commutator** (pp. 8–11). Definition 11 (the shift $\sigma$
  and its inverses $\sigma_\alpha^{-1}$), Definition 12 ($\mathbf C(f)$),
  Theorem 13 ($\mathbf C(f)$ is an isometry, and so is the map that
  $\mathbf C$ induces on tree representations), Example 14, Algorithm 15
  (transducers for $f^{-1}$, $g\circ f$ and $\mathbf C(f)$), Lemma 16,
  Theorem 17 (an isometry $f$ with $\mathbf C(f^{-1})$ finite maps ultimately
  periodic sequences onto ultimately periodic ones).
- **IV. Tree Complexity and Bit Complexity** (pp. 12–15). Definition 18
  ($T(f,h)$), Example 19, Theorem 20 (the theorem of Christol, Kamae, Mendès
  France and Rauzy, cited), Example 21, Theorem 22 (the polynomial bound; its
  display prints the middle term as $T(f)$), Corollary 23, Definition 24 (the
  classes $T$-FIN, $T$-LIN, $T$-POLY, $T$-EXP; $T$-FIN is bounded tree
  complexity), Proposition 25, Definition 26 ($B(f,n)$), Theorems 27 and 28,
  Corollary 29.
- **V. Two Complex Isometries with Simple Shift Commutators** (pp. 15–19).
  *Case Study I: Collatz' 3N+1 Conjecture* (pp. 15–18), read in full:
  [[canales_chacon_vielhaber_2004_isometries_shift_commutators/definition_30|Definition 30]]
  (the map $\mathcal C$ on $\mathbb Z_2$ and the isometry $\mathbf c$ of
  parities along its trajectories), Proposition 31
  ($[\sigma,\mathbf c]\,(a)=a$ for even $a$ and $3a+2$ for odd $a$),
  Definition 32 and Theorem 33 (a five-state transducer computes
  $[\sigma,\mathbf c]$),
  [[canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34|Theorem 34]]
  ($T(\mathbf c,h)\ge h+1$, $T(\mathbf C(\mathbf c),h)\le5$), and a Remark on
  the maps $(ma+n)/2$ for odd $m$, $n$. *Case Study II: Continued Fraction
  Expansions of Formal Power Series* (pp. 18–19): Definition 35, Example 36,
  Theorem 37 (headings only).
- **VI. Dynamical Aspects: Orbits and Ergodicity** (pp. 20–23). Lemma 38,
  Corollary 39, Theorem 40, Definition 41, Proposition 42, Example 43,
  Definition 44, Theorem 45, Corollary 46. By the introduction: the possible
  orbit lengths, that every isometry preserves measure and none is 2-mixing,
  and a characterization of the ergodic ones by their tree representation.
- **References** (pp. 23–24): nineteen items. Those the read pages cite are
  [7], [[lagarias_1985_generalizations/_index|Lagarias (1985)]], and [17],
  [[terras_1976_stopping_time_problem/_index|Terras (1976)]], for the
  extension of the map to $\mathbb Z_2$ and for the isometry property of
  $\mathbf c$; [19], a web page, for the verification of the conjecture up to
  $2^{54}$; [9] and [15] for automata; [5] and [11] for Theorem 20 and for
  tree complexity.

**Results.**

- [[canales_chacon_vielhaber_2004_isometries_shift_commutators/definition_30|Definition 30]]
  (p. 15): the Collatz function $\mathcal C$ on $\mathbb Z_2$ and the
  isometry $\mathbf c$.
- [[canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34|Theorem 34]]
  (p. 17): the tree complexities of $\mathbf c$ and of its shift commutator.

Read without a page of their own, and stated on the two pages above:
Proposition 31 (p. 15), Definition 32 with Theorem 33 (p. 16), and the Remark
that follows Theorem 34 (pp. 17–18).

**How the corpus states it.**
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/unexplored_leads_realization/_index|L527's unexplored-leads door]]
lists the report among its print killers for instrument design: Definition 30
and Theorem 34, on pages 15 and 17, distinguish the parity map, with
$T(\mathbf c,h)\ge h+1$, from its shift commutator, with
$T(\mathbf C(\mathbf c),h)\le5$; the five-state construction computes the
commutator and supplies no bounded-state model for the parity map. The print
agrees on every point: the two items are on those pages with those bounds,
the five states are those of Definition 32, and by the argument of
Theorem 34 (ii) a map computed by a transducer with $q$ states has at most
$q$ distinct subtrees at every height, so a map of unbounded tree complexity
has no finite transducer. One thing the print does not carry is the "+1" of
part (i): its printed argument separates $h$ subtrees, as the result page
shows. The door uses the bounds as a warning only, and nothing consumes them.

**Slips in the print.** Each was read on the page image.

- Page 12: Definition 18 sends the reader to "Definition 6" for the labelling
  of the nodes; the labelling is in Definition 7, and item 6 is an Example.
- Page 13: the display of Theorem 22 has $T(f)$ where the abstract and the
  introduction have $T(f,h)$.
- Page 17: part (iii) of Theorem 34 is printed with one closing parenthesis
  missing; the proof of part (i) opens with $k\in\mathbb N_0$ and uses a
  factorization that holds for $k\ge1$ (result page).

**Read status: claims checked** for the abstract and the introduction
(pp. 1–2) and for pages 15 to 17 (the end of Section IV, the opening of
Section V, Definition 30, Proposition 31, Definition 32, the Remark after it,
Theorem 33, Theorem 34 with its proof, and the Remark after it, which ends on
the first lines of p. 18), each read clause by clause on images of the pages
of the series' PDF, at the series' address on 2026-12-05.
Read as well, because the two result pages rest on them: Definitions 1 to 3
(pp. 2–3), Definition 7 (iii) (p. 6), Definitions 11 and 12 (p. 8),
Definition 18 (p. 12), and Theorem 22 with Definition 24 (p. 13). Everything
else is **unread**: the rest of pages 3 to 14 and pages 18 to 24 were looked
through on reduced page images for the headings and for the label and the
statement line of each numbered item, and no statement on them is checked.
Of the proofs, only the short ones of
Proposition 31 and Theorem 34 were followed, with the outcome the result
pages give; the proof of Theorem 33 was read once. Nothing here is
independently reviewed.

## Extracted results

- [[canales_chacon_vielhaber_2004_isometries_shift_commutators/definition_30|Definition 30, p. 15]].
- [[canales_chacon_vielhaber_2004_isometries_shift_commutators/theorem_34|Theorem 34, p. 17]].
