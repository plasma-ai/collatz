---
name: stephan_2026_steering_word_complexity/definition_1_2
title: "Definition 1.2: the orbit decomposition and the steering word"
desc: |
  m_n = round((3/2)^n) with half-integers rounded up, ε_n = (3/2)^n − m_n ∈
  [−1/2, 1/2), R_n = 3^n − 2^n m_n, steering letter t_n = 2m_{n+1} − 3m_n,
  steering word T = (t_n), parity word b_n = m_n mod 2; page 3 of v2
  (Definition 1.4 in v3), with t_n = 3ε_n − 2ε_{n+1} and R_n odd for n ≥ 1.
tags: []
sources: []
created: 2026-09-09T18:05:16Z
updated: 2026-11-25T05:22:30Z
---

# Definition 1.2: the orbit decomposition and the steering word

[[stephan_2026_steering_word_complexity/_index|Source digest]]

***

## Statement

As printed on page 3 of the v2 copy: "Definition 1.2 (The orbit
decomposition and the steering word). For n ∈ N put
m_n := round((3/2)^n), ε_n := (3/2)^n − m_n ∈ [−1/2, 1/2),
R_n := 3^n − 2^n m_n, so that ε_n = R_n/2^n; here round rounds
half-integers up, placing ε_n in the half-open window [−1/2, 1/2). The
*steering letter* is t_n := 2m_{n+1} − 3m_n, the *steering word* is
T = (t_n)_{n≥0}, and the *parity word* is b = (b_n), b_n := m_n mod 2."
The print sets the three definitions as one display and italicizes the
three defined terms.

The paragraph after the definition (page 3) records its immediate
consequences: a short manipulation gives t_n = 3ε_n − 2ε_{n+1}, which
bounds |t_n| by 2, so T is a word over the five letters −2, …, 2; t_n
and m_n agree modulo 2, so the parity word b is T read letter by letter
modulo 2; and R_n is odd for every n ≥ 1, the oddness on which the
paper's trivial repulsion floor rests. The first terms are
m = 1, 2, 2, 3, 5, 8, … and t = 1, −2, 0, 1, 1, …, and every object so
far is an integer or a rational, the paper using no real analysis
before its Section 4. Definition 1.3 (page 3) adds the circuit sum
W(a, k) := Σ_{i<k} 3^{k−1−i} 2^i t_{a+i} ∈ Z for a, k ∈ N, which
Lemma 2.1 (page 3) evaluates as W(a, k) = 3^k ε_a − 2^k ε_{a+k}, that
is, 2^k m_{a+k} = 3^k m_a + W(a, k). In v3 and v4 the definition is
numbered 1.4 and the circuit sum 1.5, with the same wording (page 4 of v4).

## Proof and use

**Read status: claims checked.** The definition and the paragraph
following it were read on the page image of page 3; a definition, nothing
to verify. The rounding convention for half-integers is exercised only at
n = 1, where (3/2)^1 = 3/2 rounds to m_1 = 2.

In the corpus,
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/band_return_seed_floors/_index|L527's band_return_seed_floors route]]
lists the definition first among its sources and reads the steering
word's remainder cocycle as expanding at log(3/2) per step; the print's
statement of that expansion is Remark 2.13 (page 5), ε_{c+j} − ε_{a+j} =
(3/2)^j(ε_c − ε_a) while two windows remain synchronized, the same
identity that Lemma 2.7 reads as the contraction |ε_c − ε_a| ≤ (2/3)^k
for a repetition of length k. The route's own greedy block-band word is
a different object, and its comparison of the two remainder dynamics is
the route's. Caution: the paper's word is over the alphabet {−2, …, 2}
and codes nearest-integer rounding, not the floor or ceiling digit words
of the rational-base literature it cites ([AFS08], [Dub09]).
