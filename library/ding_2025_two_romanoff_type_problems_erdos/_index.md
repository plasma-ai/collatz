---
name: ding_2025_two_romanoff_type_problems_erdos
title: "Ding (2025): On two Romanoff type problems of Erdős"
desc: |
  For almost all real y > 1, the primes plus the integer parts of the powers
  of y have positive lower density, with a bound of the right order, via
  Koksma's metric theorem and equidistribution of floor(y^k) in residue
  classes. Context for fractional parts of powers and Mahler's 3/2 problem.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Ding (2025): On two Romanoff type problems of Erdős

[[_index|..]]

[[ding_2025_two_romanoff_type_problems_erdos/ding_2025_two_romanoff_type_problems_erdos.pdf|ding_2025_two_romanoff_type_problems_erdos.pdf]]: ...

***

Yuchen Ding, On two Romanoff type problems of Erdős. arXiv:2503.22700 (2025).
The arXiv record (https://arxiv.org/abs/2503.22700, read 2026-10-02) names the
Creative Commons Attribution 4.0 license.

**Editions.** The held PDF and its transcription are arXiv:2503.22700v4 of 17
August 2026, which already carries the present title; the summary and the
labels below are v4's. The fifth version, of 10 September 2026, is not held;
its abstract, pp. 1--5 and Section 4 (pp. 15--17) were read for this note. It
strengthens Theorem 1.2 (p. 3): the set S_phi has positive lower density, by
Ballot and Luca's Romanoff-type theorem for linear recurrences (Acta Arith.
161 (2013), 33--46, Theorem 1) applied to the odd-indexed Lucas numbers
L_{2j+1} = floor(phi^{2j+1}) (p. 16), and upper density at most 1937/1938,
with the v4 covering bound x/1938 - O(log x) on the complement kept. It adds
a new Theorem 1.4 (p. 3): for almost every a > 1 and every eta > 0, at least
x^{1-eta} integers n <= x lie outside S_a for all large x. v4's squarefree
Theorem 1.4 becomes Theorem 1.5 (p. 5), which adds the bound
<< x (log log x)^{1+eps} / log x for sums of a squarefree integer and two
integer parts floor(a^m) + floor(a^l) with m < l.

Erdos and Kalmar asked whether S_y = {p + floor(y^k) : p prime, k in N} has
positive lower asymptotic density for every real y > 1. Theorem 1.1 proves this
for Lebesgue almost all y > 1, with the explicit bound delta_y >= 1/(log y + 9
C_0 / pi^2) for an absolute constant C_0, and the paper notes via the prime
number theorem that the order 1/log y is best possible as y -> infinity. Theorem
1.2 shows the conclusion cannot be upgraded to density one in general: for the
golden ratio phi, the count of n <= x not of the form p + floor(phi^k) is at
least x/1938 - O(log x), proved using covering congruences for Lucas numbers;
Conjecture 1.3 asks whether such bases exist arbitrarily close to 1. Theorem 1.4
treats the squarefree analog of an Erdos problem, showing that for almost all
a > 1 and every eps > 0 the number of n <= x not of the form q + floor(a^m) with
q squarefree is << x (log log x)^{1+eps} / sqrt(log x), so almost all integers
are so representable. The method combines Romanoff-type sieve weights, Koksma's
theorem that y^k is uniformly distributed mod 1 for almost all y, and
exponential-sum estimates giving equidistribution of floor(y^k) in residue
classes; exact asymptotics for the Romanoff weight over pairwise differences of
floor(y^k), unrestricted and over even differences, are also proved.

Source: <https://arxiv.org/abs/2503.22700v4>.

**Results.**

- Theorem 1.1: For almost all y > 1, the lower density of S_y = {p + floor(y^k)}
  is at least 1/(log y + 9C_0/pi^2), so S_y has positive lower density; the
  order 1/log y is optimal.
- Theorem 1.2: For the golden ratio phi, at least x/1938 - O(log x) integers n
  <= x are not of the form p + floor(phi^k), via covering congruences for Lucas
  numbers.
- Conjecture 1.3: Conjectures that bases a arbitrarily close to 1 exist for
  which the n avoiding P + {floor(a^m)} have positive lower density.
- Theorem 1.4: For almost all a > 1 and every eps > 0, #{n <= x : n not in Q +
  {floor(a^m)}} << x (log log x)^{1+eps} / sqrt(log x), Q the squarefree
  integers.
- Lemma 3.5: For almost all y > 1, #{1 <= k <= K : floor(y^k) = r mod q} =
  K/q + o(K) for every q >= 1 and every 0 <= r < q.

## Bears on

**Bears on.** Context, not a consumed result.
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's 3/2 problem]]
asks whether some x > 0 keeps every fractional part of x (3/2)^n in
[0, 1/2). The paper's equidistribution input is metric in the base: Koksma's
theorem that y^k is uniformly distributed mod 1 for almost all y > 1, and its
residue-class version, Lemma 3.5, that for almost all y > 1 the integer parts
floor(y^k) fall into each residue class mod q with frequency 1/q. These
almost-all statements describe a typical base. They say nothing about the
fixed base 3/2 or about a chosen multiplier x, so they are context for the
fractional parts of x alpha^n and not a tool for the problem. No lead or
claim consumes the source.
