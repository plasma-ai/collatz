---
name: erdos_stewart_tijdeman_1988_many_solutions/theorem_4
title: "Theorem 4: x + y = z with exp((4 − ε)(s/log s)^{1/2}) S-unit solutions"
desc: |
  For ε > 0 and s > s_0(ε), effectively computable in ε, there is a set S of
  s prime numbers for which x + y = z has at least exp((4 − ε)(s/log s)^{1/2})
  solutions in coprime positive integers x, y, z composed of primes from S
  (page 49); a constructive lower bound for a chosen S, not a bound for
  every S.
tags: []
sources: []
created: 2026-09-09T17:55:36Z
updated: 2026-10-07T19:28:24Z
---

# Theorem 4: x + y = z with exp((4 − ε)(s/log s)^{1/2}) S-unit solutions

[[erdos_stewart_tijdeman_1988_many_solutions/_index|Source digest]]

***

## Statement

Setting (§2, page 48): S = {p_1, ..., p_s} is a set of prime numbers, a, b
and c are non-zero integers, and an S-unit equation over Q is (11)
ax + by = cz in integers x, y, z composed of primes from S; P(n) denotes the
greatest prime factor of n > 1 (§1, page 38).

Theorem 4 (page 49). Let ε be a positive real number. There exists a number
s_0(ε), which is effectively computable in terms of ε, such that if s is an
integer larger than s_0(ε) then there exists a set S of prime numbers with
|S| = s for which the equation

    x + y = z

has at least exp((4 − ε)(s/log s)^{1/2}) solutions in coprime positive
integers composed of primes from S.

The companion Theorem 3 (page 49), which the proof uses: with
2 = p_1, p_2, ... the sequence of prime numbers, for s > s_0(ε) there exist
positive integers k_1 < exp(2(s log s)^{1/2}) and k_2 < exp((s log s)^{1/2})
such that x − y = k_1 has at least exp((4 − ε)(s/log s)^{1/2}) solutions in
positive integers x, y with P(xy) ≤ p_s, and x − y = k_2 has at least
exp((2 − ε)(s/log s)^{1/2}) solutions in coprime positive integers x, y with
P(xy) ≤ p_s. Page 48 restates Theorem 4's count as
exp((4 + o(1))(s/log s)^{1/2}).

## Proof and use

**Read status: claims checked; proof read for its construction, not
verified.** The statement and Theorem 3 were read on the page image of
page 49 and the proof on page 51: from Theorem 3 at s_1 = ⌊s(1 + δ)^{−1}⌋,
S is taken as the primes p ≤ p_{s_1} together with the prime divisors of k_1,
at most 4(s_1/log s_1)^{1/2} of them; each solution of x − y = k_1 is a
solution of k_1 + y = x in integers composed of primes from S, and dividing
out common factors gives that many distinct coprime solutions of x + y = z.
Theorem 3 rests on Lemma 3 of §1, the smooth-sum construction with the
Canfield–Erdős–Pomerance estimate, which was not read.

The theorem is a lower bound for a chosen S, with the constant 4 − ε and a
threshold s_0(ε) whose value is not printed. In the notation of the
Evertse–Schlickewei–Schmidt count Ã(n, r), the coprime positive solutions of
x + y = z correspond one to one to the solutions of x' + y' = 1 in positive
S-units (x' = x/z, y' = y/z), and the pairs (x', y') lie in (U_S^+)², a
subgroup of (Q*)² of rank 2s: the positive S-units U_S^+ of Q form a group
of rank s, and page 4 of that later paper notes that for Γ' ⊂ K* of rank
r' the product (Γ')^n has rank n r' in (K*)^n, with A'(n, r) ≤ A(n, nr). So
the theorem gives
Ã(2, 2s) ≥ exp((4 − ε)(s/log s)^{1/2}), that is
exp((2√2 − ε')(r/log r)^{1/2}) at rank r = 2s, not the constant 4 at rank
s; the general-n shape exp(c(n)(r/log r)^{(n−1)/n}) is a remark on page 3
of that later paper, not a statement here.

In the corpus,
[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's uniform-count
import row]] records the n = 2 bound and its extension through the ESS
carrier as the rank-side fence on its coefficient-uniform import, and the
[[../wiki/research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check
lead]] read this statement in print and found no contact with an import
evaluated at one fixed (n, r). Cautions: the bound says nothing about a
given S such as {2, 3}; it constrains any bound that is uniform in the
rank, and the number of solutions for a particular S is not addressed.
