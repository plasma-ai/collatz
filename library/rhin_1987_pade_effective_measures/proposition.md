---
name: rhin_1987_pade_effective_measures/proposition
title: 'Proposition: an effective lower bound for a linear form in logarithms'
desc: |
  Rhin's unnumbered Proposition on p. 160: the natural-logarithm linear form
  in 1, log 2, and log 3 is at least H^-13.3 for H >= 2. The checked statement
  is consumed as published; its 7.616 asymptotic companion has an effectively
  calculable but unspecified threshold.
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité, Séminaire
  de Théorie des Nombres, Paris 1985-86, Progress in Mathematics 71 (1987), 155-164,
  Proposition, p. 160.
created: 2026-09-05T00:36:37Z
updated: 2026-10-07T05:52:15Z
---

# Proposition: an effective lower bound for a linear form in logarithms

[[rhin_1987_pade_effective_measures/_index|Source digest]]

***

## Statement

Let `u_0`, `u_1`, and `u_2` be integers, and set
`H = max(|u_1|, |u_2|)`. If `H >= 2`, then

    |u_0 + u_1 ln 2 + u_2 ln 3| >= H^(-13.3).

The logarithms are natural. The coefficient `u_0` is unrestricted by
the height `H`. No unspecified large-height threshold attaches to this
`13.3` bound.

The Proposition also gives an asymptotic companion with exponent `7.616`
for `H >= H_0`, where `H_0` is effectively calculable. No numerical value
of that threshold is supplied by the existing source record, and the
corpus does not substitute this companion for the all-`H >= 2` bound.

## Proof and read status

**Read status: claims checked; proof not verified.** The original label
is the unnumbered **Proposition** on page 160, with the `13.3` bound in
display (7) and the asymptotic companion in display (8). The
[[rhin_1987_pade_effective_measures/rhin_1987_pade_effective_measures.pdf|held source]]
prints no proof of (7): page 160 says only that its proof uses the best
simultaneous approximations `q ln 2 - p_1` and `q ln 3 - p_2` for
`q <= 7.32 * 10^12`, a computer-algebra computation the page credits to
two collaborators, and that Baker's method gives `2^50` in place of
`13.3`; for (8), item 2 of the Appendix (page 162) names the two
integrals and the polynomial `H_n` studied. Neither argument is checked
here.

[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/sources_and_sharpening|L328's
source ledger]] records the primary read and corroborating restatements,
including the height and threshold checks. Wu's Proposition III-1.1 is a
restatement of this result, not the original source label.

## Corpus use

[[../wiki/theory/g1_tower/L328_rhin87_effective_measure/_proof|L328's proof]]
derives the corpus's normalized irrationality measure from this published
input using a certified finite window and exact inequalities. Those
derivations, constants, and consumer thresholds remain with L328; they
are not part of Rhin's source Proposition.
