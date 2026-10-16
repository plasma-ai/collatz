---
name: khintchine_1923_ein_satz_uber_kettenbruche_mit
title: "Khintchine (1923): Ein Satz über Kettenbrüche, mit arithmetischen Anwendungen"
desc: |
  Khintchine (1923): for almost every x the sum of the first n partial
  quotients is o(n^{1+ε}), applied to the discrepancy of the multiples kx
  (almost everywhere o(lg^{1+ε} n), and Ω(lg n)), to lattice points in dilated
  polygons, and to a question on measurable sets. Metric background for the
  continued fraction of log2 3 and for the discrepancy of {nα}.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T18:03:01Z
---

# Khintchine (1923): Ein Satz über Kettenbrüche, mit arithmetischen Anwendungen

[[_index|..]]

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/problem_p303|problem_p303]]: Khintchine's question whether, for a fixed Lebesgue measurable set E in
(0,1), the multiples kx visit E with asymptotic frequency mE for all x
outside a set of measure zero.

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_1|theorem_1]]: Khintchine's theorem that for every positive function φ(n) tending to 0
some irrational x fails the relation sum_{k<=n} ρ(kx) - n/2 = O(nφ(n)),
where ρ is the fractional part.

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_2|theorem_2]]: Khintchine's theorem that for every ε > 0 and every x outside a set of
measure zero, the sum of the fractional parts ρ(kx) over k <= n differs
from n/2 by o(lg^{1+ε} n).

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_3|theorem_3]]: Khintchine's theorem that for every x outside a set of measure zero the
absolute difference between the sum of ρ(kx) over k <= n and n/2 is
Ω(lg n), Ω being the negation of O.

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p289|theorem_p289]]: Khintchine's main theorem: for every ε > 0 and every x outside a set of
Lebesgue measure zero, the sum A_n(x) of the first n partial quotients of
the regular continued fraction of x is o(n^{1+ε}).

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p298|theorem_p298]]: Khintchine's theorem that for an interval δ in (0,1), every ε > 0 and
every x outside a set of measure zero, the number F(n, δ, x) of the points
ρ(x), ..., ρ(nx) lying in δ is δn + o(lg^{1+ε} n).

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p302|theorem_p302]]: Khintchine's theorem that for a closed polygon P dilated by t from a fixed
origin, for almost every direction α of the axes, the lattice-point count
of P_t differs from its area by O(lg^{1+ε} t) for every ε > 0.

[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p305|theorem_p305]]: Khintchine's theorem that a system E of infinitely many pairwise disjoint
intervals in (0,1) satisfies (6) and (7) for almost every x whenever its
tail sums R_n are O(1/n^ε) for some ε > 0, in particular when its lengths
are O(1/n^{1+ε}).

***

Khintchine, A., Ein Satz über Kettenbrüche, mit arithmetischen Anwendungen.
Math. Z. 18 (1923), 289--306.

This German-language paper (a Göttingen digitization; the first page is the
library's cover sheet, and the article runs pp. 289--306) proves in § 1 its
main theorem: for every $\varepsilon>0$ and every $x$ outside a set of
Lebesgue measure zero, the sum $A_n(x)$ of the first $n$ partial quotients of
the regular continued fraction of $x$ is $o(n^{1+\varepsilon})$ (p. 289), a
complement to a theorem of F. Bernstein. § 2 applies it to Sierpiński's
theorem $\sum_{k\le n}\rho(kx)-\frac n2=o(n)$, $\rho$ the fractional part:
no faster rate $O(n\varphi(n))$ with $\varphi\to0$ holds for every
irrational $x$ (Satz 1, pp. 291--292), but for every $\varepsilon>0$ and
almost every $x$ the difference is $o(\lg^{1+\varepsilon}n)$ (Satz 2,
p. 293), and almost everywhere it is $\Omega(\lg n)$, $\Omega$ the negation
of $O$ (Satz 3, p. 296). § 3 proves the same almost-everywhere bound
$F(n,\delta,x)-\delta n=o(\lg^{1+\varepsilon}n)$ for the number
$F(n,\delta,x)$ of $\rho(kx)$, $k\le n$, in an interval $\delta\subseteq(0,1)$
(p. 298), contrasting it with Hardy and Littlewood's almost-everywhere bounds
$O(\sqrt{n\lg n})$ and $\Omega(\sqrt n)$ for the sequence $\rho(a^kx)$. § 4
applies §§ 2--3 to lattice points: for a closed polygon $P$ dilated by $t$,
for almost every direction of the axes the lattice-point count minus the area
is $O(\lg^{1+\varepsilon}t)$ for every $\varepsilon>0$ (p. 302).

§ 5, "Ein neues Problem" (pp. 303--306), notes that for a Jordan measurable
$E\subseteq(0,1)$ with periodic characteristic function $g$, every irrational
$x$ satisfies (6) $\sum_{k\le n}g(kx)-n\,mE=o(n)$, equivalently (7) the
averages tend to $mE$, while for Lebesgue measurable $E$ this fails in
general for some irrational $x$; Khintchine asks whether (6) and (7) then hold
for all $x$ outside a set of measure zero (p. 304). He reduces the question to
countable unions of pairwise disjoint intervals, says this case still seems
difficult, and proves with a measure lemma (Hilfssatz, p. 304) and the
result of § 3 that such a union is regular, that is satisfies (6) and (7)
almost everywhere, whenever its tail sums of lengths are $O(n^{-\varepsilon})$
for some $\varepsilon>0$ (Satz, p. 305).

Source: <https://gdz.sub.uni-goettingen.de/id/PPN266833020_0018>. The
digitization's first page is the digitizer's terms sheet, which prints "The
Goettingen State and University Library provides access to digitized documents
strictly for noncommercial educational, research and private purposes ... Some
of our collections are protected by copyright. Publication and/or broadcast in
any form (including electronic) requires prior written permission from the
Goettingen State- and University Library.", not the publisher's line, every
other right reserved.

Read status: claims checked for the theorems listed below, the Hilfssätze of
pp. 300--301 and p. 304 and the question of § 5, read clause by clause on
the page images of the print; the proofs were followed for structure. Nothing
here is independently reviewed.

**Results.**

- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p289|Satz]]
  (§ 1, p. 289): for every $\varepsilon>0$, $A_n(x)=o(n^{1+\varepsilon})$ for
  almost all $x$.
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_1|Satz 1]]
  (pp. 291--292): for every positive $\varphi(n)\to0$ some irrational $x$
  fails $\sum_{k\le n}\rho(kx)-\frac n2=O(n\varphi(n))$.
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_2|Satz 2]]
  (p. 293): for every $\varepsilon>0$ and almost all $x$,
  $\sum_{k\le n}\rho(kx)-\frac n2=o(\lg^{1+\varepsilon}n)$.
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_3|Satz 3]]
  (p. 296): for almost all $x$,
  $\bigl|\sum_{k\le n}\rho(kx)-\frac n2\bigr|=\Omega(\lg n)$.
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p298|Satz]]
  (§ 3, p. 298): for every $\varepsilon>0$ and almost all $x$,
  $F(n,\delta,x)-\delta n=o(\lg^{1+\varepsilon}n)$.
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p302|Satz]]
  (§ 4, p. 302), with its Hilfssatz (pp. 300--301): lattice points in dilated
  polygons for almost every direction of the axes.
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/problem_p303|Problem]]
  (§ 5, pp. 303--304): for a Lebesgue measurable $E$, do (6) and (7) hold for
  almost all $x$?
- [[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p305|Satz]]
  (§ 5, p. 305), with its Hilfssatz (p. 304): a disjoint union of intervals
  with $R_n=O(n^{-\varepsilon})$ for some $\varepsilon>0$ is regular.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only. The main
[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p289|Satz of § 1]]
bounds the growth of the partial quotients of almost every $x$ from above,
$A_n(x)=o(n^{1+\varepsilon})$: metric background for the continued fraction
of log2 3, on which
[[../wiki/research/g2_divergence/z/cf_lock_partial_closing_theorem_l441/doors/r_a_canonical_availability/_index|the (R-a) rung-availability door of L441]]
asks for a recurring lower bound on the growth of the convergent
denominators. An almost-everywhere upper bound says nothing about the single
number log2 3, and nothing about how large its partial quotients must
recurringly be. The discrepancy theorems of §§ 2--3
([[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_2|Satz 2]] and
[[khintchine_1923_ein_satz_uber_kettenbruche_mit/theorem_p298|the Satz of § 3]],
error $o(\lg^{1+\varepsilon}n)$ for almost every $x$) sit beside the
bounded-remainder theorems of
[[kesten_1966_bounded_remainder/_index|Kesten (1966)]] and
[[dupain_sos_1980_one_sided_discrepancy_boundedness/_index|Dupain-Sós (1980)]],
which
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|the walled Kesten timetable door of L527]]
played against the deep-horn timetable; they price the discrepancy of
$\rho(kx)$ for almost every $x$, and no claim consumes them.
