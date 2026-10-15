---
name: ostrowski_1930_mathematische_miszellen
title: "Ostrowski (1930): Mathematische Miszellen XVI, Zur Theorie der linearen Diophantischen Approximationen"
desc: |
  Reproves that an interval of length R(nu alpha), nu a nonzero integer, has
  discrepancy below |nu| for every real alpha (Satz I), and rederives the
  bound O(x^(1-1/r)) for every interval when alpha has approximation type
  r > 1. Bounded-remainder context for the rotation by log2(3), where L328's
  effective irrationality measure meets the hypothesis of the second bound.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T15:28:38Z
---

# Ostrowski (1930): Mathematische Miszellen XVI, Zur Theorie der linearen Diophantischen Approximationen

[[_index|..]]

[[ostrowski_1930_mathematische_miszellen/equation_4|equation_4]]: Ostrowski's discrepancy estimate N(J,x) - (J)x = O(x^{1-1/r}) over all
intervals J when |alpha - p/q| >= c/q^{r+1} with r > 1, derived from the
recursive bound A(x) <= 2x/nu(t) + 2A(t) of (13).

[[ostrowski_1930_mathematische_miszellen/satz_i|satz_i]]: Ostrowski's bounded-remainder theorem for real alpha: an interval of length
R(nu alpha) modulo 1, in any position, has |N(J,x) - (J)x| < |nu| for every
x > 0, with the sharper two-sided bounds (7) of p. 40.

[[ostrowski_1930_mathematische_miszellen/satz_ii|satz_ii]]: Ostrowski's theorem that among intervals of a given length zeta, for the
points R(alpha), ..., R(x alpha), one holds at least zeta x of them and one
at most zeta x, with a characterization of when every interval holds
exactly zeta x.

***

Ostrowski, Alexander, Mathematische Miszellen. XVI. Zur Theorie der linearen
Diophantischen Approximationen. Jber. Deutsch. Math.-Verein. 39 (1930),
34-46.

This longer German paper (read as page images; the scan is legible) revisits the
distribution of the fractional parts R(n alpha) and gives a new, more
transparent proof of the author's 1927 theorem, here Satz I: for any real alpha,
any nonzero integer nu and any interval J of [0,1) of length R(nu alpha) taken
modulo 1, |N(J,x) - |J| x| < |nu| for all integers x > 0; Ostrowski stresses
that alpha need not be irrational, so the result also gives nontrivial
information on the distribution of the residues of p*a mod q. Satz II is a new
companion statement: for any real zeta > 0 and any
positive integer x there is an interval J_+ of length zeta containing at least
zeta x of the points R(alpha), ..., R(x alpha) and an interval J_- of length
zeta containing at most zeta x of them, with the sharper dichotomy that either
every interval of length zeta contains exactly zeta x points (possible only for
rational zeta) or some interval contains strictly more and some strictly fewer.
Section III proves Satz I from Satz II and shows that the variability interval
of N(J,x) - |J|x under translation of J has length at most |nu|; the
explicit formula (6) from the 1927 proof, with its complement form (6'),
gives the two-sided estimates (7) (p. 40) that sharpen this. The
discrepancy bound N(J,x) - |J| x = O(x^{1 - 1/r}) for arbitrary intervals J
when |alpha - p/q| >= c q^{-r-1}, with c > 0 and r > 1, for all integers
q >= 1 (equation 4, p. 36) gets a new, shorter derivation through Satz II:
Section IV introduces a nondecreasing function nu(t) <= t with
R(k alpha) > 1/t and 1 - R(k alpha) > 1/t for 0 < k < nu(t), so that usable
bounds also hold for rational alpha with large denominator, and reaches the
inequality (13) of p. 44, a bound for the largest discrepancy A(x) up to x
in terms of nu(t) and A(t); Section V derives (4) from (13). The author
contrasts this route with his earlier continued-fraction proof, which for
now remains the only proof of the sharp bound A(x) = O(log x) for r = 1
(p. 45), and notes the arguments are arranged to extend to the
multidimensional case; p. 46 announces, without proof, an n-dimensional
analogue for irrationals alpha_1, ..., alpha_n satisfying a linear-form
approximation condition, with a power saving in the count of points in boxes.
Section II also characterizes when every interval of length zeta holds
exactly zeta x of the points (pp. 38--39).

Source: <https://gdz.sub.uni-goettingen.de/id/PPN37721857X_0039>. The copy
read for this card is the fourteen-page scan from that record (1,383,441
bytes). Its first page is the digitizing library's cover sheet, which states
that "Some of our collections are protected by copyright", that "Publication
and/or broadcast in any form (including electronic) requires prior written
permission" and that reproductions of its material may not be further
"reproduced without written permission from the Goettingen State- and
University Library"; the article pages (2--14) are image-only and print no
notice, every other right reserved.

Read status: claims checked for Satz I with (2) (p. 35), Satz II with its
dichotomy and the characterization of its first case (pp. 36--39), the
Section III statements with (6), (6'), (7) and (6*) (pp. 39--41), and (4),
(13), (13'), (14), (14'), (17), (17'), (19), (19') (pp. 36, 44--46), each
read clause by clause on the page images; the proofs were followed but not
checked step by step. Nothing here is independently reviewed.

**Results.**

- [[ostrowski_1930_mathematische_miszellen/satz_i|Satz I]]
  (p. 35): for real $\alpha$ and nonzero integer $\nu$, every interval of
  length $R(\nu\alpha)$ modulo 1 has $|N(J,x)-(J)x|<|\nu|$ for all integers
  $x>0$; with the Section III refinements (7) and Statements 1 and 2
  (pp. 39--41).
- [[ostrowski_1930_mathematische_miszellen/satz_ii|Satz II]]
  (p. 36): for $\zeta>0$ and $x\ge1$, some interval of length $\zeta$
  holds at least $\zeta x$ of $R(\alpha),\ldots,R(x\alpha)$ and some at
  most $\zeta x$, with equality for all intervals only in the rational case
  characterized on pp. 38--39.
- [[ostrowski_1930_mathematische_miszellen/equation_4|Equation (4)]]
  (p. 36), derived through (13) and (14) (p. 44): if
  $|\alpha-p/q|\ge cq^{-r-1}$ for all $q\ge1$, with $c>0$ and $r>1$, then
  $N(J,x)-(J)x=O(x^{1-1/r})$ for all intervals $J$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.**
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/kesten_timetable_discrepancy/_index|L527's walled Kesten-timetable door]]
played bounded-remainder discrepancy machinery, the characterization carded at
[[kesten_1966_bounded_remainder/_index|Kesten (1966)]] and the one-sided
results of
[[dupain_sos_1980_one_sided_discrepancy_boundedness/_index|Dupain-Sós (1980)]],
against the deep-horn timetable.
[[ostrowski_1930_mathematische_miszellen/satz_i|Satz I]] is the sufficiency
half of that characterization, with the explicit bound |nu| in every position
of the interval modulo 1;
[[ying_zheng_2022_bounded_remainder/_index|Ying-Zheng (2022)]] attribute that
half to Hecke and Ostrowski.
[[ostrowski_1930_mathematische_miszellen/equation_4|Equation (4)]] is the step
from an irrationality measure to a discrepancy budget: the effective measure
of [[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], which
says that |log2(3) - p/q| > 1/(360 q^14.3) for all p and all q >= 1, meets the
hypothesis of (4) with c = 1/360 and r = 13.3, so (4) would bound the
discrepancy of every interval under the rotation by log2(3) by O(x^(1-1/r)).
No corpus page makes that substitution, and it would not reopen the door: the
door is walled because the tower forces only O(1) visits per deep band while
discrepancy budgets grow, and (4) is such a budget.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/tail_cap_discrepancy_reduction/_index|L526's tail-cap discrepancy reduction]]
turns its cap bridge into a one-sided discrepancy bound inside a strip about
the line of slope log2(3) and records the bounded-remainder framing of the
uniform cap as dead; Satz I and (4) are context and a possible technique for
that strip, not a consumed result. No lead is opened and no verdict changes.
