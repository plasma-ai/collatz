---
name: alon_1988_sums_subsets_set_integers
title: "Alon–Freiman (1988): On sums of subsets of a set of integers"
desc: |
  Determines the largest subset of {1,...,n} with no subset summing to m,
  floor(n/s) + s - 2 with s the least non-divisor of m, for
  3n^{5/3+eps} < m < n^2/(20 log^2 n), through a circle-method theorem that
  every integer near half the total of a large well-spread set is a subset
  sum; a possible technique for subset-sum covering at L526's corner window.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T18:25:18Z
---

# Alon–Freiman (1988): On sums of subsets of a set of integers

[[_index|..]]

[[alon_1988_sums_subsets_set_integers/proposition_1_1|proposition_1_1]]: Alon and Freiman's estimates for p(n,r), the largest subset of
{1,...,n} no subset sum of which is an r-th power: the asymptotic
(1+o(1)) 2^{1/(r+1)} n^{(r-1)/(r+1)} for fixed r >= 6, and an upper bound
n^{2/3+eps} for 2 <= r <= 5.

[[alon_1988_sums_subsets_set_integers/proposition_1_3|proposition_1_3]]: Alon and Freiman's analytic proposition that a subset of {1,...,n} with
more than n^{2/3+eps} elements, no residue class 0 mod q holding more
than x - n^{2/3} of them, has every integer within B_A of S_A as a subset
sum, with (1+o(1)) 2^x e^{-(M-S_A)^2/2B_A^2}/sqrt(2 pi B_A^2) representations.

[[alon_1988_sums_subsets_set_integers/theorem_1_2|theorem_1_2]]: Alon and Freiman's theorem that, for every eps > 0, n > n(eps) and every m
with 3n^{5/3+eps} < m < n^2/(20 log^2 n), the largest subset of
{1,...,n} with no subset summing to m has floor(n/s) + s - 2 elements,
where s is the least integer not dividing m.

***

Alon, N. and Freiman, G., On sums of subsets of a set of integers. Combinatorica
8 (4) (1988), 297-306. DOI: 10.1007/BF02189086.

Source: <https://web.math.princeton.edu/~nalon/PDFS/publications.html>. The
scan's header reads "Akadémiai Kiadó — Springer-Verlag" and no copyright line
is printed; the scan read for this card comes from the author's publications
page (https://web.math.princeton.edu/~nalon/PDFS/publications.html, read
2026-10-02), which states no terms, and the publisher's article page for
DOI 10.1007/BF02189086 (read 2026-10-02 through its cookie redirect) offers the
PDF behind a paywall with a "Reprints and permissions" link, no Creative Commons or
Open Access statement and no article-year copyright line, only the site footer
"© 2026 Springer Nature", every other right reserved.

For $A\subseteq\{1,\ldots,n\}$ write $A^*$ for its set of subset sums. The
paper's main result,
[[alon_1988_sums_subsets_set_integers/theorem_1_2|Theorem 1.2]]
(p. 298), determines $f(n,m)$, the largest size of an $A$ with $m\notin A^*$,
as $\lfloor n/s\rfloor+s-2$ with $s$ the least integer not dividing $m$, for
every $\varepsilon>0$, $n>n(\varepsilon)$ and
$3n^{5/3+\varepsilon}<m<n^2/20\log^2 n$; the lower bound is Lemma 4.1
(p. 304), valid for every sufficiently large $n$ and every $m\le n^2$.
[[alon_1988_sums_subsets_set_integers/proposition_1_1|Proposition 1.1]]
(p. 298) bounds $p(n,r)$, the largest size of an $A$ with no $r$-th power in
$A^*$: $p(n,r)=(1+o(1))2^{1/(r+1)}n^{(r-1)/(r+1)}$ for fixed $r\ge6$, and
$p(n,r)\le n^{2/3+\varepsilon}$ for $2\le r\le5$ and $n>n_0(\varepsilon)$.
Both rest on the analytic
[[alon_1988_sums_subsets_set_integers/proposition_1_3|Proposition 1.3]]
(pp. 298--299): if $|A|=x>n^{2/3+\varepsilon}$, $n>n_0(\varepsilon)$,
and no residue class $0\bmod q$, $q\ge2$, holds more than $x-n^{2/3}$
elements of $A$, every integer within $B_A$ of half the total of $A$ is a
subset sum, with a Gaussian count of representations. Section 5 (p. 306)
states, without proof, two results of Erdős and Freiman that
Proposition 1.3 can prove (Propositions 5.1 and 5.2: for $n=3x-3$ large
every $x$-subset of $\{1,\ldots,n\}$ has a power of 2 in $A^*$, and for
$n>n_0$, $n=4x-4$, a square-free number), and the authors' belief that
$p(n,r)=(1+o(1))2^{1/(r+1)}n^{(r-1)/(r+1)}$ for every fixed $r\ge2$.

Read status: claims checked. The statements of Theorem 1.2, Lemma 4.1 and
Propositions 1.1 and 1.3 were read clause by clause on the print and their
proofs in Sections 2 to 4 followed; nothing is independently reviewed.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result. In
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/padic_depth_wall|the corner window's p-adic depth wall]],
Theorem 7, a candidate proof awaiting audit, shows that the carry values at a
cell, which include a constant plus every subset sum of $s$ units
$v_i=3^{k-i}2^{2i-2}$, cover every residue class modulo each $M$ coprime to
$6$ with $M\le s+1$, and covering beyond $s+1$ rests on computation only;
[[../wiki/theory/g0_cycles/L120_achievable_set_parametrization/_index|L120]]
parametrizes the achievable set of $\rho$ at a rung exactly. Proposition 1.3
is a covering theorem of the kind that would be needed beyond $s+1$: a set of
more than $n^{2/3+\varepsilon}$ integers in $\{1,\ldots,n\}$ in which no
class $0\bmod q$ is too full has every integer within $B_A$ of half its total
as a subset sum, with a Gaussian count of representations, by the circle
method, and Lemma 3.3 draws from it long arithmetic progressions of multiples
of some $k$ inside the subset sums. It does not apply as stated: its sets are
of small integers and its conclusions concern integers, while the carry values
are sums of the large numbers $3^{k-i}2^{2i-2}$ read modulo $M$, and $\rho$
is not a subset sum of fixed numbers, since the weight of each position
depends on its rank. Carrying the circle-method count over to residues modulo
$M$ would be new work. No claim or lead cites the source.
