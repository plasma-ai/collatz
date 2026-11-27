---
name: bugeaud_laurent_1996_padic_distance_powers/theorem_3
title: 'Theorem 3: a two-logarithm p-adic valuation bound'
desc: |
  Bugeaud-Laurent Theorem 3 with its valuation normalization,
  multiplicative-independence hypothesis, field constants, and height
  parameters. The primary statement is checked and consumed as published; its
  proof is not verified by the corpus's finite evidence.
tags: []
sources:
- Y. Bugeaud and M. Laurent, Minoration effective de la distance p-adique entre
  puissances de nombres algébriques, J. Number Theory 61 (1996), 311-342, Theorem 3.
created: 2026-09-05T00:36:37Z
updated: 2026-10-30T00:23:12Z
---

# Theorem 3: a two-logarithm p-adic valuation bound

[[bugeaud_laurent_1996_padic_distance_powers/_index|Source digest]]

***

## Statement

Let `p` be prime and normalize the valuation by `v(p) = 1`.
Let `alpha_1`, `alpha_2` be multiplicatively independent algebraic
`p`-adic units, and let `b_1`, `b_2` be positive integers. Put

    Lambda = alpha_1^(b_1) - alpha_2^(b_2),
    K_v = Q_p(alpha_1, alpha_2).

Let `f` be the residue degree of `K_v`, and define

    D = [Q(alpha_1, alpha_2) : Q] / f.

Let `g` be the least positive integer for which both `alpha_i^g`
are principal units; thus `g` divides `p^f - 1`. With `h` the
absolute logarithmic height, choose parameters satisfying

    log A_i >= max{h(alpha_i), log p / D},
    b' = b_1 / (D log A_2) + b_2 / (D log A_1).

Then

    v(Lambda) <= (24 p g / ((p - 1)(log p)^4)) D^4 *
      (max{log b' + log log p + 0.4, 10 log p / D, 10})^2 *
      log A_1 log A_2.

## Proof and read status

**Read status: claims checked; proof not verified.** The statement was
read on page 4 of the copy, with its setting on pages 2–4. The
published proof of Theorem 3 is in the
primary author copy.
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591, section
C]] records its source pin, hypothesis-by-hypothesis transcription, and
the general bound as display (C.1). The finite evidence checks source
pins, specialization algebra, and negative controls; it does not verify
the published proof.

## Corpus use

[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]] keeps the
specialization to `v_2(3^d m - 1)`, its consumer interfaces, and the
dependent case `m = 3^r`, which is handled separately by exact lifting
the exponent identities. Multiplicative independence is a hypothesis of
this theorem, not a condition that its application may silently omit.

The [[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/source_divisor_exchange/price_constraints|source-exchange price discussion]]
uses the two rational squared bases p^2 and (D/u)^2, at the other native
prime, to bound the small-coordinate orientation. It checks the fixed field
and principal-unit parameters and treats multiplicative dependence separately.
This gives a necessary relative-core growth condition at the same published
statement-level standing; no source-conditioned successor is supplied.
