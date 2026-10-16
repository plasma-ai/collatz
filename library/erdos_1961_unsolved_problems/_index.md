---
name: erdos_1961_unsolved_problems
title: "Erdős (1961): Some unsolved problems"
desc: |
  A survey of unsolved problems in number theory, combinatorics, set theory,
  geometry, analysis and probability, with known partial results and
  references. Context for residue-class partitions, through its covering
  systems and disjoint progressions, and for uniform distribution modulo 1.
tags: []
sources: []
license:
  erdos_1961_unsolved_problems.pdf: unstated
  erdos_1961_unsolved_problems_alternate_scan.pdf: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Erdős (1961): Some unsolved problems

[[_index|..]]

[[erdos_1961_unsolved_problems/conjecture_p239|conjecture_p239]]: Historical ternary integer formulations and their positive-parameter reading.

***

Two scans of the same 1961 article were read for this card, the archive's
1961-22.pdf and a second scan of the same printing; the second is a second
copy, not a separate edition. The Renyi URL supports the article identity, but
it does not establish that the URL supplied these bytes. No notice is printed
in the archive's scan (pp. 1--2 and 33--34 read); the hosting archive's site
footer "(C) 2005-2007 All rights reserved. All material on this site is for
scientifics [sic] purposes only." (https://users.renyi.hu/~p_erdos/, read
2026-10-02) speaks for the site, not the paper; the journal has no online
publisher edition, so the publisher's page was not consulted and no Crossref
license is recorded; the term is unstated. No notice is printed in the second
scan either (pp. 1--2 and 33--34 read); the archive's URL does not establish
that it supplied these bytes, and its footer speaks in any case for the site,
not the paper; the publisher's page was not consulted and no Crossref license
is recorded; the term is unstated.

P. Erdős: Some unsolved problems, {Magyar Tud. Akad. Mat. Kutató Int. Közl.} 6
(1961), 221--254 MR 31 #2106; Zentralblatt 100,20.

This is Erdős' 1961 problem survey, an expanded successor to his 1957 Windsor
talk, collecting problems from number theory, combinatorics, set theory,
geometry, analysis and probability (its five parts, combinatorial analysis and
set theory sharing Part II), each stated with the partial results known at the
time and a short reference list. Part I (Problems in number
theory) opens with the conjecture pi(x+y) <= pi(x) + pi(y) (I.1.1), which the
print states without attribution (Landau proved the case x = y for x > x_0),
against Hardy and Littlewood's bound pi(x+y) - pi(x) < cy/log y by Brun's method
(I.1.2) and Selberg's pi(x+y) - pi(x) < 2y/log y + O(y log log y / (log y)^2)
(I.1.3), and the growth and distribution of prime gaps d_n/log n, where Erdős
and Ricci had shown the limit points have positive measure. Later items include
the Erdős--Szekeres minimum f(n), over 1 <= a_1 <= ... <= a_n, of M(a_1,...,a_n)
= max_{|z|=1} |prod (1 - z^{a_i})|, with f(n) > sqrt(2n) (I.22.1) and Erdős's
unpublished f(n) < exp(n^{1-c_1}) (I.22.2), the minimum number f(k) of terms in
the square of a k-term polynomial with f(k) < k^{1-c}, covering systems of
congruences a_i mod n_i with distinct moduli (I.24.1) and Erdős and Stein's
conjecture that the maximum number k_x of pairwise-disjoint progressions a_i mod
n_i with distinct moduli at most x is o(x), primitive sequences with |k a_i -
a_j| >= 1 and the convergence of sum 1/(a_i log a_i) (I.25.2--3), the
logarithmic density of multiples of a sequence (Davenport--Erdős), the density
of integers with two divisors d_1 < d_2 < 2d_1 and the doubling inequality
B(m)/m < 2B(n)/n (I.27.1), sums of two squares in short intervals, and gaps
between squarefree numbers (I.28.1--2). The paper is a problem source rather
than a theorem paper, and each problem should be read off its own numbered
entry.

Source: <https://users.renyi.hu/~p_erdos/1961-22.pdf>.

Item 20 of Part I is printed on pp. 232--233 (PDF pp. 12--13 of the archive's
scan, read on the page images). Quoted: "SCHUR proved that if we split the
integers $<en!$ into $n$ classes the equation $x+y=z$ is always solvable in
integers of the same class. Denote by $f(n)$ the smallest integer with this
property. It seems likely that $f(n)$ is very much less than $en!$, in fact it
has been conjectured that $f(n)<c^n$ and $f(n)^{1/n}\to C$." The item then
records Turán's unpublished result that any two-coloring of the integers
$n<k\le5n+3$ has a solution of $x+y=z$ with $x\ne y$ in one color, that $5n+2$
in place of $5n+3$ does not suffice, and that the analogue for three classes was
open. The references printed with the item are Schur, Jahresbericht der
Deutschen Math. Ver. 25 (1916) 114, and Rado, Studien zur Kombinatorik, Math. Z.
36 (1933) 424--480. Read as printed, "the smallest integer with this property"
is the least $N$ for which every split of the integers below $N$ into $n$
classes has a solution in one class. Claims checked for the passage, which
states no result of its own.

The sentence closing item 26 of Part I, printed p. 236 (PDF p. 16 of the
archive's scan, read on the page image), before the item's references
(Besicovitch 1934, Davenport--Erdős 1937 and 1951, Erdős 1948): after recording
the Davenport--Erdős theorem that a sequence $a_1,a_2,\ldots$ of positive
density contains an infinite subsequence $a_{i_k}$ ($1\le k<\infty$) with
$a_{i_k}\mid a_{i_{k+1}}$, the item asks (quoted): "It is an open problem if
three distinct $a$'s exist satisfying $[a_i,a_j]=a_l$." The question is stated
as open, with no partial result; claims checked for the passage.

Item 27 of Part I, printed p. 236 (PDF p. 16, page image), after the
two-divisors density question: "Let $a_1<a_2<\cdots\le n$ be any sequence of
integers, $b_1<b_2<\cdots$ the integers no one of which is a multiple of any
$a$. $B(x)=\sum_{b_i\le x}1$. Is it true that for every $m>n$
$\frac{B(m)}{m}<\frac{2B(n)}{n}$? (I.27.1)" The item adds that the constant 2 in
(I.27.1) cannot be lowered, the example being a single $a_1$ with $n=2a_1-1$ and
$m=2a_1$. The sharpness example fits a count of the multiples of the $a$'s, not
of the non-multiples the item defines.

Item 29 of Part I, printed p. 237 (PDF p. 17, page image), after the bounds
(I.29.1) for the number of integers not exceeding $n$ that are products of two
integers not exceeding $n^{1/2}$: "Let $a_1<a_2<\cdots<a_x<\sqrt n$;
$b_1<b_2<\cdots<b_y<\sqrt n$ be two sequences of integers so that all the
products $a_ib_j$ are distinct. Is it then true that $xy<c\frac{n}{\log n}$?"
The item adds that the bound, if true, would be best possible, taking the $a$'s
to be the integers up to $\frac12n^{1/2}$ and the $b$'s the primes in
$(\frac12n^{1/2},n^{1/2})$. The item's references are Erdős's 1960 Leningrad
paper (in Russian) and, "for a weaker result", his 1955 Riveon Lematematika note
(in Hebrew). Claims checked for the passage, which states no result of its own.

Item 8 of Part II (problems in combinatorial analysis) is printed on p. 243
(PDF p. 23 of the archive's scan, read on the page image). The item opens by
citing, as a special case of Turán's theorem, that a graph on $n$ vertices
with more than $\left[\frac n2\right]\left(\left[\frac n2\right]+1\right)$
edges contains a triangle (the threshold as printed; for even $n$ it is
not the Turán number $[n^2/4]$), and continues (quoted): "He points out
that the following analogous problem is unsolved: Let there be given $n$
elements what is the smallest number $f(n)$ so that to every system
$\varphi$ of $f(n)$ triplets formed from the $n$ elements there are always
four elements all four triplets of which occur in $\varphi$." The
references printed with the item
are Turán, "On the theory of graphs", Coll. Math. 3 (1954) 19--30, and
König, Theorie der endlichen und unendlichen Graphen. The item states the
question without a bound or a conjectured value. Claims checked for the
passage, which states no result of its own.

Item 31 of Part I, printed p. 238 (PDF p. 18 of the archive's scan, read on the
page image): "31) The following problem is due to W. LE VEQUE: Let
$a_1<a_2<\ldots$ be an infinite sequence tending to infinity satisfying
$a_{i+1}/a_i\to1$. Let $a_i\le x_n<a_{i+1}$, put
$y_n=\frac{x_n-a_i}{a_{i+1}-a_i}$, $0\le y_n<1$. We say that the sequence $x_n$,
$1\le n<\infty$ is uniformly distributed mod $a_1,a_2,\ldots$ if $y_n$
$1\le n<\infty$ is uniformly distributed. Is it true that for almost all
$\alpha$ the sequence $n\alpha$, $1\le n<\infty$ is uniformly distributed mod
$a_1,a_2,\ldots$?" The item credits LeVeque with special cases. The reference
printed with the item is LeVeque, "On uniform distribution modulo a
subdivision", Pacific J. of Math. 3 (1953) 757--771. The item does not require
the $a_i$ to be integers and places no sign condition on $\alpha$. Claims
checked for the passage, which states no result of its own.

**Results.**

- Problem I.1: Conjecture pi(x+y) <= pi(x) + pi(y); Landau proved it for x = y,
  x > x_0; known bounds pi(x+y)-pi(x) < cy/log y (Hardy--Littlewood, by Brun's
  method) and < 2y/log y + O(y log log y/(log y)^2) (Selberg). Not even rho(y) =
  limsup (pi(x+y)-pi(x)) >= 2 is known.
- Problem I.2: On prime gaps d_n = p_{n+1} - p_n: Erdős and Turán showed d_n >
  d_{n+1} and d_{n+1} > d_n infinitely often, but not d_n = d_{n+1} i.o.; the
  limit points of d_n/log n have positive measure (Erdős--Ricci) and infinity is
  the only known one.
- Problem I.22: For f(n) = min over 1 <= a_1 <= ... <= a_n of max_{|z|=1}
  |prod_{i<=n} (1 - z^{a_i})|: Erdős--Szekeres proved lim f(n)^{1/n} = 1 and
  f(n) > sqrt(2n); Erdős proved f(n) < exp(n^{1-c_1}); Atkinson proved f(n) <
  exp(c n^{1/2} log n), printed with ">" by a slip: what the print says he in
  fact proved, max_{|z|=1} |prod_{k<=n} (1 - z^k)^{n-k+1}| < exp(cn log n), is
  an upper bound for a product of n(n+1)/2 factors, and the preceding paragraph
  says that not even f(n) > n^k for every k was known.
- Problem I.24: Does every c admit a covering system of congruences a_i mod n_i
  with c < n_1 < ... < n_k? Known for c < 8 (Dean Swift, Selfridge). Erdős and
  Stein ask for the maximum number k_x of congruences a_i mod n_i with distinct
  moduli n_1 < ... < n_{k_x} <= x whose progressions are pairwise disjoint; they
  proved (unpublished) k_x > x^{1-eps} for every eps > 0 and x > x_0(eps), and
  conjecture k_x = o(x).
- Problem I.25: For 1 < a_1 < a_2 < ... real with |k a_i - a_j| >= 1 for all k
  and i != j, is (1/log x) sum_{a_i < x} 1/a_i -> 0 and sum 1/(a_i log a_i) <
  infinity? For integer primitive sequences these are due to Behrend and Erdős
  respectively.
- Problem I.27: Is the density of integers having two divisors d_1 < d_2 < 2 d_1
  equal to 1 (Erdős proved the density exists)? And for any integers a_1 < a_2 <
  ... <= n, with B(x) counting the integers in [1,x] that are multiples of no a,
  is B(m)/m < 2 B(n)/n for every m > n (I.27.1)? The item says 2 cannot be
  replaced by a smaller constant; its example (a single a_1, n = 2a_1 - 1, m =
  2a_1) fits a count of the multiples, not of the non-multiples (see the item 27
  paragraph).

## Ternary formulations on p. 239

The exact historical formulations and their qualifications are recorded in
[[erdos_1961_unsolved_problems/conjecture_p239]]. The printed
sentence quantifies over irrational parameters and integer variables; it does
not supply positivity or a nonzero-triple requirement. The companion records the
failure of the all-positive-integer question at negative parameters and its
positive-parameter reading through Margulis's theorem.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only, for two themes of the corpus. Problem I.24
records covering systems of congruences with distinct moduli and Erdős and
Stein's question on the largest family of pairwise-disjoint progressions
with distinct moduli up to x. A partition of Z into residue classes is a
family that is both covering and pairwise disjoint, and part (a) of
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74]]
asks whether an element of CT(Z) permutes such a partition. Item 31 records
LeVeque's uniform distribution modulo a subdivision, which for a_i = i is
uniform distribution modulo 1; the fractional parts of x (3/2)^n are the
subject of
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2 problem]].
The survey states questions and known partial results; it proves nothing
about class transpositions, about permutations of residue classes, or about
the sequence (3/2)^n, and no corpus page consumes it.
