---
name: konyagin_2007_two_s_unit_equations_many_solutions
title: "Konyagin–Soundararajan (2007): Two S-unit equations with many solutions"
desc: |
  For every positive beta < 2 - sqrt 2, arbitrarily large sets S of s primes
  for which a + b = c has at least exp(s^beta) coprime S-unit solutions, and
  sets for which a + 1 = c has at least exp(s^{1/16}): a step beyond the
  Erdős–Stewart–Tijdeman many-solutions bound, context for the corpus's
  S-unit counting routes on cycles and tower divergence.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T18:03:01Z
---

# Konyagin–Soundararajan (2007): Two S-unit equations with many solutions

[[_index|..]]

[[konyagin_2007_two_s_unit_equations_many_solutions/theorem_1|theorem_1]]: Konyagin and Soundararajan's construction, for every positive beta below
2 - sqrt 2, of arbitrarily large sets S of s primes for which the S-unit
equation a + b = c has at least exp(s^beta) coprime solutions.

[[konyagin_2007_two_s_unit_equations_many_solutions/theorem_2|theorem_2]]: Konyagin and Soundararajan's construction of arbitrarily large sets S of
s primes for which a + 1 = c has at least exp(s^{1/16}) solutions with
every prime factor of ac in S, in the stronger form of arbitrarily large
N with at least exp((log N)^{1/16}) divisors d such that d(d+1) divides N.

***

Sergei Konyagin, Kannan Soundararajan, Two S-unit equations with many solutions.
Journal of Number Theory 124 (2007), 193-199, doi:10.1016/j.jnt.2006.07.017.
arXiv:math/0604453. The arXiv record carries no license field, so arXiv's
assumed license applies (arXiv:math/0604453), every other right reserved.

Konyagin and Soundararajan exhibit large prime sets S making two S-unit
equations unusually rich in solutions. Theorem 1 shows that for any positive
beta < 2 - sqrt(2) there are arbitrarily large sets S of s primes for which a +
b = c has at least exp(s^beta) coprime solutions with all prime factors of abc
in S, improving the exp((4-eps) sqrt(s/log s)) construction of Erdős, Stewart
and Tijdeman. Theorem 2 treats the much more restrictive a + 1 = c and produces
arbitrarily large S with at least exp(s^{1/16}) solutions, and in the stronger
form arbitrarily large N with #{d : d(d+1) | N} >= exp((log N)^{1/16}),
advancing a line of Erdős and Hall. The proof of Theorem 1 is a counting
argument: squarefree numbers with prescribed numbers of prime factors in dyadic
ranges, Cauchy-Schwarz on residue classes mod m to force many congruent pairs.
The authors also guess that a + 1 = c has at most exp(s^{1/2+eps}) solutions,
noting nothing substantially better than Evertse's exp(4s+6) upper bound is
known.

Source: <https://arxiv.org/abs/math/0604453v1>.

**Results.**

- [[konyagin_2007_two_s_unit_equations_many_solutions/theorem_1|Theorem 1]]
  (p. 1): For any positive beta < 2 - sqrt(2) there exist arbitrarily large
  sets S of s primes such that a + b = c has at least exp(s^beta) coprime
  solutions with all prime factors of abc in S.
- [[konyagin_2007_two_s_unit_equations_many_solutions/theorem_2|Theorem 2]]
  (p. 1): There exist arbitrarily large sets S of s primes with at least
  exp(s^{1/16}) solutions of a + 1 = c with all prime factors of ac in S; in the
  stronger form, arbitrarily large N with #{d : d(d+1) | N} >= exp((log
  N)^{1/16}). The page also records the authors' guess (p. 2) that for any set
  S of s primes, a + 1 = c has at most exp(s^{1/2+eps}) solutions.

The copy read for this card is the arXiv version, arXiv:math/0604453v1, and the
result pages cite its page numbers (pp. 1-6).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context only; no claim or lead consumes the paper. Theorem 1
continues the many-solutions line of
[[erdos_stewart_tijdeman_1988_many_solutions/_index|Erdős–Stewart–Tijdeman (1988)]],
whose Theorem 4 gives a chosen set of s primes with at least
exp((4 - eps)(s/log s)^{1/2}) coprime solutions of x + y = z; Theorem 1 raises
the count to exp(s^beta) for every positive beta < 2 - sqrt 2, a count
superpolynomial in s. Two corpus pages weigh S-unit solution counts against a
Collatz question. On the cycle question,
[[../wiki/research/g0_cycles/real_relaxation_barrier_l5/doors/s_unit_subspace_recast/_index|the walled S-unit/subspace recast door]]
of the [[../wiki/theory/g0_cycles/_index|g0_cycles area]] plays
nondegenerate-solution counts against the admissible position sets and walls
the route: the unknown cycle minimum is neither an S-unit nor a fixed
coefficient, and a count cannot reach emptiness. On the tower side, the route
note of
[[../wiki/research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|L527's break_ledger_rate door]]
judges that its density-form rate law cannot come from S-unit solution
counting, which would need a count polynomial in the rank, and cites
superpolynomial-in-s lower-bound families for the two-term equation from this
lineage; Theorem 1 is such a family. Both theorems construct a chosen set S
with s large. They say nothing about the fixed group generated by 2 and 3 in
which the cycle equation's monomials lie, and they change no verdict there.
