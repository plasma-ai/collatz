---
name: duverney_tachiya_2019_refinement_chowla_erdos_method_linear_independence_certain_lambert_series/lemma_4_1
title: "Lemma 4.1 (p. 9): a divisor-function bound on theta gives the progression condition (H_2)"
desc: |
  Duverney and Tachiya's lemma that an arithmetic function bounded by
  (2 + log n)^kappa d(n) for some positive constant kappa satisfies the
  progression-sum condition (H_2) of their Theorem 1.1.
created: 2026-10-08T17:13:28Z
updated: 2026-10-08T17:13:28Z
---

***

## Statement

**Lemma 4.1** (p. 9). Let $\theta$ be an arithmetic function, and suppose
there is a positive constant $\kappa$ with

$$
|\theta(n)|\le(2+\log n)^\kappa d(n)\qquad(n\ge1)
$$

(its (4.1)), where $d$ is the divisor function. Then $\theta$ satisfies the
condition $(H_2)$ of
[[duverney_tachiya_2019_refinement_chowla_erdos_method_linear_independence_certain_lambert_series/theorem_1_1|Theorem 1.1]]:
for all coprime positive integers $a,b$ and all $n\ge\max\{a,b\}$,
$\sum_{i=0}^n|\theta(ai+b)|\le n(2+\log n)^\nu$. The proof gives
$\nu=2\kappa+3$.

## Proof pointer

P. 9. Counting each divisor of $ai+b$ through its partner at most
$\sqrt{ai+b}$ gives $\sum_{i=0}^n d(ai+b)\le4n(2+\log n)$ for
$n\ge\max\{a,b\}$; bounding $(2+\log(ai+b))^\kappa$ by
$2^\kappa(2+\log n)^\kappa$ then gives the exponent $2\kappa+3$.

## Read depth

Claims checked: the statement and its short proof were read on the page
image of the print. Nothing here is independently reviewed.

## Dependencies

None.

**Source.** Daniel Duverney and Yohei Tachiya, Refinement of the
Chowla–Erdős method and linear independence of certain Lambert series,
Forum Math. 31 (2019), no. 6, 1557--1566; page numbers are those of the
authors' 11-page preprint named on the
[[duverney_tachiya_2019_refinement_chowla_erdos_method_linear_independence_certain_lambert_series/_index|source card]].

## Bears on

- [[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/_index|L527's tschakaloff_ramp_seed_irrationality lead]]:
  context only, a possible technique; the
  [[duverney_tachiya_2019_refinement_chowla_erdos_method_linear_independence_certain_lambert_series/_index|source card]]
  states the tie and its limits.
