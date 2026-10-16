---
name: erdos_1988_irrationality_certain_series_problems_results
title: "Erdős (1988): On the irrationality of certain series: problems and results"
desc: |
  Survey of Erdős's irrationality results for Lambert, lacunary and
  fast-growing series and for irrationality sequences, with open problems and
  a new theorem on sums of reciprocal least common multiples. Context and
  methods for the irrationality questions of L601's tape-infinitude form of
  L527 and its q-series lead.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-16T00:44:01Z
---

# Erdős (1988): On the irrationality of certain series: problems and results

[[_index|..]]

[[erdos_1988_irrationality_certain_series_problems_results/problem_p103|problem_p103]]: Records the p. 103 sentence repeating the 1958 claim that the sum of p_n
to the k over n factorial is irrational for every k, proved in 1958 for k
equal to one only, the statement that the sum of p_n to the k over 2 to
the n could not be proved irrational, and the expectation that the sum of
p_n over g_1 to g_n is irrational when g_n >= 2 and g_n/p_n tends to 0.

***

P. Erdős: On the irrationality of certain series: problems and results, New
advances in transcendence theory (Durham, 1986) , pp. 102--109, Cambridge Univ.
Press, Cambridge-New York, 1988, doi:10.1017/CBO9780511897184.009; MR 89k:11057;
Zentralblatt 656.10026.

Erdos surveys thirty years of his work on the irrationality of series whose
terms involve arithmetic functions or fast-growing denominators: sum d(n)/t^n is
irrational for every integer t>1, sum sigma_k(n)/n! is irrational for k=1,2
(with Kac), sum d(n)/(a_1...a_n) is irrational for any integers 1<a_1<a_2<...
(with Straus), sum n_k/2^{n_k} is irrational when n_{k+1}-n_k tends to infinity,
and n_k = 2^{2^k} is an irrationality sequence (sum 1/(t_k n_k) is irrational
for every sequence of integers t_k). He records the several competing
definitions of an irrationality sequence he and Graham considered (sum 1/(t_k
n_k) irrational for every integer sequence t_k; sum 1/b_n irrational whenever
b_n/a_n -> 1; sum 1/(a_n+b_n) irrational whenever |b_n| < C) and which sequences
are known to qualify. Page 105 credits Borwein with showing that 2^n is one in
the bounded-|b_n| sense, but p. 102 reports only Borwein's theorem that sum
1/(2^n+r) is irrational for every rational r, p. 105 itself calls the case 2^n
undecided, and Kovač and Tao
([[kovac_2024_several_irrationality_problems_ahmes_series/_index|Corollary 2.6]])
prove that 2^n is not such a sequence. The paper then
proves a new theorem: if an increasing integer sequence a_1<a_2<... satisfies
A(x) = #{a_i<x} > (1-log 2 + eps)x for large x, then sum_n 1/c(n) is irrational,
where c(n) is the least common multiple of the a_i<n; the proof, presented in
Halberstam's simplified form, uses a largest-prime-factor lemma showing many a_i
below x have a prime factor above x^{1/2+eta}, then a pigeonhole over short
intervals. Methods throughout are elementary: divisor-function growth estimates,
prime-factor counting, and explicit constructions showing growth hypotheses
cannot be dropped (a_n = phi(n)+1, g_n = p_n+1). The paper's open questions
range over this catalog: irrationality sequences under the various
definitions, series over primes and squarefree numbers, transcendence of sum
1/2^{n_k} and whether an irrational algebraic number can have
limsup(n_{k+1}-n_k) = infinity, and the least-common-multiple series for the
integers composed of a finite set of at least two primes, which p. 106 expects
to be irrational but does not prove.

Passages on printed p. 102 (physical PDF p. 1), read on the page image. The
paper writes $\delta_k(n)$ for the sum of the $k$-th powers of the divisors
of $n$ (the $\sigma_k$ of the summary above) and $\delta=\delta_1$.

- With $\nu(n)$ the number of distinct prime factors of $n$ and
  $\varphi(n)$ Euler's function, the problems are posed in these words:
  "It is very annoying that I cannot prove that
  $\sum_{n=1}^{\infty}\nu(n)/2^n$ is irrational; perhaps here I am
  overlooking a simple argument. $\sum_{n=1}^{\infty}\varphi(n)/2^n$ and
  $\sum_{n=1}^{\infty}\delta(n)/2^n$, $\delta(n)=\delta_1(n)$, are no doubt
  also irrational but this is probably unattackable by my methods."
- "Kac and I [2] proved that $\sum_{n=1}^{\infty}\delta_k(n)/n!$ is
  irrational for $k=1$ and $k=2$. Our proof does not seem to work for
  $k>2$, but perhaps we again are overlooking a simple argument."

Printed p. 103 (physical PDF p. 2) restates the 1958 claim that
$\sum p_n^k/n!$ is irrational for every $k$ (the 1958 paper proves $k=1$
only), says that $\sum p_n^k/2^n$ could not be proved irrational, "probably
very difficult already for $k=1$", and states the expectation that
$g_n\ge2$, $g_n/p_n\to0$ make $\sum p_n/(g_1\cdots g_n)$ irrational; the
exact wording is on
[[erdos_1988_irrationality_certain_series_problems_results/problem_p103|problem_p103]].

Source: <https://users.renyi.hu/~p_erdos/1988-22.pdf>. No copyright or license
line is printed on pp. 102--103 or 108--109 of the chapter scan; the hosting
archive's site footer speaks for the site, not the paper ("(C) 2005-2007 All
rights reserved. All material on this site is for scientifics purposes only.",
https://users.renyi.hu/~p_erdos/, read 2026-10-02); the Crossref record for DOI
10.1017/CBO9780511897184.009 (read 2026-10-07) names Cambridge University Press
as the publisher and carries the publisher's terms entry
cambridge.org/core/terms, not a Creative Commons license, and the publisher's
chapter page (read 2026-10-07) names no license; every other right reserved.

The copy read for this card is the chapter scan at the address above.

**Results.**

- Divisor series: sum_{n>=1} d(n)/t^n is irrational for every integer t>1 (Erdos
  1948, the paper's [1]); Chowla's conjecture that this holds for every rational
  t>1 stated as open.
- Erdos-Straus divisor series: If 1<a_1<a_2<... are integers then sum_n
  d(n)/(a_1 a_2 ... a_n) is irrational; conjectured to need only a_n ->
  infinity.
- Erdos-Kac: sum_n sigma_k(n)/n! is irrational for k=1 and k=2; the proof "does
  not seem to work for k>2", though perhaps a simple argument is being
  overlooked (p. 102).
- Gap criterion: If n_{k+1}-n_k -> infinity then sum_k n_k/2^{n_k} is irrational
  (display (3), p. 103); conjectured to hold under the weaker n_k/k -> infinity.
- Irrationality sequence 2^{2^k}: n_k = 2^{2^k} is an irrationality sequence (p.
  105, proved in the paper's [7]): sum_k 1/(t_k n_k) is irrational for every
  integer sequence t_k; any irrationality sequence must satisfy n_k^{1/k} ->
  infinity.
- Main new theorem: If #{a_i < x} > (1-log 2 + eps)x for all large x, then sum_n
  1/c(n) is irrational, c(n) = lcm of the a_i less than n; proved via a
  greatest-prime-factor lemma.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible source of methods, not a consumed
result. The
[[../wiki/theory/g1_tower/L601_tape_infinitude_form/_index|tape-infinitude form (L601)]]
of [[../wiki/theory/spine_potential/L527_g1_tower_kill/_index|L527]] asks
whether the 2-adic seed of every qualifying parity word has infinitely many
nonzero binary digits, and its
[[../wiki/research/g1_tower/tape_infinitude_form_l601/leads/qdiff_tschakaloff_transposition/_index|q-difference Tschakaloff lead]]
seeks non-integrality machinery in the irrationality proofs for a q-series.
The survey collects Erdős's results of this kind for real series and their
elementary methods (divisor-function growth estimates, prime-factor counting,
constructions showing that growth hypotheses cannot be dropped): the Lambert
series sum d(n)/t^n, the gap criterion for sum n_k/2^{n_k}, the
irrationality sequence 2^{2^k} and the least-common-multiple series. None of
its statements concerns a 2-adic seed, a parity word or a Collatz orbit, and
no lead or claim consumes it.
