---
name: kionke_2017_higher_dimensional_collatz/theorem_2
title: "Theorem 2: lower density of divergent lattice points"
desc: |
  Under Theorem 1's hypotheses, the lower density of divergent starts is
  at least the volume fraction of the tame cone in the chosen unit ball.
  Density is measured in lattice balls. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-11-04T00:15:10Z
updated: 2026-11-04T00:15:10Z
---

# Theorem 2: lower density of divergent lattice points

[[kionke_2017_higher_dimensional_collatz/_index|Source digest]]

***

## Statement

Use the relatively prime lattice map, acute shift set and tame cone
\(D_T\) of [[kionke_2017_higher_dimensional_collatz/theorem_1|Theorem 1]].
Fix a norm on \(E\), write \(\beta(R)\) for its closed radius-\(R\)
ball, and define

\[
\underline\delta(A)=\liminf_{n\to\infty}
\frac{|A\cap\beta(n)|}{|\Lambda\cap\beta(n)|}
\qquad(A\subseteq\Lambda).
\]

Let \(\operatorname{Div}(T)\) consist of the starts with non-eventually
periodic orbits. **Theorem 2** (page 8) states

\[
\underline\delta(\operatorname{Div}(T))\ge
\frac{\operatorname{vol}(D_T\cap\beta(1))}
     {\operatorname{vol}(\beta(1))}.
\]

The measure is any Lebesgue measure on \(E\). The ratio is independent of
its normalization; the chosen norm determines both the balls used to
count lattice points and the volume ratio.

## Proof pointer and use

**Read status: claims checked; proof not verified.** Density conventions
and Lemma 5 are on page 7, and the theorem and proof are on page 8.
Theorem 1 gives \(D_T\cap\Lambda\subseteq\operatorname{Div}(T)\).
Lemma 5 counts lattice points in convex cones, yielding the bound.

The result provides a geometric comparison for the density questions in
[[../wiki/theory/g2_divergence/_index|the divergence chapter]]. It is a
lower bound, with no assertion that the density of all divergent starts
exists or equals this ratio.
