---
name: library/rozier_2023_abc
title: "Rozier (2023/2025): Collatz and abc"
desc: |
  Conditional lower bounds for finite parity patterns with exactly one even term.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# Rozier (2023/2025): Collatz and abc

[[library/_index|..]]

[[library/rozier_2023_abc/rozier_2023_abc.pdf|rozier_2023_abc.pdf]]: ...

***

Olivier Rozier, *Are the Collatz and abc conjectures related?*, [arXiv:2306.15284v2](https://arxiv.org/abs/2306.15284v2), revised October 21, 2025; first deposited June 27, 2023. The folder year identifies the original deposit. The arXiv record lists *Experimental Mathematics* (2025), pp. 1–10. Statements here remain pinned to v2; the publisher edition was not separately inspected.

**Read status: claims checked** for Hypothesis 1.2, the definition of N(j) in Section 2, and Theorem 2.1. The proof, later results on special abc triples, and computations are not independently verified or rerun.

The source studies lower bounds on starting integers whose finite shortcut-map parity pattern has strongly unbalanced numbers of odd and even terms. Its general Lower Bound Hypothesis is explicitly a hypothesis. The narrow family N(j) consists of positive starts below 2^j with exactly one even term among the first j terms, including the start and excluding the endpoint after j steps.

For this family, Theorem 2.1 assumes the abc conjecture and states that for every epsilon > 0 there exists K(epsilon) > 0 such that n >= K(epsilon) 2^((1-epsilon)j) for every j >= 2 and n in N(j). The constant is uniform in j and n but depends on epsilon. This is an exponential lower bound for a restricted parity family, not a theorem deriving the full Collatz conjecture from abc.

The paper is useful when separating arithmetic restrictions on rare finite words from universal assertions about trajectories. Extending the restricted family, removing the abc premise, or establishing the full Lower Bound Hypothesis remains additional mathematics; none follows by renaming the restricted conclusion.

The [exact PDF](https://arxiv.org/pdf/2306.15284v2) uses arXiv's nonexclusive distribution license. No broader redistribution grant was verified. Held as [rozier_2023_abc.pdf](rozier_2023_abc.pdf): 637,508 bytes, SHA-256 `2fc40fbb1cc86d092d97fe8087a3564d0897f1f66ca72e6ea1aef6ba135aaca2`.
