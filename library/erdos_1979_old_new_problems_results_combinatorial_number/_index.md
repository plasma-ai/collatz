---
name: erdos_1979_old_new_problems_results_combinatorial_number
title: "Erdős–Graham (1979): Old and new problems and results in combinatorial number theory: van der Waerden's theorem and related topics"
desc: |
  A survey chapter collecting problems and results around van der Waerden's
  theorem, arithmetic progressions and related combinatorial number theory.
  It reports the Erdős–Klarner–Rado theorem that sets closed under maps
  a_i x + b_i with sum 1/a_i < 1 have density zero: context for the
  affine-semigroup form of the 3x+1 problem.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T01:29:58Z
---

# Erdős–Graham (1979): Old and new problems and results in combinatorial number theory: van der Waerden's theorem and related topics

[[_index|..]]

[[erdos_1979_old_new_problems_results_combinatorial_number/conjecture_p331|conjecture_p331]]: Compares the original plane-coloring question with its monograph version
and records the missing restriction on the blue progression's step.

[[erdos_1979_old_new_problems_results_combinatorial_number/unit_step_qualification|unit_step_qualification]]: Uses van der Waerden's theorem and translation to force arbitrarily long
blue progressions when red distance-one pairs are forbidden.

***

P. Erdős and R. L. Graham, *Old and new problems and results in combinatorial
number theory: van der Waerden's theorem and related topics*, L'Enseignement
Mathématique (2) **25** (1979), no. 3–4, 325–344.

This is the van der Waerden chapter of the Erdos-Graham 'Monographie' problem
collection, published in advance in Enseignement Mathematique. The introduction
explains the format: mostly problems the authors worked on, references rather
than proofs, and a listing of the nine planned chapters (van der Waerden's
theorem, covering congruences, unit fractions, bases, completeness of sequences,
irrationality and transcendence, Diophantine problems, miscellaneous, and
remarks on Erdos's 1963 collection). Section 2 introduces W(n), the van der
Waerden function for two-colorings, notes that all known proofs give bounds not
even primitive recursive, and proceeds through the surrounding circle of
questions on arithmetic progressions in colorings and in dense sets. The
chapter is where many problems on arithmetic progressions, van der Waerden
and Szemeredi-type statements, monochromatic structures in partitions, and the
associated density and Ramsey-type questions were first stated or given their
current status, rather than a paper proving a single theorem. Statements about
what was known in this digest describe the paper's 1979 context. Because the
text is a problem list, the specific numbered results are references to other
papers rather than new theorems proved here.

Source: <https://users.renyi.hu/~p_erdos/1979-07.pdf>. The copy read for this
card is the 20-page PDF of 1,593,809 bytes; no notice is printed in it; the
e-periodica volume page for L'Enseignement Mathématique (2) 25 (1979),
identifier ens-001:1979:25, shows no rights statement and does not list the
article (read 2026-10-02), and e-periodica's terms page states that "The
rights usually lie with the publishers or the external rights holders" and
that the documents are "freely available for individuals to use for private,
non-commercial and educational purposes", naming no Creative Commons license
(https://www.e-periodica.ch/digbib/terms?lang=en, read 2026-10-02), every other
right reserved.

## Checked plane-coloring passage

The [[erdos_1979_old_new_problems_results_combinatorial_number/conjecture_p331|question on printed pp. 330–331]]
reappears on pp. 14–15 of the
[[erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|1980 monograph]].
Both passages leave the blue progression's step unspecified. The separate
[[erdos_1979_old_new_problems_results_combinatorial_number/unit_step_qualification|complete van der Waerden deduction]]
explains the necessary qualification in the modern unit-step problem.
The selected comparison does not certify all historical claims in this
chapter or reproduce the earlier coloring constructions.

## Two passages on printed p. 333 (PDF p. 9)

Read on the page image (130 dpi render); the chapter states no
proof for either, so the read status is claims checked for the two
questions. Both reappear word for word on printed p. 17 of the 1980
monograph.

The first is a question the chapter attributes to F. Cohen: "Determine or
estimate a function $h(d)$ so that if we split the integers into two
classes, at least one class contains for infinitely many $d$ an A.P. of
difference $d$ and length at least $h(d)$." The chapter records Erdős's
observation that $h(d)<cd$ is forced, the Petruska--Szemerédi
[Pe-Sz ($\infty$)] improvement to $h(d)<cd^{1/2}$, and Beck's [Bec (xx)]
very recent bound $h(d)<\frac{(1+o(1))\log d}{\log2}$; van der Waerden's
theorem gives $h(d)\to\infty$, and the authors say they have no usable
lower bound. The bibliography lists [Pe-Sz ($\infty$)] as unpublished and
leaves [Bec (xx)] blank.

The second is the question "Is it true that for any partition of the pairs
of positive integers into two classes, the sums $\sum_{x\in X}\frac1{\log x}$
are unbounded where $X$ ranges over all subsets which have all pairs
belonging to one class?"

## The non-averaging passage on printed p. 334 (PDF p. 10)

Read on the page image (130 dpi render); the chapter reports
bounds and proves nothing here, so the read status is claims checked for
the statements it makes. The passage reappears word for word on printed
p. 18 of the 1980 monograph.

The definition: "Denote by $F(n)$ the largest integer $r$ for which there
is a non-averaging sequence $1\le a_1<\ldots<a_r\le n$, i.e., no $a_i$ is
the arithmetic mean of other $a_j$'s." The chapter records the
Erdős--Straus [Er-Str (70)] bounds $\exp(c\sqrt{\log n})<F(n)<n^{2/3}$ and
Abbott's [Ab (75)] then new lower bound $F(n)>n^{1/10}$, which the authors
call unexpected, and asks for the correct exponent. The bibliography resolves
[Er-Str (70)] to Erdős and Straus, Nonaveraging sets II (Colloq. Math. Soc.
János Bolyai, 1970) and [Ab (75)] to Abbott's Aberdeen 1975 note, neither
held.

## Further passages

Each passage below was read on the page image of the printed page named.

- Printed pp. 326 and 331 (PDF pp. 2 and 7): the van der Waerden function
  $W(n)$, Berlekamp's bound $W(n+1)>n2^n$ for prime $n$, and the remark that
  $\lim W(n)^{1/n}=\infty$ seems likely.
- Printed p. 327 (PDF p. 3): whether $r_k(n)=o(n/(\log n)^t)$ for every $t$.
- Printed p. 327 (PDF p. 3): whether a set of positive integers whose
  reciprocal sum diverges must contain arbitrarily long A.P.'s, with Erdős's
  prize offer.
- Printed pp. 327--328 (PDF pp. 3--4): $\alpha_k$, the supremum of
  $\sum1/a$ over sets with no $k$-term A.P., Gerver's lower bound, and whether
  $\alpha_k/\log W(k)\to\infty$.
- Printed pp. 328--329 (PDF pp. 4--5): the density form of the Hales--Jewett
  theorem, true for $t=2$ by Sperner's theorem and wide open for $t\ge3$.
- Printed pp. 329--330 (PDF pp. 5--6): after Hindman's two- and seven-class
  partitions, whether every partition of the positive integers into finitely
  many classes has arbitrarily large finite sets whose pair sums $x_i+x_j$
  and pair products $x_ix_j$ of distinct elements lie in one class, called
  completely open.
- Printed p. 330 (PDF p. 6): the conjecture that for every partition of the
  plane into two classes some class contains congruent copies of all 3-point
  sets, except possibly one equilateral triangle.
- Printed p. 330 (PDF p. 6): Ramsey configurations, which include the vertex
  sets of bricks and must lie on a sphere, with the unofficial consensus, not
  backed by strong evidence, that they are just the subsets of bricks.
- Printed p. 331 (PDF p. 7): $f(n,k)$, forcing an $n$-term A.P. on which the
  first class outnumbers the second by more than $k$, and whether
  $\lim f(n,cn)^{1/n}$, $\lim f(n,\sqrt n)^{1/n}$ and even
  $\lim f(n,1)^{1/n}$ are finite.
- Printed p. 331 (PDF p. 7): given that every finite coloring of the plane
  has a class containing triangles of every area, whether the same holds for
  rectangles or parallelograms; it fails for rhombuses.
- Printed p. 332 (PDF p. 8): whether for every $\pm1$ function $g$ and every
  $c$ some $d$ and $m$ give $|\sum_{k\le m}g(kd)|>c$, growth $c\log n$ being
  the best hoped for.
- Printed p. 332 (PDF p. 8): the Cantor--Erdős--Schreiber--Straus function
  $h(d)$ bounding the sums of a $\pm1$ function along progressions of
  difference at most $d$, with no good lower bound known, and the same
  question for any infinite family of infinite sets $A_k$, which the authors
  expect to have an affirmative answer.
- Printed pp. 332--333 (PDF pp. 8--9): $f_r(n;s)$, with the guess
  $f_3(n;s)=o(n^2)$ for $s=o(\log n)$, false for $s>\varepsilon\log n$, and
  even $f_3(n;4)=o(n^2)$ unproved.
- Printed p. 333 (PDF p. 9): $H(n)$, forcing an $n$-term A.P. whose terms
  lie in one class or all in different classes, with $H(n)^{1/n}\to\infty$
  easy and $H(n)^{1/n}/n\to\infty$ perhaps much harder.
- Printed p. 333 (PDF p. 9): Abbott, Liu and Riddell's $g_k(n)$ and whether
  $r_3(n)/g_3(n)\to1$.
- Printed p. 334 (PDF p. 10): for every sequence with $b_1\ge5$ and
  $b_{i+1}\ge2b_i$, a set with consecutive gaps 2 or 3 whose sumset $A+A$
  misses every $b_i$, and whether the same can hold for $A+A+A$ or more
  summands, which is not known.
- Printed p. 336 (PDF p. 12): the limiting density, known to exist, of a
  largest subset of $\{1,\ldots,n\}$ containing no $x$, $2x$ and $3x$
  together, and the request to prove it irrational.
- Printed p. 336 (PDF p. 12): increasing unit-step lattice sequences, which
  in the plane can avoid 5-term but not 4-term A.P.'s and in $\mathbb{E}^5$
  can avoid 3-term ones, $\mathbb{E}^3$ and $\mathbb{E}^4$ being open.
- Printed p. 337 (PDF p. 13): Gerver and Ramsey's $S$-walks, and whether some
  infinite $S$-walk in $\mathbb{Z}^3$ with $S$ finite has no three collinear
  points.
- Printed p. 337 (PDF p. 13): whether every permutation of the positive
  integers contains a monotone 4-term A.P., called completely open,
  increasing 3-term A.P.'s being unavoidable and monotone 5-term ones
  avoidable.
- Printed pp. 337--338 (PDF pp. 13--14): monotone A.P.'s in permutations of
  all the integers, where less is known, and Odda's result that monotone
  7-term A.P.'s can be avoided in the singly-infinite case.
- Printed p. 338 (PDF p. 14): whether every ordering of the reals contains a
  monotone $k$-term A.P. for every $k$.
- Printed p. 338 (PDF p. 14): whether the positive integers split into two
  sets each of which can be permuted to avoid monotone 3-term A.P.'s, three
  sets being possible.
- Printed p. 339 (PDF p. 15): the chapter's report that Baumgartner proved
  Erdős's conjecture that the complement of a sequence of positive integers
  with all sums $a+a'$ distinct contains an infinite A.P.; J. E.
  Baumgartner, Partitioning vector spaces, J. Combin. Theory Ser. A 18
  (1975), states no Sidon theorem.
- Printed p. 339 (PDF p. 15): Erdős's question whether the complement of a
  set of reals with no 3-term A.P. must contain an infinite A.P., answered no
  by R. O. Davies under the continuum hypothesis and by Baumgartner without
  it.
- Printed p. 339 (PDF p. 15): whether the longest A.P. of primes below $x$
  has length $o(\log x)$, only $(1+o(1))\log x$ following from the prime
  number theorem.

**Results.**

- Section 2, W(n): Defines W(n) as the least N such that any 2-coloring of
  {1,...,N} contains a monochromatic n-term arithmetic progression, and records
  that all known proofs of van der Waerden's theorem give bounds that are not
  even primitive recursive.
- Chapter plan: Lists the nine chapters of the planned Erdos-Graham monograph,
  including covering congruences, unit fractions, bases, completeness of
  sequences, irrationality and transcendence, and Diophantine problems.
- Status update: Chapter IX of the monograph is announced as giving the current
  status of every problem in Erdos's 1963 collection 'Quelques problèmes de la
  théorie des nombres'.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context, not a consumed result, for the affine-semigroup form of
the 3x+1 problem. On printed pp. 338--339 (PDF pp. 14--15, read in a text
conversion of the copy named above; claims checked for the statements
reported) the chapter surveys work of Hoffman, Klarner and Rado on
$\langle R:A\rangle$, the smallest set containing $A$ and closed under a set
$R$ of linear operations on the nonnegative integers. For
$R=\{a_1x+b_1,\ldots,a_rx+b_r\}$ it reports the theorem of Erdős, Klarner and
Rado, cited to
[[klarner_1974_arithmetic_properties_certain_recursively_defined_sets/_index|Klarner and Rado (1974)]],
that $\langle R:A\rangle$ has density $0$ when $\sum_k1/a_k<1$; it calls the
case $\sum_k1/a_k=1$ not completely understood and says that it depends, for
example, on whether the maps $x\mapsto a_ix+b_i$ generate a free semigroup
under composition.
[[lagarias_2016_erdos_klarner_3x1_problem/_index|Lagarias (2016)]] traces
this line of work to the 3x+1 problem and restates the conjecture as an
orbit statement for the semigroup the inverse maps $2x$ and $(2x-1)/3$
generate;
[[applegate_lagarias_2006_semigroup/_index|Applegate and Lagarias (2006)]]
treat a multiplicative relaxation, the semigroup of positive rationals
generated by step ratios, and
[[misiurewicz_rodrigues_2005_real_3x1/_index|Misiurewicz and Rodrigues (2005)]]
the free semigroup of the two branch maps $x/2$ and $(3x+1)/2$ acting on the
positive reals. The density criterion does not reach the predecessor trees
behind
[[../wiki/research/g2_divergence/b1/bad_set_structure_l9/doors/density_zero_via_tree_bounds/_index|the density-zero door on L9]],
which needs uniform upper bounds on the predecessor trees of alien roots: the
inverse maps have reciprocal multipliers $1/2$ and $3/2$, summing to $2$, and
$(2x-1)/3$ is not an integer affine map. The passages on generalized A.P.'s
$[\alpha n+\beta]$ on printed pp. 334--335 (PDF pp. 10--11, read the same
way), Pollington's theorem that no sequence with $b_{k+1}/b_k\ge c>1$ hits
every generalized A.P. and the results of Beatty and Uspensky on partitions
of the positive integers into sequences $[\alpha n]$, are further context. No
lead or claim consumes the chapter.
