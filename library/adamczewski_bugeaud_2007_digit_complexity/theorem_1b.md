---
name: adamczewski_bugeaud_2007_digit_complexity/theorem_1b
title: 'Theorem 1B: complexity of algebraic Hensel expansions'
desc: |
  Irrational algebraic p-adic numbers have superlinear block complexity in their actual Hensel digits.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T10:54:17Z
---

# Theorem 1B: complexity of algebraic Hensel expansions

***

[[adamczewski_bugeaud_2007_digit_complexity/_index|Source digest]].

## Statement

Let `p` be prime and let `alpha in Q_p` be algebraic over `Q` but not in `Q`.
Write its Hensel expansion

    alpha = sum_{k=-m}^{infty} a_k p^k,
    a_k in {0,1,...,p-1},

with a finite starting index. Let `P_alpha(n)` count distinct contiguous
blocks of length `n` occurring in the infinite sequence
`a_{-m},a_{-m+1},...`. Then

    liminf_{n->infty} P_alpha(n)/n = +infty.

The source denotes this complexity function by `p(n)`; this page uses
`P_alpha` to distinguish it from the prime.

## Source and proof pointer

**Read status: claims checked; proof not verified.** Theorem 1B appears in
Section 6 on printed p. 561 of the
[published primary text](https://adamczewski.perso.math.cnrs.fr/ComplexityI.pdf).
The introduction defines complexity as the number of distinct blocks.
Immediately after Theorem 1B the authors point to Theorem 6 and the arguments
used to prove Theorem 1. Theorem 6 and its p-adic proof outline are on p. 562;
the outline uses Schlickewei's form of the Subspace Theorem. Those proof
dependencies have not been independently verified here.

## Scope for Collatz

The input is the normalized Hensel digit sequence of the number whose
algebraicity is being tested. Orbit parity words and generalized series
coefficients do not qualify merely because they encode a 2-adic number.
An application must establish the required digit identity and retain the
irrationality hypothesis. This theorem permits rational numbers; it cannot
by itself turn low parity complexity into exclusion of an integer seed.
