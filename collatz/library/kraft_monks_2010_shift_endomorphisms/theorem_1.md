---
name: library/kraft_monks_2010_shift_endomorphisms/theorem_1
title: 'Theorem 1: surjective block maps characterize conjugate quotients'
desc: |
  The precise quotient construction and surjectivity criterion of Kraft–Monks.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 1: surjective block maps characterize conjugate quotients

***

[[library/kraft_monks_2010_shift_endomorphisms/_index|Source digest]].

## Statement

On `Z_2`, use `T(x)=x/2` when even and `(3x+1)/2` when odd. Let `S` remove
the lowest binary digit, let `Q(x)=sum_{j>=0}(T^j(x) mod 2)2^j`, and put
`Phi=Q^(-1)`. For any positive integer `k` and any block rule
`f:{0,1}^k -> {0,1}`, define

    f_infty(x_0 x_1 ...) = y_0 y_1 ...,
    y_i = f(x_i ... x_{i+k-1}),
    H_f = Phi o f_infty o Q.

Identify `a,b in Z_2` exactly when `H_f(a)=H_f(b)`. Write `[a]` for the
resulting equivalence class, and `Z_2/f` for the set of these classes. The
induced map is `Psi_f([a])=[T(a)]`.

**Theorem 1:** `Psi_f` is conjugate to `T` if and only if `f_infty` maps onto
`Z_2`. Here the source defines conjugacy as a bijection `h` satisfying
`h o Psi_f = T o h`; no arithmetic preservation condition is part of that
definition.

## Source and proof pointer

**Read status: claims checked; proof not verified.** The setup and statement
are on pp. 1–2 of the [February 10, 2010 manuscript](https://monks.scranton.edu/files/pubs/KraftMonks.pdf).
Section 3.1 proves the theorem on p. 7 after Lemmas 12–18; Lemma 17 supplies
well-definedness. In the surjective direction the displayed intertwiner is
`[a] -> H_f(a)`. The reverse direction uses finite-period cycle counts.

## Limits

This classifies the stated quotient construction. It supplies neither
surjectivity of an arbitrary proposed rule nor preservation of rational or
positive-integer origin. Those remain additional obligations in an arithmetic
application.
