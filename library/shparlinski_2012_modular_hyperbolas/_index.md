---
name: shparlinski_2012_modular_hyperbolas
title: "Shparlinski (2012): Modular hyperbolas"
desc: |
  Survey of the points of xy = a mod m with gcd(a, m) = 1: Theorem 13 counts
  them over an interval of x and per-x intervals of y as phi(m)XY/m^2 +
  O(m^{1/2+o(1)}) from Kloosterman-sum bounds, for any modulus m. Context on
  the exponential-sums shelf for the square-root completion barrier that L84
  localizes in the window sums of the cycle-equation congruence.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T15:54:55Z
---

# Shparlinski (2012): Modular hyperbolas

[[_index|..]]

[[shparlinski_2012_modular_hyperbolas/theorem_13|theorem_13]]: Shparlinski's uniform-distribution count for the modular hyperbola xy = a
mod m, for every modulus m and every a coprime to m, with x in an interval
of length X and y in an interval of length Y that may depend on x; the
error term O(m^{1/2+o(1)}) does not depend on X, Y or the intervals.

***

Igor E. Shparlinski, Modular Hyperbolas. Japanese Journal of Mathematics 7
(2012), 235-294. doi:10.1007/s11537-012-1140-8. arXiv:1103.2879. The copy read
for this card is arXiv:1103.2879v4 (3 June 2012); the theorem, formula and page
numbers on this card refer to it. The arXiv record names arXiv's non-exclusive
distribution license (arXiv:1103.2879), every other right reserved.

This survey collects results about the distribution and geometric properties of
the point set H_{a,m} of solutions to xy congruent to a mod m, with
gcd(a,m) = 1, together with multivariate generalizations, applications, and a
number of open problems of varying difficulty. It explains how many results
proved case by case in the literature follow as simple corollaries of one
general uniformity-of-distribution statement, Theorem 13, which counts points of
H_{a,m} with x in an interval X of length X and y in per-x intervals of length Y
and is derived directly from bounds on Kloosterman sums; specializing to a box
(the same y-interval for every x) gives formula (10), #H_{a,m}(X, Y) =
(phi(m)/m^2) XY + O(m^{1/2+o(1)}). Its stated main purpose, however, is to
outline the subtler arguments that use special properties of the congruence xy
congruent to a mod m and do not extend to other congruences. Proofs are
sketched rather than given in full, and error terms typically carry m^{o(1)}
factors.

Source: <https://arxiv.org/abs/1103.2879v4>.

**Results.** Labels and pages are those of arXiv:1103.2879v4. Read status:
claims checked for the page below; the proof was read but not checked step by
step.

- [[shparlinski_2012_modular_hyperbolas/theorem_13|Theorem 13]]
  (p. 13; proof pp. 13--14): for an interval X = {U+1, ..., U+X} and, for
  each x in it, an interval Y_x = {V_x+1, ..., V_x+Y}, where m > X >= 1,
  m > Y >= 1 and U, V_x >= 0 are integers, and for every integer m >= 1 and
  every a with gcd(a,m) = 1, the number of points (x,y) of H_{a,m} with x in
  X and y in Y_x is (phi(m)/m^2) XY + O(m^{1/2+o(1)}), derived from the
  Kloosterman-sum bound (1) (p. 3). The same page records the box case,
  formula (10) (p. 14), and the survey's remark (p. 14) that making Theorem 13
  or (10) nontrivial for XY < m^alpha with some fixed alpha < 3/2 seems out of
  reach at present.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** The survey sits on
[[number_theory_exponential_sums|the exponential-sums shelf]] as the
Kloosterman-sum account of residue distribution modulo an arbitrary, possibly
composite, modulus. Theorem 13 is a completion-type count: its error term
O(m^{1/2+o(1)}) is smaller than the main term phi(m)XY/m^2 only when XY exceeds
m^{3/2+o(1)}, and the survey calls any nontrivial form below XY < m^alpha, for
a fixed alpha < 3/2, out of reach at present (p. 14). That is the square-root
barrier
[[../wiki/theory/g0_cycles/L84_shift_twisted_symmetrization_identities/_index|L84]]
localizes for the cycle equation: its window sums P_L(c) of the doubling orbit
modulo p have L <= n - 1 < 2k on tight rungs while p can be exponential in k,
so every completion-type bound is trivial there. The source is context and a
reference for the completion technique on composite moduli, not a consumed
result: it counts the points of one congruence xy = a mod m, not doubling-orbit
windows, and it gives no bound below the square-root scale.
