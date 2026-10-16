---
name: harris_2016_lopsidependency_moser_tardos
title: "Harris (2016): Lopsidependency in the Moser–Tardos framework"
desc: |
  Harris's lopsided-dependency extension of the Moser–Tardos framework: an
  orderable-set criterion under which the resampling algorithm terminates,
  with expected resampling bounds, a parallel version, and SAT and Ramsey
  applications; a possible route to a constructive form of Peres–Schlag's
  local-lemma avoidance multiplier, context for Mahler's 3/2 problem.
tags: []
sources: []
license: reserved
created: 2026-09-06T00:03:55Z
updated: 2026-10-08T18:28:39Z
---

# Harris (2016): Lopsidependency in the Moser–Tardos framework

[[_index|..]]

[[harris_2016_lopsidependency_moser_tardos/theorem_1_2|theorem_1_2]]: Harris's main criterion: in the variable-assignment setting, if weights
mu(B) >= 0 satisfy mu(B) >= P(B) times the sum, over sets Y of bad events
orderable to B, of the product of mu over Y, then the Moser-Tardos
algorithm terminates with probability 1 and resamples each bad event B at
most mu(B) times in expectation.

[[harris_2016_lopsidependency_moser_tardos/theorem_1_3|theorem_1_3]]: Harris's parallel result: if the orderable-set criterion holds with a
factor 1+epsilon and every bad event has size at most M, a new parallel
resampling algorithm terminates with high probability in time
epsilon^{-1} M (log W)(log^{O(1)} n)(M + log^{O(1)} m) on (nm)^{O(1)}
processors, W the sum of the weights; Theorem 3.9 (p. 16) is the precise
form.

[[harris_2016_lopsidependency_moser_tardos/theorem_4_1|theorem_4_1]]: Harris's bound for SAT with bounded variable occurrences: if every clause
has at least k variables and every variable occurs in at most
L <= 2^{k+1}(1-1/k)^k/(k-1) - 2/k clauses, the instance is satisfiable and
the Moser-Tardos algorithm finds a satisfying assignment in polynomial
time, with a parallel version under a 1+epsilon slack.

[[harris_2016_lopsidependency_moser_tardos/theorem_4_5|theorem_4_5]]: Harris's off-diagonal Ramsey application: for n <= (t/log t)^{(s+1)/2}
(c_s - o(1)), with an explicit constant c_s, a serial randomized algorithm
running in time n^{s/4+O(1)}, and for constant s a parallel one, produce a
red-blue colouring of the edges of K_n with no red K_s and no blue K_t,
except with failure probability n^{-Omega(1)}; Theorem 4.4 bounds the
final distribution of the Moser-Tardos algorithm.

***

David G. Harris, “Lopsidependency in the Moser–Tardos framework: Beyond
the lopsided Lovász local lemma,” *ACM Transactions on Algorithms* 13 (2017),
no. 1, Article 17, 26 pp. (online December 2016),
[DOI](https://doi.org/10.1145/3015762).  The copy read for
this card is [arXiv:1610.02420v4](https://arxiv.org/abs/1610.02420v4), dated
1 December 2016. The arXiv record names arXiv's non-exclusive distribution
license (arXiv:1610.02420), every other right reserved.

For a variable-assignment event \(E\), a set \(Y\) of bad events is orderable
to \(E\) if either \(Y=\{E\}\), or \(Y=\{B_1,\ldots,B_s\}\) has an ordering
such that for each \(i\) there is \(z_i\in E\) with \(z_i\sim B_i\), while
\(z_i\not\sim B_1,\ldots,z_i\not\sim B_{i-1}\).  The empty set is also
orderable.  Theorem 1.2 (rendered PDF p. 4) states that, in the
variable-assignment setting, if \(\mu:\mathcal B\to[0,\infty)\) satisfies
$$
\mu(B)\geq\Pr_\Omega(B)
\sum_{Y\ {\rm orderable\ to}\ B}\prod_{B'\in Y}\mu(B')
\quad\text{for every }B\in\mathcal B,
$$
then the Moser–Tardos procedure terminates with probability one and the
expected number of resamplings of \(B\) is at most \(\mu(B)\).

**Results.**

- [[harris_2016_lopsidependency_moser_tardos/theorem_1_2|Theorem 1.2]]
  (p. 4): the orderable-set criterion above, with Definition 1.1 (p. 3).
- [[harris_2016_lopsidependency_moser_tardos/theorem_1_3|Theorem 1.3]]
  (p. 5): with a factor \(1+\epsilon\) in the criterion and bad events of
  size at most \(M\), a new parallel algorithm terminates with high
  probability in time
  \(\epsilon^{-1}M(\log W)(\log^{O(1)}n)(M+\log^{O(1)}m)\) on
  \((nm)^{O(1)}\) processors, \(W=\sum_B\mu(B)\); its precise form is
  Theorem 3.9 (p. 16).
- [[harris_2016_lopsidependency_moser_tardos/theorem_4_1|Theorem 4.1]]
  (pp. 16 to 17): a SAT instance with at least \(k\) variables per clause
  and each variable in at most
  \(L\le2^{k+1}(1-1/k)^k/(k-1)-2/k\) clauses is satisfiable.
- [[harris_2016_lopsidependency_moser_tardos/theorem_4_5|Theorem 4.5]]
  (p. 20): randomized serial and parallel algorithms for red-blue colourings
  of \(K_n\) with no red \(K_s\) and no blue \(K_t\), for
  \(n\le(t/\log t)^{(s+1)/2}(c_s-o(1))\), with Theorem 4.4 (p. 20).

The paper also derives, without a numbered statement, the hypergraph
colouring criterion \(L\le c^k(1-1/k)^{k-1}/(k(c-1))\) for \(c\)-colouring
a \(k\)-uniform hypergraph with each vertex in at most \(L\) edges
(Section 4.2, p. 18, obtained from its condition (6) by bounding the
right-hand side),
Theorem 4.2 (p. 19) on dominating independent sets for a second Hamiltonian
cycle in \(k\)-regular graphs, \(k\ge43\), and Proposition 4.3 (p. 19) on
independent transversals when \(b\ge4\Delta-1\).

Read status: claims checked for the results linked above, read clause by
clause on the print; proofs followed for structure only. Nothing here is
independently reviewed.

This is a method source for algorithmic local-lemma and set-system work.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique, not a consumed result.
[[peres_schlag_2010_lacunary_sequences/theorem_1_1|Peres–Schlag's Theorem 1.1]]
proves by a Lovász local lemma existence argument that every lacunary sequence
of positive integers has a real multiplier keeping all its terms a uniform
distance from the integers, and
[[peres_schlag_2010_lacunary_sequences/_index|its card]]
reads it as an adversarial model for Collatz arguments that expect exponential
spacing alone to force visits to a forbidden window.
[[harris_2016_lopsidependency_moser_tardos/theorem_1_2|Theorem 1.2]]
gives a criterion under which the Moser–Tardos resampling algorithm finds an
assignment avoiding every bad event, with expected resampling counts, so it
could make such an avoidance argument constructive. It applies only in the
variable-assignment setting, where the variables are drawn independently and
each bad event is a conjunction of values of finitely many of them; this card
does not check that the Peres–Schlag events fit that setting, and an algorithm
for the multiplier would not select the multiplier that an integer Collatz
orbit prescribes.
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2 problem]]
asks for a real x keeping every x (3/2)^n in [0, 1/2) modulo 1, an avoidance
condition of the same shape for a lacunary sequence that is not integral;
neither source addresses it. No claim or lead cites the source.
