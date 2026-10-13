---
name: rozier_2023_abc
title: "Rozier (2023): Collatz and abc"
desc: |
  Conditional lower bounds for finite parity patterns with exactly one even term.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-13T05:32:04Z
---

# Rozier (2023): Collatz and abc

[[_index|..]]

***

Olivier Rozier, *Are the Collatz and abc conjectures related?*, [arXiv:2306.15284v2](https://arxiv.org/abs/2306.15284v2), revised October 21, 2025; first deposited June 27, 2023. The folder year identifies the original deposit. The arXiv record lists *Experimental Mathematics* (2025), pp. 1–10. Statements here remain pinned to v2; the publisher edition was not separately inspected.

**Read status: claims checked** for Hypothesis 1.2 (p. 2), the definition of N(j) in Section 2 (p. 3), and Theorem 2.1 (p. 4). The proof, later results on special abc triples, and computations are not independently verified or rerun.

The source studies lower bounds on starting integers whose finite shortcut-map parity pattern has strongly unbalanced numbers of odd and even terms. Its general Lower Bound Hypothesis is explicitly a hypothesis. The narrow family N(j) consists of positive starts below 2^j with exactly one even term among the first j terms, including the start and excluding the endpoint after j steps.

For this family, Theorem 2.1 assumes the abc conjecture and states that for every epsilon > 0 there exists K(epsilon) > 0 such that n >= K(epsilon) 2^((1-epsilon)j) for every j >= 2 and n in N(j). The constant is uniform in j and n but depends on epsilon. This is an exponential lower bound for a restricted parity family, not a theorem deriving the full Collatz conjecture from abc.

The paper is useful when separating arithmetic restrictions on rare finite words from universal assertions about trajectories. Extending the restricted family, removing the abc premise, or establishing the full Lower Bound Hypothesis remains additional mathematics; none follows by renaming the restricted conclusion.

The [exact PDF](https://arxiv.org/pdf/2306.15284v2) uses arXiv's nonexclusive
distribution license. No broader redistribution grant was verified. The copy
read was `rozier_2023_abc.pdf` (637,508 bytes).


No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
