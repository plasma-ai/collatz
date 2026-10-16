---
name: erdos_1941_problem_sidon_additive_number_theory_related
title: "Erdős–Turán (1941): On a problem of Sidon in additive number theory"
desc: |
  Brackets the largest Sidon set in {1,...,n} between (1/sqrt(2) - e) sqrt(n)
  and sqrt(n) + O(n^(1/4)), the upper bound by a sliding-window count of
  differences, and proves with Fabry's gap theorem that the number of
  representations as a_i + a_j cannot be eventually constant. Context for
  the Sidon-type window count of a closed L526 corner-window lead and for
  the natural-boundary arguments of the orbit generating-function line.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:16:06Z
---

# Erdős–Turán (1941): On a problem of Sidon in additive number theory

[[_index|..]]

[[erdos_1941_problem_sidon_additive_number_theory_related/conjecture_p214|conjecture_p214]]: Erdős and Turán's conjecture that the cumulative number of representations
as a_i + a_j up to n cannot equal cn + O(1) for a constant c.

[[erdos_1941_problem_sidon_additive_number_theory_related/conjecture_p215|conjecture_p215]]: Erdős and Turán's conjecture that if f(n) > 0 for all n > n_0, where f(n)
counts representations as a_i + a_j, then the upper limit of f(n) is
infinite.

[[erdos_1941_problem_sidon_additive_number_theory_related/remark_p214|remark_p214]]: Erdős and Turán's unproved remark that every infinite B_2 sequence has
counting function with lower limit 0 against sqrt(n), while some B_2
sequence has positive upper limit.

[[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_lower_bound|theorem_p212_lower_bound]]: Erdős and Turán's lower bound that, for every e > 0 and all large n, some
Sidon set of integers up to n has more than (1/sqrt(2) - e) sqrt(n)
elements, from the quadratic-residue sets 2pk + (k^2 mod p).

[[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_representation_function|theorem_p212_representation_function]]: Erdős and Turán's theorem that, for a sequence of positive integers, the
number of representations of n as a_i + a_j cannot be constant for all
large n, proved with Fabry's gap theorem.

[[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_upper_bound|theorem_p212_upper_bound]]: Erdős and Turán's upper bound that, for every e > 0 and all large n, a
Sidon set of integers up to n has fewer than (1 + e) sqrt(n) elements,
proved in the form n^(1/2) + O(n^(1/4)) by counting small differences in
sliding intervals.

***

P. Erdős, P. Turán: On a problem of Sidon in additive number theory and on some
related problems, J. London Math. Soc. 16 (1941), 212--215 (MR 3,270e;
Zentralblatt 61,73). DOI: <https://doi.org/10.1112/jlms/s1-16.4.212>.

For B_2 (Sidon) sequences, where all sums a_i + a_j (i <= j) are distinct,
the paper brackets the maximum size Phi(n) of a Sidon set with terms up to
n: Section I gives the lower bound Phi(n) > (1/sqrt(2) - e)n^{1/2} for
n > n_0(e) by the quadratic-residue construction a_k = 2pk + (k^2 mod p),
k = 1,...,p-1, which is verified to be Sidon and has all terms below 2p^2,
combined with the fact that the quotient of consecutive primes tends to 1;
Section II gives the upper bound Phi(n) < n^{1/2} + O(n^{1/4}) by counting,
over the n+m sliding windows of length m, the pairs a_j - a_i they contain
and comparing the resulting convexity lower bound with the fact that each
difference value r < m occurs in exactly m - r windows, then optimizing
m = [n^{3/4}]. Together these give 1/sqrt(2) <= liminf Phi(n)/n^{1/2} <=
limsup Phi(n)/n^{1/2} <= 1; the authors say it is very likely that
lim Phi(n)/n^{1/2} exists but could not prove it, and note that every
infinite B_2 sequence has liminf phi(n)/n^{1/2} = 0 while some infinite B_2
sequence has limsup phi(n)/n^{1/2} > 0, both without proof. Section III
proves, via Fabry's gap theorem and analytic continuation of the generating
series, that the representation function f(n) counting n = a_i + a_j cannot
be constant for all large n, and raises the conjectures that
sum_{m<=n} f(m) = cn + O(1) is impossible and that f(n) > 0 for all large n
forces limsup f(n) = infinity.

Source: <https://users.renyi.hu/~p_erdos/1941-01.pdf>.

The copy read for this card is the offprint at that URL: four pages, the first
headed "Extracted from the Journal of the London Mathematical Society, Vol. 16,
1941", carrying the journal's printed page numbers 212--215; 671,160 bytes. A
second copy of the same four printed pages, a 197,887-byte scan of the journal issue whose last page runs
into the head of the following article, was also read. Both copies carry the
same printed page numbers, so the page locators on this card and in its
consumers hold for either. A text conversion read alongside the page images had
known defects: in the last line of Section II (p. 214) it prints m = [n^2] and
O(n^{1/2}) where the page reads m = [n^{3/4}] and O(n^{1/4}); in the two limit
statements before Section III (p. 214) it prints a bare lim where the page
underlines the first (lim inf) and overlines the second (lim sup); and it drops
the underline from the lim inf in the three-term display on p. 212 and in the
closing display of Section I (p. 213), while keeping the overline on the lim sup
of p. 212. The page images are the arbiter. No copyright line is printed; the
publisher's article page could not be read on 2026-10-02
(https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms/s1-16.4.212
returned HTTP 403), and the Crossref record names only Wiley's
text-and-data-mining license and its terms and conditions
(http://onlinelibrary.wiley.com/termsAndConditions#vor), no Creative Commons
license, every other right reserved.

**Result pages.**

- [[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_lower_bound|Theorem (p. 212), lower bound]]:
  $\Phi(n)>(1/\sqrt2-\epsilon)\sqrt n$ for every $\epsilon>0$ and
  $n>n_0(\epsilon)$, proved in §I (pp. 212--213).
- [[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_upper_bound|Theorem (p. 212), upper bound]]:
  $\Phi(n)<(1+\epsilon)\sqrt n$ for every $\epsilon>0$ and
  $n>n_0(\epsilon)$, proved in §II (pp. 213--214) as
  $n^{1/2}+O(n^{1/4})$.
- [[erdos_1941_problem_sidon_additive_number_theory_related/remark_p214|Remark (p. 214)]]:
  every infinite $B_2$ sequence has $\liminf\phi(n)/\sqrt n=0$, and some
  $B_2$ sequence has $\limsup\phi(n)/\sqrt n>0$, both without proof.
- [[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_representation_function|Theorem (p. 212), representation function]]:
  for a sequence of positive integers (infinite, as the proof requires), the
  number $f(n)$ of representations $n=a_i+a_j$ cannot be constant for all
  $n\ge n_0$; proved in §III (p. 214) with Fabry's gap theorem.
- [[erdos_1941_problem_sidon_additive_number_theory_related/conjecture_p214|Conjecture (1) (p. 214)]]:
  $\sum_{m\le n}f(m)=cn+O(1)$ is impossible.
- [[erdos_1941_problem_sidon_additive_number_theory_related/conjecture_p215|Conjecture (2) (p. 215)]]:
  $f(n)>0$ for $n>n_0$ forces $\limsup f(n)=\infty$.

## Overview

For the maximum $\Phi(n)$ of the size of a Sidon ($B_2$) subset of
$\{1,\ldots,n\}$, Erdős and Turán prove
$1/\sqrt2\leq\liminf \Phi(n)/\sqrt n\leq\limsup \Phi(n)/\sqrt n\leq1$ (p. 212).
In §I (pp. 212–213), they construct $p-1$ elements below $2p^2$ using quadratic
residues modulo a prime $p$. Equations (1)–(2) establish distinctness of their
unordered pair sums; the lower bound then uses the cited fact that consecutive
primes have ratio tending to one. In §II (pp. 213–214), an interval count bounds
incidences of pairs at each positive difference and yields the asymptotic upper
bound. Comparing the two counts gives the displayed bound
$x<n/m+(n+m+n^2/m^2)^{1/2}$ (p. 214), and the page image then reads “Taking
$m=[n^{3/4}]$, we obtain $x<n^{1/2}+O(n^{1/4})$”; the exponents print as small
stacked fractions, read from the scan and checked against the displayed bound,
from which that estimate follows. The text conversion misrendered the exponents
on that line. The text says existence of $\lim\Phi(n)/\sqrt n$ is likely but
unproved (p. 212).

In §III (pp. 214–215), the authors prove that the number of representations of
every sufficiently large integer as a sum from an infinite sequence cannot be
constant. Their argument invokes Fabry’s gap theorem and the generating-function
identity (4), in which a polynomial $\psi$ of degree below $n_0$ absorbs the
initial coefficients. The two statements numbered (1) and (2) at the end of §III
are conjectures about bounded cumulative error and eventual growth of
representation counts, respectively. The sentence on p. 214 states that every
infinite $B_2$ sequence has $\liminf\phi(n)/\sqrt n=0$, while some $B_2$
sequence has $\limsup\phi(n)/\sqrt n>0$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/leads/theta_phase_certificate/_index|closed theta_phase_certificate lead]]
on L526's corner-window door bounds the number $N(t)$ of support residues in a
window of width $W$ by a counting step it calls elementary pigeonhole of the
Sidon/$B_h[g]$ family; the §II count of differences in sliding windows behind
the
[[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_upper_bound|upper bound]]
is the classical window count of that family, and the lead imports nothing
from the paper. The
[[erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_representation_function|§III theorem]]
obtains a unit-circle natural boundary for the series $\sum z^{a_i}$ of a
sequence with $\phi(n)=o(n)$ from Fabry's gap theorem, a gap-series route
beside the Pólya–Carlson dichotomy that the
[[../wiki/research/g2_divergence/gf/_index|orbit generating-function line]]
applies at radius one and beside the inverse-orbit natural boundaries of
[[bell_lagarias_2014_genfun_natural_boundaries/_index|Bell–Lagarias]]. The
paper treats arbitrary sequences of positive integers, not orbits: it
establishes nothing about Collatz orbit series or cycle windows, and no lead
or claim consumes it.
