---
name: erdos_1956_problems_results_additive_number_theory
title: "Erdős (1956): Problems and results in additive number theory"
desc: |
  A survey of additive problems open to probabilistic methods: it proves the
  Erdős-Moser bounds for sets with distinct subset sums, reports random thin
  bases with f(n) of order log n, and poses questions on thin additive
  complements of the primes, the squares and the powers of 2. Counting
  context for the sums of powers of 2 in the cycle equation (G0).
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T18:03:01Z
---

# Erdős (1956): Problems and results in additive number theory

[[_index|..]]

[[erdos_1956_problems_results_additive_number_theory/conjecture_13|conjecture_13]]: Erdős's conjecture that adding a basis of order k to a sequence of
Schnirelmann density alpha raises the density to at least
alpha + alpha(1-alpha)/k, beside his proved bound (12) with 2k in the
denominator and the lemma (14) behind it.

[[erdos_1956_problems_results_additive_number_theory/conjecture_p128|conjecture_p128]]: Erdős and Turán's conjecture that f(n) > 0 for all large n forces
lim sup f(n) = infinity, Erdős's stronger conjecture that a_k < ck^2 for
all k already forces it, the best known result lim sup f(n) >= 2 under
that hypothesis, and the random sequences showing that the mean-square
route (4) to the stronger conjecture fails.

[[erdos_1956_problems_results_additive_number_theory/conjecture_p136|conjecture_p136]]: Erdős's conjecture that a lacunary sequence of integers cannot be an
essential component, prompted by Linnik's essential component that is
not a basis and has fewer than n^epsilon terms up to n.

[[erdos_1956_problems_results_additive_number_theory/inequality_18|inequality_18]]: Erdős and Moser's upper bounds for g(x), the largest number of integers
up to x with distinct subset sums: the counting bound (17), the
second-moment bound 2^(g(x)-1) < 2x g(x)^(1/2) giving (18), and the open
question whether g(x) = log x/log 2 + O(1).

[[erdos_1956_problems_results_additive_number_theory/inequality_2|inequality_2]]: The Erdős–Fuchs theorem as the paper reports it: for no infinite
sequence of integers and no c > 0 does the sum of f(k) over k <= n equal
cn + o(n^{1/4}/(log n)^{1/2}), and the same holds for f' and f''.

[[erdos_1956_problems_results_additive_number_theory/inequality_6|inequality_6]]: Erdős's answer to Sidon's question through random sequences: there is a
sequence with 0 < f(n) < c log n for all large n, almost every sequence of
a suitable random model has c_2 log n < f(n) < c_3 log n for all large n,
and the paper leaves open whether f(n)/log n can tend to a nonzero limit.

[[erdos_1956_problems_results_additive_number_theory/problem_p133|problem_p133]]: Section 4's results and questions on thin complements: Lorentz's theorem
answering the Erdős–Straus conjecture, Erdős's complement of the primes
with B(x) < c(log x)^2, and the open questions on complements of the
primes, of the squares and of the powers of 2.

[[erdos_1956_problems_results_additive_number_theory/problem_p135|problem_p135]]: Erdős's minimum overlap question, whether splitting the interval (1, 4n)
into two sets of 2n integers always leaves a shift x with at least n
solutions of a_i + x = b_j; the paper notes that n/2 is easy and that
Scherk reached n(2 - sqrt 2).

[[erdos_1956_problems_results_additive_number_theory/problem_p136|problem_p136]]: Erdős's question whether some sequence that is not a basis has, for every
sequence A of density alpha and every n, a term b_i(n) with
N_n(A, A + b_i) at least n(alpha + f(alpha)), where f(alpha) > 0 for
0 < alpha < 1.

[[erdos_1956_problems_results_additive_number_theory/theorem_p127|theorem_p127]]: The results Erdős recalls in Section 1: for an infinite increasing
sequence of integers, none of the three representation counts f(n), f'(n)
and f''(n) of n as a sum of two terms is constant from some point on.

***

P. Erdős: Problems and results in additive number theory, Colloque sur la
Théorie des Nombres, Bruxelles, 1955, pp. 127--137, George Thone, Liège;
Masson and Cie, Paris, 1956 MR 18,18a; Zentralblatt 73,31.

Erdős surveys additive problems whose common thread is that they are
combinatorial and yield to probabilistic methods. Section 1 (pp. 127--129)
recalls that for f(n), the number of ordered representations n = a_i + a_j
from an increasing integer sequence, Erdős and Turán proved f(n) cannot be
eventually constant, a fact Dirac observed is trivial by parity; it gives the
generating-function argument (equation (1)) by which Dirac and Newman proved
the same for f'(n), where each solution counts once, and records that Dirac's
conjecture for f''(n), where only solutions with i not equal to j count, was
proved by Fuchs and Erdős. On p. 128 it states the Erdős-Turán conjecture that
if f(n) > 0 for all sufficiently large n then lim sup f(n) = infinity, reports
it unproved and 'very difficult', and states the stronger conjecture that
a_k < c k^2 for all k already forces lim sup f(n) = infinity, under which
hypothesis the best result proved is lim sup f(n) >= 2. It records the
Erdős-Fuchs theorem (2), that sum_{k<=n} f(k) = cn + o(n^{1/4} (log n)^{-1/2})
is impossible for c > 0, also for f' and f'', and compares it with the
Hardy-Landau lattice-point theorem (3). Random sequences with n chosen with
probability alpha n^{-1/2} show that the mean-square route (4) to the stronger
conjecture fails.

Section 2 (pp. 129--132) answers Sidon's question with random sequences: with
n chosen with probability c_1 (log n/n)^{1/2}, c_1 > (2/pi)^{1/2}, almost every
sequence has c_2 log n < f(n) < c_3 log n for large n ((5), (6)) and
f(n) ~ (c_1^2 pi/2) log n outside a set of density 0 ((7)); whether some
sequence has f(n)/log n tending to a nonzero limit is left open. The analogue
(8) for sums of k terms is stated, and the paper cannot decide for any k >= 2
whether f_k(n) > 0 for all large n is possible with f_k(n)/log n -> 0.
Section 3 (p. 132) recalls Erdős and Turán's results on B_2 sequences.
Section 4 (pp. 132--134) reports Lorentz's proof of the Erdős-Straus
conjecture on density-zero additive complements, Erdős's complement of the
primes with B(x) < c(log x)^2, and open questions on thin complements of the
primes, the squares and the powers of 2. Section 5
(pp. 134--136) concerns Schnirelmann density: Erdős's bound (12) for adding a
basis of order k, his conjecture (13) with k in place of 2k, the minimum
overlap question, the conjecture that a lacunary sequence is not an essential
component, and a question on non-bases with a good translate. Section 6
(pp. 136--137) poses the Erdős-Moser problem: g(x) is the largest k for which
some integers a_1 < ... < a_k <= x have all 2^k - 1 nonempty subset sums
different. Counting gives (17), g(x) < log x/log 2 + (1 + o(1)) log log
x/log 2; a second-moment argument about the mean A/2 of the subset sums gives
2^(g(x)-1) < 2x g(x)^(1/2) and hence (18), g(x) < log x/log 2 + (1 + o(1))
log log x/(2 log 2); and the paper cannot decide whether g(x) = log x/log 2 +
O(1).

Source: <https://users.renyi.hu/~p_erdos/1956-17.pdf>. No notice is printed in
the file; the hosting archive's site footer speaks for the site, not the paper
(https://users.renyi.hu/~p_erdos/, read 2026-10-02: "(C) 2005-2007 All rights
reserved. All material on this site is for scientifics purposes only."); the
1956 colloquium volume has no online publisher edition, so no publisher's page
was consulted, and no Crossref license is recorded; the term is unstated.

**Results.**

- [[erdos_1956_problems_results_additive_number_theory/theorem_p127|Theorem]] (pp. 127--128): f(n), f'(n) and f''(n) are not
  constant from some point on.
- [[erdos_1956_problems_results_additive_number_theory/conjecture_p128|Conjectures]] (p. 128): the Erdős-Turán conjecture, the
  stronger conjecture under a_k < ck^2 with the known bound lim sup f(n) >= 2,
  and the failure of the mean-square route (4).
- [[erdos_1956_problems_results_additive_number_theory/inequality_2|Inequality (2)]] (p. 128): the Erdős-Fuchs theorem.
- [[erdos_1956_problems_results_additive_number_theory/inequality_6|Inequalities (5)-(8)]] (pp. 129--132): random thin bases
  with c_2 log n < f(n) < c_3 log n, and the open limit question.
- [[erdos_1956_problems_results_additive_number_theory/problem_p133|Problems]] (pp. 132--134): thin additive complements of
  arbitrary sequences, the primes, the squares and the powers of 2.
- [[erdos_1956_problems_results_additive_number_theory/conjecture_13|Conjecture (13)]] (p. 135): with Erdős's bound (12) and
  the lemma (14).
- [[erdos_1956_problems_results_additive_number_theory/problem_p135|Problem]] (p. 135): the minimum overlap question.
- [[erdos_1956_problems_results_additive_number_theory/conjecture_p136|Conjecture]] (p. 136): a lacunary sequence is not an
  essential component.
- [[erdos_1956_problems_results_additive_number_theory/problem_p136|Problem]] (p. 136): a non-basis with a good translate for
  every sequence of density alpha.
- [[erdos_1956_problems_results_additive_number_theory/inequality_18|Inequalities (17) and (18)]] (pp. 136--137): the
  Erdős-Moser bounds for distinct subset sums.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only. The cycle equation of
[[../wiki/theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2]] writes
a cycle's numerator as rho = sum_i 3^(k-i) 2^(q_i), a sum of distinct powers
of 2 weighted by powers of 3, and
[[../wiki/theory/g0_cycles/L120_achievable_set_parametrization/_index|L120]]
gives the achievable set at a rung exactly as the sums sum_t M_t 2^(u_t) over
the valid displacements u. The paper's counting arguments for sums built from
powers of 2 are elementary templates for such sets: the Erdős-Moser bounds
(17) and (18) of
[[erdos_1956_problems_results_additive_number_theory/inequality_18|Section 6]]
weigh the number of subsets against the length of the range their sums fill,
and the questions on
[[erdos_1956_problems_results_additive_number_theory/problem_p133|complements of the powers of 2]]
ask how thin a set B can be when every integer is of the form 2^k + b: the
paper notes B(x) >= x log 2/log x and cannot prove that some such B has
lim inf B(x) log x/x < infinity. The paper says nothing about weights that are
powers of 3, about the increasing exponents of a parity word or about
divisibility by 2^n - 3^k, so no statement transfers and no claim consumes
it.
