---
name: chang_2003_erdos_szemeredi_problem_sum_set_product_set
title: "Chang (2003): The Erdős-Szemerédi problem on sum set and product set"
desc: |
  Shows that a finite set of positive integers with a small product set has
  a nearly maximal sum set, and pins down the growth of the least number of
  simple sums plus simple products of k positive integers. Indirect context
  for sums of distinct {2,3}-units, the terms of the cycle equation.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T18:03:01Z
---

# Chang (2003): The Erdős-Szemerédi problem on sum set and product set

[[_index|..]]

[[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_1|theorem_1]]: Chang's theorem that a small product set forces a nearly maximal sum set:
a finite set A of positive integers with fewer than α|A| products has more
than 36^(-α)|A|^2 pairwise sums and more than (2h^2-h)^(-hα)|A|^h h-fold
sums.

[[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_2|theorem_2]]: Chang's answer to the Erdős–Szemerédi conjecture on simple sums and
products: the minimum g(k) of |A[1]| + |A{1}| over k-element sets of
positive integers lies between k to the powers (1/8 - ε) log k/log log k
and (1 + ε) log k/log log k, so it exceeds every fixed power of k.

[[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_3|theorem_3]]: Chang's graph version of Theorem 1: if G contains more than δ|A|^2 pairs
of A × A and the products aa' over pairs of G take fewer than c|A| values,
then the sums a + a' over pairs of G take more than C(δ, c)|A|^2 values.

***

M.-C. Chang, *The Erdős-Szemerédi problem on sum set and product set*, Ann. of
Math. (2) 157 (2003), no. 3, 939--957, doi:10.4007/annals.2003.157.939.

Chang attacks the Erdős--Szemerédi conjecture that a finite set of positive
integers cannot have both a small sum set and a small product set. Theorem 1
goes in the reverse direction from the results that assume a small sum set
(Nathanson--Tenenbaum, Elekes--Ruzsa): for a finite set $A$ of positive
integers with $\lvert AA\rvert<\alpha\lvert A\rvert$ it gives
$\lvert A+A\rvert>36^{-\alpha}\lvert A\rvert^2$ and, for every $h$,
$\lvert hA\rvert>(2h^2-h)^{-h\alpha}\lvert A\rvert^h$. The same
machinery, with Ruzsa's Plünnecke-type inequality, settles the
Erdős--Szemerédi Conjecture 2 on
$g(k)=\min_{\lvert A\rvert=k}(\lvert A[1]\rvert+\lvert A\{1\}\rvert)$,
where $A[1]$ and $A\{1\}$ are the simple sums and simple products: Theorem 2
states that there is $\varepsilon>0$ with
$k^{(1+\varepsilon)\log k/\log\log k}>g(k)>k^{(1/8-\varepsilon)\log k/\log\log k}$,
and Section 2 proves the lower bound for every $\varepsilon$ once $k$ is
large, so $\log g(k)$ is of order $(\log k)^2/\log\log k$ and $g(k)$
exceeds every fixed power of $k$; Remark 2.1, credited to Ruzsa, raises
$1/8$ to $1/2$. Theorem 3 is a version of Theorem 1 for sums and products
restricted to a dense graph $G\subset A\times A$. The methods are $L^{2h}$
estimates for trigonometric polynomials in the spirit of Rudin, a weak form of
Freiman's theorem, and a notion of multiplicative dimension.

Source: <https://math.ucr.edu/~mcc/>. The copy read for this card is the
author's preprint ("Typeset by AMS-TEX", no journal header, nineteen pages
numbered 1--19) from the author's homepage at math.ucr.edu/~mcc, which states
no terms, and it prints no copyright or license line; the term is unstated.
Labels and pages below are the preprint's own; the journal's pagination is
939--957.

Read status: claims checked for Conjectures 1 and 2 (p. 2), Theorems 1, 2
and 3 and Remark 2.1 (pp. 4--5), the displays (2.2)--(2.5) (p. 11) and
Proposition 15 (p. 16), each read clause by clause; the proofs were read for
structure only, as each result page records. Nothing here is independently
reviewed.

## Contents

- Summary and introduction (pp. 1--5): sum and product sets, $hA$ and $A^h$
  (pp. 1--2); Conjecture 1 (Erdős--Szemerédi, p. 2): for any
  $\varepsilon>0$ and $h\in\mathbb N$ there is $k_0=k_0(\varepsilon)$ with
  $\lvert hA\cup A^h\rvert\gg\lvert A\rvert^{h-\varepsilon}$ for every
  $A\subset\mathbb N$ with $\lvert A\rvert\ge k_0$, against the trivial
  upper bound $2\binom{\lvert A\rvert+h-1}{h}$; simple sums and products
  and Conjecture 2 (p. 2); the known bounds for $h=2$ (pp. 2--3).
- [[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_1|Theorem 1]]
  (p. 4): a small product set forces a nearly maximal $h$-fold sum set.
- [[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_2|Theorem 2]]
  (p. 4), with Remark 2.1: the growth of $g(k)$, answering Conjecture 2.
- [[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_3|Theorem 3]]
  (p. 5): the restricted version along a dense graph.
- Section 1 (pp. 5--11): proof of Theorem 1 and multiplicative dimension.
- Section 2 (pp. 11--16): the lower bound of Theorem 2, Remark 2.1 and a
  sketch of proof of Theorem 3.
- Section 3 (pp. 16--18): the Erdős--Szemerédi example giving the upper
  bound of Theorem 2 (Proposition 15).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Indirect. The terms of the
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|cycle equation]]
are distinct $\{2,3\}$-units $3^{k-i}2^{q_i}$, units of the kind the
[[diophantine_s_unit|S-unit shelf]] studies. A box of such units,
$A=\{2^a3^b:0\le a,b<N\}$, has $\lvert AA\rvert<4\lvert A\rvert$, so
[[chang_2003_erdos_szemeredi_problem_sum_set_product_set/theorem_1|Theorem 1]]
gives $\lvert A+A\rvert>36^{-4}\lvert A\rvert^2$ for it: the box takes a fixed
proportion of the $\lvert A\rvert^2$ possible pairwise sums. The proof reaches
this through a bound on additive quadruples (Lemma 3 and Proposition 10), so the
paper is a possible technique for additive energy of $\{2,3\}$-units. The
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/_index|order-carrier route's exponential-sum lane]]
asks for a different count: the additive energy of $\langle2\rangle$ modulo the
cycle modulus $D=\lvert2^E-3^r\rvert$, which would bound the sums of distinct
units vanishing mod $D$. Chang counts coincidences among integers, not residues,
and bounds no number of solutions modulo $D$; the paper is context, not a
consumed result.
