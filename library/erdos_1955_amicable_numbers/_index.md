---
name: erdos_1955_amicable_numbers
title: "Erdős (1955): On amicable numbers"
desc: |
  Proves that the amicable numbers, the members of 2-cycles of the aliquot
  map s(n) = sigma(n) - n, have density zero, and remarks without proof that
  the method would give the same for k-cycles. Context for the cycle and
  divergence problems of the 3x+1 map: the aliquot iteration poses the same
  two orbit questions for another integer map.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:43:12Z
---

# Erdős (1955): On amicable numbers

[[_index|..]]

[[erdos_1955_amicable_numbers/conjecture_p108|conjecture_p108]]: Erdős's conjecture that for every eps > 0 the number of amicable numbers
less than n exceeds n to the power 1 - eps once n > n_0(eps), with his
remark that it is not known whether there are infinitely many.

[[erdos_1955_amicable_numbers/lemma_1|lemma_1]]: For a sequence of primes q_i whose reciprocals have divergent sum, the
integers n divisible by fewer than A of the q_i have density 0, for every
A; Erdős derives it as a special case of a theorem of Turán.

[[erdos_1955_amicable_numbers/theorem_p110|theorem_p110]]: Erdős's theorem that the set of amicable numbers, the a for which some b
satisfies sigma(a) = sigma(b) = a + b, has asymptotic density 0.

***

P. Erdős: On amicable numbers, Publ. Math. Debrecen 4 (1955), 108--111; MR
16,998h; Zentralblatt 65,27. The copy read for this card is the Rényi
Institute's Erdős archive scan, which prints no notice; the journal's site
prints the footer "© 2026, Publicationes Mathematicae, Debrecen, Hungary" and
offers volumes 1–95 as a free archive naming no license
(https://publi.math.unideb.hu/, read 2026-10-02), every other right reserved.

Erdős proves that the set of amicable numbers (a with sigma(a) = sigma(b) = a +
b for some b) has density 0, superseding Kanold's bound of density below 0.204.
Erdős states without proof that the method could show that fewer than c n / log
log log n amicable numbers lie below n, and he remarks that the true count is no
doubt o(n/(log n)^k) for every k, which the method does not seem able to reach;
he also conjectures that more than n^{1-eps} amicable numbers lie below n for
every eps > 0 and n > n_0(eps). The proof rests on several lemmas, the first
being that for a sequence of primes q_i with divergent sum of reciprocals the
density of n divisible by fewer than A of the q_i is 0 for every A, a special
case of a theorem of Turán on additive functions. Erdős also remarks, without
proof, that it would not be hard to prove by the method that for every k the
density of a with sigma_1^{(k)}(a) = a is 0, where sigma_1(a) = sigma(a) - a,
while Catalan's conjecture that the iterated sequence sigma_1^{(n)}(a) is
bounded, and whether the density of a with sigma_1^{(n)}(a) = 1 for some n
exists, seem inaccessible. A closing remark (p. 111) states that Lemmas 2 and
3 give, for every eps, density 0 for the a with sigma(b)/b < sigma(a)/a - eps
where b = sigma(a) - a, and that a more complicated argument, not given, gives
the same for sigma(b)/b > sigma(a)/a + eps, so that sigma(b)/b = sigma(a)/a +
o(1) outside a set of density 0.

Source: <https://users.renyi.hu/~p_erdos/1955-03.pdf>.

## Results

Labels and pages are those of the journal print, pp. 108--111.

- [[erdos_1955_amicable_numbers/conjecture_p108|Conjecture]]
  (p. 108): for every $\varepsilon>0$, more than $n^{1-\varepsilon}$
  amicable numbers lie below $n$ once $n>n_0(\varepsilon)$; the paper
  notes that it is not known whether there are infinitely many.
- [[erdos_1955_amicable_numbers/lemma_1|Lemma 1]]
  (p. 109): if primes $q_i$ satisfy $\sum_i1/q_i=\infty$, then for every $A$
  the integers divisible by fewer than $A$ of the $q_i$ have density 0, a
  special case of a theorem of Turán.
- [[erdos_1955_amicable_numbers/theorem_p110|Theorem]]
  (p. 110; proof pp. 110--111): the amicable numbers have density 0. The
  page also records the bound $c\,n/\log\log\log n$ and the remark on the
  iterates of $\sigma_1$ that the paper states without proof.

Lemma 2 (p. 109) and Lemma 3 (p. 110) are proof steps, stated in the
theorem's page under its dependencies.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only. The aliquot map $\sigma_1(a)=\sigma(a)-a$ is an
integer iteration with the two orbit questions the corpus tracks for the $3x+1$
map. An amicable pair is a 2-cycle of $\sigma_1$, and the remark that the method
would give density 0 to the $a$ with $\sigma_1^{(k)}(a)=a$ for every $k$ is the
aliquot counterpart of the
[[../wiki/problems/collatz/no_nontrivial_cycles/_index|no-nontrivial-cycles problem]];
Catalan's conjecture that every sequence $\sigma_1^{(n)}(a)$ is bounded, which
the paper calls inaccessible, is the counterpart of the
[[../wiki/problems/collatz/no_divergent_orbit/_index|no-divergent-orbit problem]].
The paper proves density 0 only for the amicable numbers, in its
[[erdos_1955_amicable_numbers/theorem_p110|Theorem]], and states the $k$-cycle
remark without proof. A density-zero bound on the members of cycles is far
weaker than the exclusion of cycles the corpus seeks, and the method is
multiplicative (Turán's theorem on additive functions and the distribution of
$\sigma(n)/n$), with nothing in it about the $3x+1$ map. The source is context,
not a consumed result; no lead or claim consumes it.
