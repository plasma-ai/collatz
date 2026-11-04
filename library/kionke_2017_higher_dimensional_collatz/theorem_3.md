---
name: kionke_2017_higher_dimensional_collatz/theorem_3
title: "Theorem 3: density-one finite stopping time on a lattice"
desc: |
  For a relatively prime map on a rank-e lattice, product m_omega < d^(d^e)
  implies density one of starts with finite stopping time. No acute-shift
  hypothesis is required. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-11-04T00:15:10Z
updated: 2026-11-04T00:15:10Z
---

# Theorem 3: density-one finite stopping time on a lattice

[[kionke_2017_higher_dimensional_collatz/_index|Source and map conventions]]

***

## Statement

Let \(T=T_{d,m,r}\) be the source card's generalized Collatz map of
relatively prime type on a rank-\(e\) lattice \(\Lambda\subseteq E\).
Fix a norm on \(E\). Following the definition printed in Section 3,
page 8, put

\[
\operatorname{Stop}(T)=
\{x\in\Lambda:\ \exists k\in\mathbb Z,\ k>1,
\ \|T^k(x)\|<\|x\|\}.
\]

The source prints \(k>1\); this page preserves that convention.
**Theorem 3** (page 8) states that

\[
\prod_{\omega\in\Lambda/d\Lambda}m_\omega<d^{d^e}
\quad\Longrightarrow\quad
\delta(\operatorname{Stop}(T))=1.
\]

Density is the limit of lattice-ball counts defined in
[[kionke_2017_higher_dimensional_collatz/theorem_2|Theorem 2's conventions]].
There are \(d^e\) residue classes in the product. This theorem requires
no acuteness assumption on the shifts.

## Proof pointer and use

**Read status: claims checked; proof not verified.** The proof is on
pages 8–9. Lemma 6 gives an affine iterate formula and a bijection between
length-\(k\) residue itineraries and classes modulo \(d^k\Lambda\).
For itineraries with multiplier product below \(d^k\), sufficiently
large starts decrease. The weak law of large numbers makes the proportion
of these itineraries tend to one.

This generalizes the stopping-time argument represented by
[[terras_1976_stopping_time_problem/_index|Terras]] and
[[everett_1977_iteration/_index|Everett]].
[[kionke_2017_higher_dimensional_collatz/proposition_3|Proposition 3]]
shows that the conclusion is compatible with a large set of divergent
starts in rank two. It supplies comparison material for
[[../wiki/theory/g2_divergence/_index|the divergence chapter]], without
settling the exceptional starts of the ordinary Collatz map.
