---
name: library/pink_ziegler_2018_monatsh/theorem_2
title: "Theorem 2 (Bugeaud–Laurent, quoted): the two-logarithm p-adic bound"
desc: |
  Bugeaud–Laurent's Corollary 1 as Pink–Ziegler state it (preprint page
  8): for positive integers b_1, b_2 and multiplicatively independent
  algebraic p-adic units α_1, α_2, ν_p(α_1^b_1 α_2^b_2 − 1) ≤
  24p(p^f − 1)D^4/((p − 1)(log p)^4) · B² h′(α_1)h′(α_2) with B from
  (11); their Corollary 1 gives 947p^f/(log p)^4 · h′h′(log B′)² over
  quadratic L.
tags: []
sources: []
created: 2026-09-09T20:24:11Z
updated: 2026-09-09T20:24:11Z
---

# Theorem 2 (Bugeaud–Laurent, quoted): the two-logarithm p-adic bound

[[library/pink_ziegler_2018_monatsh/_index|Source digest]]

## Statement

As printed on preprint page 8 (arXiv:1604.04720v1), introduced by "let
us state a result due to Bugeaud and Laurent [6, Corollary 1]", with the
notation of pages 7–8: α_1, α_2 algebraic numbers regarded in
L = Q_p(α_1, α_2); ν_p the extension to L of ord_p with ν_p(p) = 1; e and
f the ramification index and residual degree of L/Q_p;
D = [Q(α_1, α_2) : Q]/f; h′(α_i) ≥ max{h(α_i), log p / D} (i = 1, 2).

"Theorem 2. Let b_1, b_2 be positive integers and suppose that α_1 and
α_2 are multiplicatively independent algebraic numbers such that
ν_p(α_1) = ν_p(α_2) = 0. Put

    (9)  b′ := b_1 / (D h′(α_2)) + b_2 / (D h′(α_1)).

Then we have

    (10)  ν_p(α_1^{b_1} α_2^{b_2} − 1)
            ≤ (24p(p^f − 1)D⁴ / ((p − 1)(log p)⁴)) B² h′(α_1) h′(α_2),

with

    (11)  B := max{log b′ + log log p + 0.4, 10, 10 log p / D}."

"We only use this result in the case where L = Q_p(√Δ), i.e.
1 ≤ d_L, D, e, f ≤ 2 and obtain as a simple Corollary

Corollary 1. Let B′ = max{b_1, b_2, p^{10}, e^{10}} and with the
notations and assumptions of Theorem 2 in force we have

    ν_p(α_1^{b_1} α_2^{b_2} − 1) < C_1(p) h′(α_1) h′(α_2) (log B′)²,

where C_1(p) = 947 p^f / (log p)⁴."

The proof of the corollary (page 8) notes that
24p(p^f − 1)D⁴/((p − 1)(log p)⁴) < 768 p^f/(log p)⁴ for f, D ≤ 2, that
b′ ≤ (b_1 + b_2)/log p, and that B ≤ log(2e^{0.4} B′) ≤ 1.11 log B′ for
B′ ≥ max{p^{10}, e^{10}}; the page adds that e = 2 if and only if p
divides the square-free part Δ_0 of Δ, and f = 2 if and only if the
Legendre symbol (Δ_0/p) is −1.

## Proof and use

**Read status: claims checked; Theorem 2 not proved in the source.**
Theorem 2 with (9)–(11) and Corollary 1 with its short proof were read on
the page image of preprint page 8 (SHA-256 `ade0c2af…`, identified on the
source digest). Theorem 2 is quoted from Bugeaud–Laurent [6], J. Number
Theory 61 (1996), 311–342, whose print is held on the
[[library/bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent
card]]; whether the quotation is verbatim to that print was not checked
here, and the journal version's numbering was not checked.

At p = 2, f = 1, D = 1 the prefactor of (10) is 48/(log 2)⁴ = 207.9406…
≈ 207.94, the constant
[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|the
dlog_linear_forms_trichotomy route]] records as "48/(log 2)⁴ = 207.95"
"at p = 2 on rationals" from "the agreeing transcriptions in Pink–Ziegler
... and the same thesis" (the route's H² is the B² of (10)–(11), and its
207.95 rounds the constant up by about 0.01); the route calls the paper
the "corroborating transcription" of the Bugeaud–Laurent leg that
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] carries as
(C.1)–(C.3). L591's (C.1) is Bugeaud–Laurent's Theorem 3, with the least
exponent g making both α_i principal units in place of p^f − 1, and L591
notes that "Corollary 1 replaces g by p^f − 1"; this page is the
Corollary 1 form. Cautions carried by the statement: b_1, b_2 are
positive, the α_i are multiplicatively independent p-adic units, and B
is floored at 10, so the (log B′)² of Corollary 1 rests on
B′ ≥ max{p^{10}, e^{10}}. No claim consumes the paper.
