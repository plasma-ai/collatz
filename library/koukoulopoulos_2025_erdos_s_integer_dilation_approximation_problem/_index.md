---
name: koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem
title: "Koukoulopoulos–Lamzouri–Lichtman (2025): Erdős's integer dilation approximation problem and GCD graphs"
desc: |
  A discrete set of positive reals with positive upper logarithmic density
  has, for every epsilon > 0, distinct alpha, beta and an integer n >= 1
  with |n alpha - beta| < epsilon, resolving Erdős's 1948 problem under his
  second hypothesis through the GCD graphs of the Duffin-Schaeffer proof. A
  possible technique for the rational-approximation shelf.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T17:41:31Z
---

# Koukoulopoulos–Lamzouri–Lichtman (2025): Erdős's integer dilation approximation problem and GCD graphs

[[_index|..]]

[[koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1|theorem_1]]: Koukoulopoulos, Lamzouri and Lichtman's theorem that a discrete set of
positive reals with positive upper logarithmic density has, for every
epsilon > 0, distinct elements alpha, beta and a positive integer n with
|n alpha - beta| < epsilon.

[[koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_4_1|theorem_4_1]]: Koukoulopoulos, Lamzouri and Lichtman's weighted refinement of Behrend's
theorem, bounding the sum of f(a)/a over a primitive set in a range
[z/y, z] for a multiplicative f with 0 <= f <= tau_k.

***

Dimitris Koukoulopoulos, Youness Lamzouri, Jared Duker Lichtman, Erdős's integer
dilation approximation problem and GCD graphs. arXiv:2502.09539v1 (13 February
2025); labels and pages on the result pages are those of this version. The
arXiv record names arXiv's non-exclusive distribution license
(arXiv:2502.09539), every other right reserved.

The authors resolve Erdos's integer dilation approximation problem from 1948 in
the case of his second hypothesis. Theorem 1 states that if A is a discrete
subset of the positive reals with limsup_{x to infinity} (1/log x) sum over
alpha in A cap [1,x] of 1/alpha > 0, then for every epsilon > 0 there exist
distinct alpha, beta in A and a positive integer n with |n alpha - beta| <
epsilon; a short remark upgrades this to infinitely many such pairs by removing
found pairs and reapplying the theorem. The proof rests on the machinery of GCD
graphs introduced by Koukoulopoulos and Maynard for the Duffin-Schaeffer
conjecture, combined with a structure-versus-randomness dichotomy. The
introduction places the result against Erdos's contrapositive formulation and
the theory of primitive sets (Besicovitch's upper density 1/2 - epsilon
examples, the Behrend and Erdos logarithmic-density-zero theorems, the
Ahlswede-Khachatrian-Sarkozy refinement) and against Haight's 1988 work,
which proved Theorem 1 in the special case where all ratios alpha/beta of
distinct elements are irrational. A footnote records Erdos's 1997 prize offer
for settling the problem. The paper does not treat Erdos's other
condition, the divergence of sum_{alpha in A, alpha >= 2} 1/(alpha log alpha).

Source: <https://arxiv.org/abs/2502.09539v1>.

**Results.**

- [[koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_1|Theorem 1]]
  (p. 2): if A is discrete in R_{>0} with limsup (1/log x) sum_{alpha in A
  cap [1,x]} 1/alpha > 0, then for every epsilon > 0 there are distinct alpha,
  beta in A and a positive integer n with |n alpha - beta| < epsilon; the
  Remark after it (p. 2) gives infinitely many such pairs, by reapplying the
  theorem to A minus the pairs already found.
- [[koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/theorem_4_1|Theorem 4.1]]
  (p. 22): for z >= y >= 2, a primitive set A of positive integers and a
  multiplicative f with 0 <= f <= tau_k, the sum of f(a)/a over a in A cap
  [z/y,z] is <<_k (log y)/sqrt(L+1) exp(sum_{p <= z} (f(p)-1)/p), where
  L = sum_{p <= y} f(p)/p; a refinement of Behrend's theorem used in the proof
  of Theorem 1.
- Method: GCD graphs, developed by Koukoulopoulos and Maynard for the
  Duffin-Schaeffer conjecture, in a structure-versus-randomness framework.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** A possible technique for
[[diophantine_rational_approximation|the rational-approximation shelf]], not a
consumed result. Theorem 1 finds, in any discrete set of positive reals with
positive upper logarithmic density, distinct elements $\alpha,\beta$ and an
integer $n\ge1$ with $|n\alpha-\beta|<\varepsilon$, and its proof adapts the
GCD graphs of Koukoulopoulos and Maynard's proof of the Duffin–Schaeffer
conjecture. The shelf collects effective approximation statements about
specific numbers, such as the distance of $(3/2)^k$ from the integers, and
[[../wiki/theory/g1_tower/_index|the G1 tower area]] needs an effective
irrationality measure for $\log_2 3$. The paper's statements are qualitative
and concern dense sets: they bound the approximation of no specific number. No
lead or claim consumes it, and no verdict changes.
