---
name: cramer_1936_order_magnitude_difference_between_consecutive_prime
title: "Cramér (1936): On the order of magnitude of the difference between consecutive prime numbers"
desc: |
  A random model that treats the primes as one realization of a random
  sequence and predicts gaps of order (log p)^2, beside proved bounds on how
  often large gaps occur, many proved on the Riemann hypothesis, which is a
  theorem.
  Context for the stochastic-models shelf on what a probabilistic heuristic
  predicts for a deterministic sequence and what is proved.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-04T09:41:06Z
updated: 2026-10-16T00:44:25Z
---

# Cramér (1936): On the order of magnitude of the difference between consecutive prime numbers

[[_index|..]]

[[cramer_1936_order_magnitude_difference_between_consecutive_prime/cramer_1936_order_magnitude_difference_between_consecutive_prime.pdf|cramer_1936_order_magnitude_difference_between_consecutive_prime.pdf]]: ...

***

Cramér, Harald, On the order of magnitude of the difference between
consecutive prime numbers. Acta Arithmetica 2 (1936), 23--46. No copyright or
license line is printed on the scan's first or last page (the © mark in the ICM
logo is the hosting library's watermark); the publisher's record offers the PDF
under the link "Pobierz zgodnie z CC-BY" ("Free download under CC-BY license" on
the English site), a Creative Commons Attribution license with no version or URL
named (https://www.impan.pl/get/doi/10.4064/aa-2-1-23-46, read 2026-10-02); the
site footer "Copyright © 2026 by IMPAN. All rights reserved." speaks for the
site, not the article.

Cramer sets out the state of the prime-gap problem, contrasting Hoheisel's
p_{n+1} - p_n = O(p_n^{1-delta}) with Westzynthius's proof that p_{n+1} - p_n =
O(log p_n) is false, and Cramer's own O(sqrt(p_n) log p_n) under the Riemann
hypothesis. Section 1 develops a heuristic model in which the primes are treated
as one realization of a random sequence, and suggests the true maximal order of
p_{n+1} - p_n is (log p_n)^2, i.e. the conjecture p_{n+1} - p_n = O((log p_n)^2)
now called Cramer's conjecture. Section 2 proves unconditional and
Riemann-hypothesis-conditional theorems showing that primes with exceptionally
large following gaps are rare: on RH the restricted sum S_1(x) of gaps exceeding
(log p_n)^3 satisfies S_1(x) = O(x / log log x) = o(x), while the full sum S(x)
is asymptotic to x, a special case of the paper's Theorem II bounding the
frequency of prime intervals with p_{n+1} - p_n > p_n^a (log p_n)^b. He also
notes that if the conjectured (log p)^2 bound held, the series sum
(p_{n+1}-p_n)^2 / (p_n (log p_n)^lambda) would converge for lambda > 4, and
shows (Theorem III(b)) that this convergence for lambda > 4 holds under RH,
while for lambda <= 2 the series diverges. The proofs rest on a set of lemmas,
Lemma 3 among them independent of RH and yielding Hoheisel's theorem. After
Theorem III (printed p. 45) he derives on RH that sum_{p_n <= x} (p_{n+1} -
p_n)^2 = O(x (log x)^{3+epsilon}) for every epsilon > 0.

Source: <https://matwbn.icm.edu.pl/ksiazki/aa/aa2/aa212.pdf>.

**Results.**

- Conjecture (4): Heuristic conjecture from the probabilistic model: p_{n+1} -
  p_n = O((log p_n)^2).
- Theorem II: Under the Riemann hypothesis, an upper bound for the frequency of
  prime intervals with p_{n+1} - p_n > p_n^a (log p_n)^b, for 0 <= a <= 1/2 and
  b >= 0; in particular the sum of gaps exceeding (log p_n)^3 over p_n <= x is
  O(x / log log x) = o(x).
- Theorem III(b): The series sum (p_{n+1}-p_n)^2 / (p_n (log p_n)^lambda)
  diverges for lambda <= 2, and on the Riemann hypothesis it converges for
  lambda > 4.
- Square sum (printed p. 45, from (57)): On the Riemann hypothesis,
  sum_{p_n <= x} (p_{n+1} - p_n)^2 = O(x (log x)^{3+epsilon}) for every
  epsilon > 0.

**Standing of the conditional results.** Cramér's "R. h." is the Riemann
hypothesis for the zeta function alone: Section II names the Riemann
hypothesis "the R. h." and uses it in the form that every complex zero of
zeta(s) has real part 1/2 (in the proof of Theorem I), and no other
L-function enters. That hypothesis is a theorem, proved by
[[alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|the 2026 Lean proof of the Riemann hypothesis]].
So Theorem I, p_{n+1} - p_n = O(sqrt(p_n) log p_n), Theorem II, the
convergence for lambda > 4 in Theorem III(b) and the square-sum bound hold
without the hypothesis, on the paper's proof. This transfer is the corpus's
own reading and is not independently reviewed. Conjecture (4), the model's
prediction, is untouched: the paper derives it from no hypothesis on zeros,
and it remains open. The statements of Theorems I to III and of the closing
square sum, with their hypotheses, were read clause by clause in Section II;
the proofs were not checked here.

## Bears on

**Bears on.** Context, not a consumed result. Section 1's model treats the
primes, a deterministic sequence, as one realization of a random sequence;
it is the classical random model for the primes and the pattern that
[[collatz_stochastic_models|the stochastic-models shelf]] studies for the
3x+1 map, where
[[lagarias_weiss_1992_stochastic_models/_index|Lagarias–Weiss (1992)]] and
[[kontorovich_lagarias_2009_stochastic_models/_index|Kontorovich–Lagarias (2009)]]
model the trajectories and the shelf records that a model's predictions need
a separate deterministic transfer. The paper shows the same gap: conjecture
(4) is the model's prediction and is not proved, while Section 2 proves,
unconditionally or under the Riemann hypothesis (a theorem), only bounds
on how often large gaps occur.
[[../wiki/research/models_computation/automatic_certificate_kills_l347/doors/register_avoidance/_index|L347's register-avoidance door]]
weighs a Cramér-style expected count of divisibility events against its
measured registers, and records that a naive expectation which ignored
deterministic sign and range constraints was a model artifact. The paper
says nothing about the 3x+1 map, and no lead or claim consumes it.
