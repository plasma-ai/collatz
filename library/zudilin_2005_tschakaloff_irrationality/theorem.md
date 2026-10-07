---
name: zudilin_2005_tschakaloff_irrationality/theorem
title: "Theorem: irrationality and measure for Tschakaloff values"
desc: |
  The Theorem (pages 1-2): for nonzero rationals q = q_1/q_2 and z with
  |q| > 1 and gamma = log|q_2|/log|q_1| < gamma_0 = (3 - sqrt 5)/2, T_q(z)
  is irrational and |T_q(z) - a/b| > |b|^{-1 - (sqrt 5 - 1)/(2(gamma_0 -
  gamma)) - eps} for |b| >= b_0(eps).
tags: []
sources: []
created: 2026-09-09T15:29:19Z
updated: 2026-10-07T19:46:11Z
---

# Theorem: irrationality and measure for Tschakaloff values

[[zudilin_2005_tschakaloff_irrationality/_index|Source digest]]

***

## Statement

T_q(z) = Σ_{n≥0} z^n q^{−n(n−1)/2}, display (1) on page 1, convergent in
the whole complex plane when |q| > 1.

**Theorem** (pages 1–2, the note's only theorem, unnumbered; its last
clause, the range of a and b, opens page 2). Let q = q_1/q_2 and z be
non-zero rational numbers, where |q| > 1 and q_1, q_2 ∈ Z. Suppose that
the non-negative number

    γ = log |q_2| / log |q_1|

satisfies γ < γ_0 = (3 − √5)/2. Then the value T_q(z) is irrational.
Moreover, for any ε > 0 there exists a positive constant b_0(ε) such
that

    (2)  |T_q(z) − a/b| > |b|^{−1 − (√5 − 1)/(2(γ_0 − γ)) − ε}

for all integers a and b with |b| ≥ b_0(ε).

Read from the page image: the exponent in (2) is
−1 − (√5 − 1)/(2(γ_0 − γ)) − ε, a stacked fraction the text layer
flattens. The print does not require gcd(q_1, q_2) = 1, and γ ≥ 0
because |q| > 1 forces |q_1| > 1 (page 3). The note credits the
statement to Tschakaloff [10] and its quantitative form to Bundschuh
[3, Satz 2], and its approximations to the same two papers; the
contribution claimed is the elementary explanation, inspired by
Gutnik–Nesterenko's treatment of ζ(3).

## Proof and use

**Read status: claims checked; proof read, not verified.** Section 2
(pages 2–4) proves the statement from the integer forms of
[[zudilin_2005_tschakaloff_irrationality/displays_3_10|displays (3)–(10)]]
and the asymptotics (11)–(14): lim log|B_n|/(n² log|q_1|) =
√5(√5 + 1)/4 (13) and lim log|Ĩ_n|/(n² log|q_1|) =
−√5(√5 + 1)(γ_0 − γ)/(2(√5 − 1)) < 0 (14), so a rational T_q(z) = a/b
would make bĨ_n a nonzero integer tending to 0. The measure (2) is
left to the reader, from (10), (13), (14) and a standard lemma on
sequences of rational approximations (page 4). Section 3 notes that the
hypothesis γ < γ_0 is expected to be removable but that this is open,
and that Szász's method needs γ < 1/3, the β = 0 case of the
construction.

The corpus does not apply the theorem to any Collatz value: its
Archimedean hypothesis fails at the ramp lead's q = (3/2)^{2a}, where
γ = log 2/log 3 > γ_0
([[../wiki/research/spine_potential/g1_tower_kill_l527/leads/tschakaloff_ramp_seed_irrationality/literature|the
ramp lead's literature audit]]), and the corpus pages that consume the
note transpose its algebra to the 2-adic place with their own size
estimates. The window γ < γ_0, read as the bound
log|q_1|/log|q| < (1 + √5)/2, is what
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/qdifference_window_correction/_index|qdifference_window_correction]]
and
[[../wiki/research/spine_potential/g1_tower_kill_l527/leads/cut_criterion_wall/_index|cut_criterion_wall]]
call the golden window, with Szász's γ < 1/3 as the β = 0 slice.
Cautions: the theorem is stated at the Archimedean place for rational
q and z only; the print gives no explicit b_0(ε); and the exponent
degrades without bound as γ → γ_0.
