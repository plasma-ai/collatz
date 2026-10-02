---
name: library/bugeaud_laurent_1996_padic_distance_powers
desc: |
  Bugeaud-Laurent (1996): effective lower bounds for the p-adic distance
  between powers of algebraic numbers -- specialized two-variable constants
  sharper than the general Yu-genre bounds.
tags: []
sources: []
license: unstated
created: 2026-07-23T19:53:05Z
updated: 2026-09-05T01:00:21Z
---

# library/bugeaud_laurent_1996_padic_distance_powers

[[library/_index|..]]

[[library/bugeaud_laurent_1996_padic_distance_powers/bugeaud_laurent_1996_padic_distance_powers.pdf|bugeaud_laurent_1996_padic_distance_powers.pdf]]: ...

[[library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|theorem_3]]: Bugeaud-Laurent Theorem 3 with its valuation normalization,
multiplicative-independence hypothesis, field constants, and height
parameters. The primary statement is checked and consumed as published; its
proof is not verified by the corpus's finite evidence.

***

## Source

[[library/bugeaud_laurent_1996_padic_distance_powers/bugeaud_laurent_1996_padic_distance_powers.pdf|bugeaud_laurent_1996_padic_distance_powers.pdf]] is the canonical source.

The copy's URL and retrieval date were not recorded. Held as
[bugeaud_laurent_1996_padic_distance_powers.pdf](bugeaud_laurent_1996_padic_distance_powers.pdf):
255,948 bytes, SHA-256
`6eb97121480918ce93b957d26e6f2817779478aecc7debe17c5551f9de1a7318`. The file is
the authors' rendering with only a journal running head and no copyright or
license line, and no publisher edition is held; the term is unstated.

## Digest and reading status

Yann Bugeaud and Michel Laurent, *Minoration effective de la distance
p-adique entre puissances de nombres algébriques*, J. Number Theory 61
(1996) 311-342 (author-hosted PostScript,
irma.math.unistra.fr/~bugeaud/travaux/logpadicdef.ps, converted to PDF;
29 pp.). Effective lower bounds, via interpolation determinants, for
the p-adic distance between two integral powers of algebraic numbers --
the p-adic analog of Laurent's two-logarithm papers, with numerical
constants roughly twenty times sharper than the prior p-adic record.
Named verbatim by
[[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|L75's
bhv-primitive-ladder door, whose smoothness cap wants exactly this
paper's 24 p/(log p)^2 quadratic bound at the pair (2, 3)]] --
candidate machinery for that open door. Theorem 3 and Corollary 1 are
consumed through [[theory/g1_tower/L591_linear_forms_import_row/_index|L591's
import interface]], which records their statement transcription and
specialization. Held also as
the specialized two-variable instrument for
[[research/g1_tower/break_rewrite_dissolved_l379/doors/break_ledger/_index|g1's
break-ledger door, whose deficit-funding object is a sum of
v_2(3^{d_i} m_i - 1) terms]] and
[[research/g1_tower/shared_break_ledger_l428/doors/demand_rate_law/_index|L428's
demand-rate-law door, which shares that object across the cycle and
divergence lanes]] -- two-variable p-adic forms where specialized
two-log constants beat the held Yu-genre bound
(palojarvi_seppala_2022); prospective there, neither door names a
supplier.

Read status: claims checked — Theorem 3 (with Corollary 1) transcribed hypothesis by hypothesis by L591's import row, section C: v(p) = 1, alpha_1, alpha_2 algebraic p-adic units, b_1, b_2 positive integers, log A_i >= max{h(alpha_i), log p / D}, b' = b_1/(D log A_2) + b_2/(D log A_1), g the least exponent making both alpha_i^g principal units, multiplicative independence — specialized source-literally at (p, alpha_1, alpha_2, b_1, b_2) = (2, 3, 1/m, d, 1) to the display (C.2), the dependent face m = 3^r closed exactly by LTE (C.3); the held copy is the source L591 read. Consumed as published, proof not verified (L591: Theorem (C.1) is "not 'verified' by the finite evidence"; the evidence checks the transcription, specialization algebra, and negative controls only). Further consumers ride L591's interface: L580's two_completion_bank_pinch lead (the specialization audited by its fresh-context verifier), L568's gap_cost_dlog_law lead, and L528's f1_endclass_two_log_floor route (Corollary 1).
