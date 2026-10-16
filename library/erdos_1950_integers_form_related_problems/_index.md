---
name: erdos_1950_integers_form_related_problems
title: "Erdős (1950): On integers of the form 2^k + p and some related problems"
desc: |
  The number f(n) of representations n = 2^k + p exceeds c log log n
  infinitely often and has every moment bounded on average, and a covering
  system for the exponents, built from the orders of 2 modulo six primes,
  gives a progression of odd numbers with no such term. Context for
  covering-congruence arguments against the cycle demand; not consumed.
tags: []
sources: []
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-10-08T16:16:06Z
---

# Erdős (1950): On integers of the form 2^k + p and some related problems

[[_index|..]]

[[erdos_1950_integers_form_related_problems/conjecture_p115|conjecture_p115]]: The three unsolved problems Erdős poses after the proof of Theorem 1: that
the number f(n) of representations n = 2^k + p is o(log n), that 105 is the
largest n for which every n - 2^k is prime, and that any set of more than
log n integers up to n gives some m more than c representations m = p + a_i.

[[erdos_1950_integers_form_related_problems/conjecture_p120|conjecture_p120]]: Erdős's conjecture that for every c there is a covering system with
distinct moduli all exceeding c, the origin of the minimum modulus
problem, with the consequence he draws from it for integers 2^k + u where u
has few prime factors.

[[erdos_1950_integers_form_related_problems/theorem_1|theorem_1]]: Erdős's answer to a question of Turán: the number f(n) of representations
of n as a power of 2 plus a prime has infinite limit superior, and exceeds
c log log n for infinitely many n.

[[erdos_1950_integers_form_related_problems/theorem_2|theorem_2]]: Erdős's extension of Romanoff's second-moment bound: for every k the
average of f(n)^k over n up to x has finite limit superior, where f(n)
counts the representations n = 2^k + p.

[[erdos_1950_integers_form_related_problems/theorem_3|theorem_3]]: Erdős's answer to a question of Romanoff: some arithmetic progression of
odd numbers has no term of the form 2^k + p, proved with the covering
system 0 (mod 2), 0 (mod 3), 1 (mod 4), 3 (mod 8), 7 (mod 12), 23 (mod 24).

[[erdos_1950_integers_form_related_problems/theorem_4|theorem_4]]: Erdős's generalization of Romanoff's theorem: for an increasing sequence
with a_k dividing a_{k+1}, the integers p + a_k have positive density if
and only if log a_k / k has finite limit superior and the sums of 1/d over
the divisors d of a_i are bounded.

***

P. Erdős: On integers of the form $2^k + p$ and some related problems, Summa
Brasil. Math. 2 (1950), 113--123 MR 13,437i; Zentralblatt 41,368. No notice is
printed in the file (the fascicle cover and pp. 1--2 and 13--14 carry no
copyright or license line); the hosting archive's site footer speaks for the
site, not the paper (https://users.renyi.hu/~p_erdos/, read 2026-10-02, prints
"(C) 2005-2007 All rights reserved. All material on this site is for scientifics
purposes only."); the journal is defunct and has no publisher page, so none was
consulted, and no Crossref license is recorded; the term is unstated.

With f(n) the number of representations n = 2^k + p, Theorem 1 answers a
question of Turan by showing limsup f(n) = infinity, in fact f(n) > c log log n
for infinitely many n, and Theorem 2 shows every moment stays bounded: limsup
(1/x) sum_{n<=x} f^k(n) < infinity for each k, extending Romanoff's k = 2
result. Theorem 3, answering Romanoff, produces an arithmetic progression of odd
numbers containing no integer 2^k + p; its proof (p. 119) uses the covering
system 0 mod 2, 0 mod 3, 1 mod 4, 3 mod 8, 7 mod 12, 23 mod 24 for the exponent
k, so that for x in suitable residue classes x - 2^k is always divisible by one
of 3, 5, 7, 13, 17, 241. Theorem 4 characterizes when an increasing sequence
with a_k dividing a_{k+1} has p + a_k of positive density: the necessary and sufficient conditions
are limsup (log a_k)/k < infinity together with sum_{d | a_i} 1/d < c_5, which
the paper's convention on constants makes a bound uniform in i; it generalizes
Romanoff's theorem. The proofs use Brun's sieve, Rodosskii's
prime-in-progressions estimate and a Schnirelmann bound on prime differences.
Among the unsolved problems it discusses, the paper conjectures f(n) = o(log
n), that 105 is the largest n with every n - 2^k (1 <= k < log n/log 2) prime,
and a generalization of Theorem 1 to any set of more than log n integers up to
n (p. 115), and that
covering systems with distinct moduli all larger than any given c exist (p.
120).

Source: <https://users.renyi.hu/~p_erdos/1950-07.pdf>.

**Read status.** Claims checked: Theorems 1 to 4, the Lemma of p. 121 and the
conjectures of pp. 115 and 120 were read on the page images of the print, and
the proofs were followed in outline; the estimates were not re-derived.

**Results.**
[[erdos_1950_integers_form_related_problems/theorem_1|Theorem 1]]
(p. 113);
[[erdos_1950_integers_form_related_problems/theorem_2|Theorem 2]]
(p. 113);
[[erdos_1950_integers_form_related_problems/theorem_3|Theorem 3]]
(p. 113, proof p. 119);
[[erdos_1950_integers_form_related_problems/theorem_4|Theorem 4]]
(p. 114, proof pp. 120--123);
[[erdos_1950_integers_form_related_problems/conjecture_p115|the conjectures of p. 115]];
[[erdos_1950_integers_form_related_problems/conjecture_p120|the covering-system conjecture of p. 120]].

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Theorem 3 is the prototype covering-congruence argument: the
exponents k are covered by the classes 0 mod 2, 0 mod 3, 1 mod 4, 3 mod 8,
7 mod 12 and 23 mod 24, whose moduli are the orders of 2 modulo 3, 7, 5, 17,
13 and 241, and the Chinese remainder theorem then picks x so that every
x - 2^k is divisible by one of these six primes.
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/auxiliary_modulus_vacuity/_index|L526's auxiliary-modulus vacuity obstruction]]
records why this shape cannot exclude a cycle: the closure demand
Delta | Sigma(w) imposes no constraint modulo any M coprime to Delta, so a
covering-congruence program at such a modulus sees every residue; a new
instrument must share a prime with Delta without naming it, as the
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/small_order_strata_sieve/_index|small-order strata sieve]]
does through the joint orders of 2 and 3. That is context, not a consumed
result: the paper's covering argument concerns the numbers x - 2^k and six
fixed primes, not the modulus 2^A - 3^K, and its theorems on f(n) concern
additive representations that no Collatz page uses. No claim or lead cites the
source.
