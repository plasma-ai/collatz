---
name: cambie_2025_proving_it_is_impossible_erdos_problem
title: "Cambie (2025): Proving it is impossible; on Erdős problem #278"
desc: |
  Argues that the minimum density of integers left uncovered by congruences
  with given moduli has no general closed formula: for the moduli 3 and 3p,
  p in a set of primes, it is a knapsack problem over two-part partitions
  with products of (1 - 1/p), hard by Chvatal's theorem. Context for the
  product unions over prime partitions in L527's odd-frame relaxation lead.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Cambie (2025): Proving it is impossible; on Erdős problem #278

[[_index|..]]

[[cambie_2025_proving_it_is_impossible_erdos_problem/cambie_2025_proving_it_is_impossible_erdos_problem.pdf|cambie_2025_proving_it_is_impossible_erdos_problem.pdf]]: ...

***

Stijn Cambie, Proving it is impossible; on Erdős problem #278. arXiv preprint
(2025). arXiv:2508.18270. The arXiv record (https://arxiv.org/abs/2508.18270,
read 2026-10-02) names the Creative Commons Attribution 4.0 license. The copy
read for this card is arXiv v1 (August 25, 2025); arXiv also lists a v2 (August
17, 2026), which was not compared.

This short note argues that the open half of an Erdős question, asking for the
minimum density of integers left uncovered by congruences a_i mod n_i for given
moduli, admits no single closed-form answer. Cambie takes moduli of the form {3}
union {3p : p in P} and shows by the Chinese remainder theorem that the
uncovered density is (1/3)(prod_{P_1}(1 - 1/p) + prod_{P_2}(1 - 1/p)) over
partitions P = P_1 union P_2, so minimizing it is exactly a knapsack problem
with weights -log(1 - 1/p) and bound -(1/2) sum_P log(1 - 1/p). Cambie then
shows the answer depends sensitively on the small modulus and that the formula
for pairwise gcd equal to a prime q depends on q, so different non-equivalent
formulas arise for different structures of the moduli; and for a set of n very
large primes whose weights differ by at most a factor of 2 Cambie builds
integer weights from them that satisfy Chvatal's four conditions, so that the
resulting knapsack instances are hard for recursive algorithms (Chvatal's
Theorem 1). The argument is informal but real mathematics; the note also
asserts, without separate argument, that greedy approaches do not solve the
problem. It records that the complementary worst-case question (all a_i equal)
was settled by Simpson.
There are no numbered theorems in the paper.

Source: <https://arxiv.org/abs/2508.18270v1>.

**Results.**

- Section 1: For moduli 3, 3p, 3p_3, ..., 3p_r the minimal uncovered density
  depends sensitively on p, so no single formula in n_1,...,n_r can express it.
- Formula for common prime gcd: If all n_i = q b_i with pairwise gcd q and
  the b_i primes forming the set P, the minimum uncovered density is (1/q) min
  over q-partitions of P of sum_j prod_{b in P_j} (1 - 1/b) - an expression
  depending on q and on this special structure.
- Knapsack reduction: Minimization reduces to a knapsack instance with weights
  -log(1 - 1/p). When P consists of n very large primes whose weights differ by
  at most a factor of 2, integer weights a_i = c floor(w_i x), plus 1 for the
  smaller half, satisfy Chvatal's four conditions (a)-(d), so by Chvatal's
  Theorem 1 the instance is hard for recursive algorithms (Section 2).

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. The
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/odd_frame_periodic_relaxation/_index|odd-frame periodic relaxation lead]]
on L527's tower front carries a received covering-system object at odd
moduli: it splits the owned primes of its frame into two sets F1 and F2,
forms the product unions U(F) = 1 - prod_{q in F} (1 - q/(q-1)^2), and
compares each with the fiber demand d0(L) of a frame functional; its
evidence sweeps all 4096 subsets of the owned primes to show that the received
demand is neither the product union nor the complement product of any of
them. Cambie's uncovered density has the same shape, a sum over a two-part
partition of a set of primes of products of (1 - 1/p), and the note turns its
minimization into a knapsack problem with weights -log(1 - 1/p), hard for
recursive algorithms on suitable sets of large primes. It is a possible
technique for reading such a partition choice as a knapsack instance, and a
reason not to expect a closed formula for such minima in general. It does not
touch the lead's semantics, its capacity functional or the value of d0(L), and
its masses are 1/p where the lead's are q/(q-1)^2. No claim or lead cites the
source.
