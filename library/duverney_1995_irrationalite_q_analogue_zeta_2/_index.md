---
name: duverney_1995_irrationalite_q_analogue_zeta_2
title: "Duverney (1995): Irrationalité d'un q-analogue de ζ(2)"
desc: |
  Proves that the q-analog zeta(q;2), equal to (q-1)^2 times the sum of
  sigma(n) over q^n, is irrational for every integer q other than -1, 0 and
  1, through a linear independence lemma for the Euler product at 1/q. A
  member, at the real place and integer q, of the q-series irrationality
  genre the L527 Tschakaloff leads draw on; context, not consumed.
tags: []
sources: []
license: reserved
created: 2026-09-17T07:45:00Z
updated: 2026-10-16T00:44:01Z
---

# Duverney (1995): Irrationalité d'un q-analogue de ζ(2)

[[_index|..]]

[[duverney_1995_irrationalite_q_analogue_zeta_2/evidence/_index|evidence/]]: Retains the independent review and distinct grade of the complete Lemme
and Théorème reconstructions, and the earlier focused statement-fidelity record.

[[duverney_1995_irrationalite_q_analogue_zeta_2/lemme|lemme]]: Proves, in a complete, independently reviewed reconstruction, that for
the Euler product f of (1 - x^n) and any integer q other than -1, 0 and
1, the numbers 1, f(1/q) and (1/q) f'(1/q) are linearly independent over
the rationals; the tool behind the Théorème.

[[duverney_1995_irrationalite_q_analogue_zeta_2/theoreme|theoreme]]: Proves, in a complete, independently reviewed reconstruction, that the
q-analog
zeta(q;2), equal to (q-1)^2 times the sum of sigma(n) over q^n, is
irrational for every integer q other than -1, 0 and 1; at q = 2 this is
the sum of sigma(n) over 2^n.

***

D. Duverney, *Irrationalité d'un q-analogue de ζ(2)*, C. R. Acad. Sci. Paris
Sér. I Math. **321** (1995), no. 10, 1287--1289; Zbl 0843.11034 (reviewer
J. Hančl). "Note remise le 18 septembre 1995, acceptée après révision le 25
septembre 1995", presented by Jean-Pierre Serre.

The copy read for this card is the author's scan of the three printed pages
(running head "C. R. Acad. Sci. Paris, t. 321, Série I, p. 1287-1289, 1995"). It
has no text layer; every statement and formula below was read on the page
images. Provenance: fetched from
<https://danielduverney.fr/documents/theorie-des-nombres/qAnalogueZeta(2).pdf>
(listed at <https://danielduverney.fr/mathematical-publications/>) on 2026-09-17
(UTC), 2,438,038 bytes. The journal issue (t. 321, no. 10) is also online in
Gallica (<https://gallica.bnf.fr/ark:/12148/bpt6k6204514p>, printed pp.
1287--1289 at views 19--21; record and page map read 2026-10-07); no other
version was compared. The scan prints "0764-4442/95/03211287 $ 2.00 © Académie
des Sciences" at the foot of its first page (printed p. 1287, read on the page
image), every other right reserved.

The transcriptions on this card and its result pages follow that scan.

## Contents

For $q\in\mathbb C$ with $|q|>1$ the note defines

$$
\zeta(q;2)=\sum_{n=1}^{\infty}q^n\Big(\frac{q-1}{q^n-1}\Big)^2 \qquad (1)
$$

and notes $\lim_{q\to1}\zeta(q;2)=\zeta(2)$ (2). Expanding
$(1-q^{-n})^{-2}=\sum_{k\ge0}(k+1)q^{-nk}$ and exchanging the summations
gives (3), $\zeta(q;2)=(q-1)^2\sum_{n\ge1}n/(q^n-1)$; since (3) is a Lambert
series (Hardy and Wright, p. 257), one has with $d_m(n)=\sum_{d\mid n}d^m$
(4) the form (5), $\zeta(q;2)=(q-1)^2\sum_{n\ge1}d_1(n)/q^n$, and
$d_1=\sigma$. The note then says: "Sous la forme (5), le problème de
l'irrationalité de $\zeta(q;2)$ a été posé, à plusieurs reprises, par Paul
Erdös ([4], [5])" (p. 1287), where [4] is the
[[erdos_1948_arithmetical_properties_lambert_series/_index|1948 Lambert-series paper]]
(closing remark, p. 66) and [5] the
[[erdos_1988_irrationality_certain_series_problems_results/_index|1988 Durham survey]]
(p. 102).

- [[duverney_1995_irrationalite_q_analogue_zeta_2/theoreme|Théorème]]
  (p. 1287; proof p. 1289): if $q\in\mathbb Z\setminus\{-1,0,1\}$, then
  $\zeta(q;2)$ is irrational. At $q=2$ the factor $(q-1)^2$ is $1$ and the
  number is $\sum_{n\ge1}\sigma(n)/2^n$.
- [[duverney_1995_irrationalite_q_analogue_zeta_2/lemme|Lemme]]
  (p. 1288; proof pp. 1288--1289): for the same $q$ and
  $f(x)=\prod_{n\ge1}(1-x^n)$, the numbers $1$, $f(1/q)$ and $(1/q)f'(1/q)$
  are linearly independent over $\mathbb Q$. Its tools are Euler's
  pentagonal number theorem, formulas (6)--(8), and Théorème 2 of the
  author's 1993 Acta Arithmetica paper, filed as
  [[duverney_1993_proprietes_arithmetiques_serie_fonctions_theta/theoreme_2|theoreme_2]].
- The Théorème follows from the Lemme through the logarithmic derivative
  (14), $xf'(x)/f(x)=-\sum_{n\ge1}nx^n/(1-x^n)$, its value (15) at
  $x=1/q$, and (3). The note says it follows the route used by Bundschuh
  and Väänänen (*Arithmetical investigations of a certain infinite
  product*, Compositio Math. 91 (1994), no. 2, 175--199; the note's
  reference [1] prints pp. 175--201) for
  $\sum_{n\ge1}1/(q^n-1)$.

The note's references: [1] Bundschuh and Väänänen 1994; [2] Chandrasekharan,
Elliptic functions, 1985; [3] Duverney, Acta Arith. 64 (1993), 175--188;
[4] Erdős, J. Indian Math. Soc. 12 (1948), 63--66; [5] Erdős, in New
advances in transcendence theory, 1988; [6] Exton 1983; [7] Gasper and
Rahman 1990; [8] Hardy and Wright, 5th edition, 1989.

The note concerns only the divisor-sum series.

## Compiled scope

Both statements and every displayed formula were read on the page images.
Complete rewritten proofs of the Lemme and of the Théorème are filed on
their pages, with Euler's pentagonal number theorem and Théorème 2 of
Duverney 1993 as identified external premises and the steps the note leaves
to the reader (the nonvanishing $f(1/q)\ne0$, the ordering of the
generalized pentagonal numbers behind (10) and (11), the divisibility and
growth steps after (12)) written out. Both were independently reviewed:
the fresh-context [[duverney_1995_irrationalite_q_analogue_zeta_2/evidence/verify/reconstruction_review|review]] under this card's `evidence/verify/` reached the
verdict refutation-failed, and the distinct [[duverney_1995_irrationalite_q_analogue_zeta_2/evidence/verify/reconstruction_grade|grade]] passed it. They are
independently accepted compilation proof coverage relative to Euler's
theorem, consumed as an unproved external statement, and to Théorème 2,
whose statement and proof were checked. Nesterenko's transcendence theorem
([[nesterenko_1996_modular_functions_transcendence_questions/_index|card]])
makes $\sum_{n\ge1}\sigma(n)/2^n$ transcendental; nothing about its proof
was reviewed. An earlier focused statement-fidelity
review of the campaign's extraction pages of this note and of their exact
specialization at $q=2$, filed as
[[duverney_1995_irrationalite_q_analogue_zeta_2/evidence/verify/statement_fidelity/_index|statement_fidelity]],
has verdict refutation-failed for that frozen extraction, disclosed proof
outline and exact specialization; it awards no tier and does not extend the
reconstruction review.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context in a method family, not a consumed result. The tower side
meets the irrationality of $q$-series values:
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the Tschakaloff ramp-seed lead under L527]]
collapses an AP-ramp seed to a single Tschakaloff value and gives a candidate
proof of its irrationality through a 2-adic lemma that is a special case of
[[vaananen_wallisser_1991_jnt/_index|Väänänen–Wallisser (1991)]], and
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/sibling_v3_finite_flip_rigidity/_index|the sibling finite-flip rigidity route under L527]]
names p-adic Tschakaloff and $q$-series irrationality, the
Bundschuh–Väänänen–Duverney genre, as a print door for its obstruction B2. This
note is a member of that genre at the real place: for every integer $q$ with
$|q|\ge2$ it proves $1$, $f(1/q)$ and $(1/q)f'(1/q)$ linearly independent over
$\mathbb Q$ for $f(x)=\prod_{n\ge1}(1-x^n)$, by the pentagonal number theorem
and the partial-sum criterion of
[[duverney_1993_proprietes_arithmetiques_serie_fonctions_theta/theoreme_2|Duverney 1993]],
and deduces the irrationality of $\zeta(q;2)$ along the route of Bundschuh and
Väänänen. It treats integer $q$ at the real place only and says nothing about
rational non-integer $q$, 2-adic values, the Tschakaloff function or the S-unit
series of the route, so it is context for those pages, not an input.
