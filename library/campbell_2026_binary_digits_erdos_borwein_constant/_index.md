---
name: campbell_2026_binary_digits_erdos_borwein_constant
title: "Campbell (2026): On the binary digits of the Erdős–Borwein constant"
desc: |
  Proves the string 11 occurs infinitely often in the base-two expansion of
  the Erdos-Borwein constant, sum 1/(2^n - 1), by a Chinese-remainder control
  of divisor counts (arXiv preprint). Context only for the corpus's
  binary-digit questions.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:41:06Z
updated: 2026-10-07T20:33:23Z
---

# Campbell (2026): On the binary digits of the Erdős–Borwein constant

[[_index|..]]

[[campbell_2026_binary_digits_erdos_borwein_constant/campbell_2026_binary_digits_erdos_borwein_constant.pdf|campbell_2026_binary_digits_erdos_borwein_constant.pdf]]: ...

***

John M. Campbell, On the binary digits of the Erdős-Borwein constant. arXiv
preprint (2026). arXiv:2605.24160.

The copy read for this card is arXiv:2605.24160v1 (22 May 2026). Its Theorem 1
(p. 12) answers an open problem of Crandall (2012), also noted by Shallit, in
the affirmative: the block 11 appears infinitely often in the binary expansion
of the Erdos-Borwein constant E, the sum of 1/(2^n - 1) that Erdos showed to be
irrational. The argument builds a system of congruences by the Chinese remainder
theorem, in the manner of Erdos's irrationality proof, and counts primes in
arithmetic progressions with a lemma of Alford, Granville and Pomerance (Lemma
1, taken in Vandehey's form); the author records that it was developed through
extensive interaction with GPT-5.5 Pro. The paper's (1) also writes E as
sum d(n)/2^n.

Source: <https://arxiv.org/abs/2605.24160v1>. The arXiv record
(https://arxiv.org/abs/2605.24160, read 2026-10-02) names the Creative Commons
Attribution 4.0 license.

## Bears on

**Bears on.** Context only, not a consumed result: no claim or research page
uses the paper. Its subject is a digit pattern of a series in powers of 2.
Writing E = sum d(n)/2^n, the proof of Theorem 1 finds, by a Chinese-remainder
construction in the manner of Erdős's irrationality proof, starts n at which
2^(j+1) divides d(n + j) for each j < k other than j = 2, where d(n + 2) = 6,
with the Alford–Granville–Pomerance lemma supplying the primes the last
condition needs and an averaged divisor bound keeping the tail small. The
corpus's nearest digit question is
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/leads/digit_fiber_count_estimate/_index|the digit-fiber count lead]]
on L568, which needs an upper bound on how many digit-restricted integers a
fixed unit multiplication sends into a short interval modulo a power of 2. The
paper proves that a pattern occurs, not a count, and supplies no estimate that
lead needs.
