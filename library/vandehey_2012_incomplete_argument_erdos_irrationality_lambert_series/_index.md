---
name: vandehey_2012_incomplete_argument_erdos_irrationality_lambert_series
title: "Vandehey (2012): On an incomplete argument of Erdős on the irrationality of Lambert series"
desc: |
  Completes an incomplete argument of Erdős, proving the Lambert series of the
  divisor function irrational at 1/b for integers b below -1, and every sum of
  d(n) a_n/b^n with digits a_n from a finite set without 0 irrational, through
  long runs of zeros in the base-b expansion. Context for the corpus's
  irrationality line for Tschakaloff and Mahler values at rational points.
tags: []
sources: []
license: reserved
created: 2026-09-04T09:41:06Z
updated: 2026-10-08T17:21:06Z
---

# Vandehey (2012): On an incomplete argument of Erdős on the irrationality of Lambert series

[[_index|..]]

[[vandehey_2012_incomplete_argument_erdos_irrationality_lambert_series/theorem_1_1|theorem_1_1]]: Vandehey's statement that for an integer b > 1 and a finite set A of
non-negative integers, the sum of d(n) a_n/b^n is irrational for every
sequence with values in A that does not end in repeated zeros; the paper
says Erdős's method gives it with a virtually identical proof.

[[vandehey_2012_incomplete_argument_erdos_irrationality_lambert_series/theorem_1_2|theorem_1_2]]: Vandehey's theorem that for an integer b > 1 and a finite set A of integers
not containing 0, the sum of d(n) a_n/b^n is irrational for every sequence
with values in A; the choice a_n = (-1)^n gives irrationality of the
divisor Lambert series at 1/c for every integer c < -1.

***

Joseph Vandehey, On an incomplete argument of Erdős on the irrationality of
Lambert series. arXiv preprint (2012). arXiv:1206.0340.

The paper shows that the Lambert series $f(x)=\sum d(n)x^n$ is irrational at
$x=1/b$ for every negative integer $b<-1$ (abstract, p. 1), by an elementary
argument that repairs a gap in Erdős's original proof: Erdős proved
irrationality of $f(1/b)$ for integers $b>1$, and for $b<-1$ his method gives
arbitrarily long strings of $0$'s in the base $|b|$ expansion, but he claimed
without proof that the expansion does not end in $0$'s (p. 1). Theorem 1.1
(p. 2), which Vandehey says Erdős's method gives with a virtually identical
proof and does not prove in the paper, states that for an integer $b>1$ and a
finite set $\mathcal A$ of non-negative integers, $\sum d(n)a_n/b^n$ is
irrational for every sequence $(a_n)$ with values in $\mathcal A$ that does
not end in repeated $0$'s. Theorem 1.2 (p. 2), proved in Section 2
(pp. 2--5), states the same for every sequence with values in a finite set
$\mathcal A$ of integers not containing $0$; taking $a_n=(-1)^n$ gives the
case $b<-1$ (the sentence on p. 2 prints "$b<1$" [sic]). The new ingredient is
finding arbitrarily long strings of zeros in the base-$b$ expansion that are
preceded by a non-zero digit, arbitrarily far out. The proof uses a lower
bound for primes in arithmetic progressions that the paper says is mentioned
by Alford, Granville and Pomerance (Proposition 2.1, pp. 2--3), and a tail
estimate of Erdős given without proof (Lemma 2.2, p. 4). The proof extends
Erdős's method; the paper says the later proofs of the case $b<-1$ use
entirely different techniques (p. 1).

Source: <https://arxiv.org/abs/1206.0340v1>. The arXiv record names arXiv's
non-exclusive distribution license (arXiv:1206.0340), every other right
reserved.

The copy read for this card is arXiv:1206.0340v1 (2 June 2012).

Read status: claims checked for Theorems 1.1 and 1.2, read clause by clause
on the page images of the print; the proof of Theorem 1.2 in Section 2 read
for structure, not verified. Proposition 2.1 and Lemma 2.2 are cited in the
paper without proof and were not checked. Nothing here is independently
reviewed.

**Results.**

- [[vandehey_2012_incomplete_argument_erdos_irrationality_lambert_series/theorem_1_1|Theorem 1.1]]
  (p. 2): for an integer $b>1$ and a finite set $\mathcal A$ of non-negative
  integers, $\sum_{n\ge1}d(n)a_n/b^n$ is irrational for every sequence
  $(a_n)$ with values in $\mathcal A$ that does not end in repeated $0$'s.
- [[vandehey_2012_incomplete_argument_erdos_irrationality_lambert_series/theorem_1_2|Theorem 1.2]]
  (p. 2): for an integer $b>1$ and a finite set $\mathcal A$ of integers not
  containing $0$, $\sum_{n\ge1}d(n)a_n/b^n$ is irrational for every sequence
  $(a_n)$ with values in $\mathcal A$; with $a_n=(-1)^n$ the sum is
  $f(-1/b)$, so $f(1/c)$ is irrational for every integer $c<-1$.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Bears on

**Bears on.** Context and a possible technique, not a consumed result. The
paper proves the irrationality of $f(1/b)=\sum d(n)b^{-n}$, a Lambert series
value at the reciprocal of an integer, and of its signed variants, by showing
that the base-$b$ expansion has arbitrarily long runs of zeros preceded by a
non-zero digit, arbitrarily far out. The corpus's value line asks the same
question of other series at rational points:
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|the Tschakaloff ramp lead on L527]]
collapses an AP-ramp seed to a single Tschakaloff value whose irrationality it
needs, beside the held real irrationality results of
[[tschakaloff_1919_arithmetic_properties_theta_series/_index|Tschakaloff (1919)]]
and [[zudilin_2005_tschakaloff_irrationality/_index|Zudilin (2005)]], and
[[bell_bugeaud_coons_2015_mahler_numbers/_index|Bell–Bugeaud–Coons]] treat
Mahler numbers $F(1/b)$. The digit-run argument could serve as a pattern for
such values, but it rests on the divisor function: the Chinese remainder
theorem and primes in arithmetic progressions place a prime, where $d=2$,
among terms whose $d$ is highly divisible by $b$. It says nothing about
Tschakaloff or Mahler values, the ramp lead's lemma is 2-adic while the paper
works with real base-$b$ expansions, and no lead or claim consumes it.
