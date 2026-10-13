---
name: pink_ziegler_2018_monatsh
title: "Pink–Ziegler (2018): u_n + u_m = w p_1^z_1 ⋯ p_s^z_s, effective bounds"
desc: |
  Pink–Ziegler (2018), Monatsh. Math. 185, read in the arXiv:1604.04720v1
  preprint: effective bounds for u_n + u_m = w p_1^z_1 ... p_s^z_s in a
  binary recurrence, pairing a complex linear form with two-term p-adic
  ones; the dlog trichotomy route consumes its display (8),
  ν_p(log_p ξ) = ν_p(ξ − 1) for |ξ − 1|_p < p^(−1/(p−1)), and its
  Theorem 2, a quotation of Bugeaud–Laurent's Corollary 1. The journal
  numbering is unverified.
tags: []
sources: []
license: reserved
created: 2026-09-09T20:24:11Z
updated: 2026-10-13T05:32:04Z
---

# Pink–Ziegler (2018): u_n + u_m = w p_1^z_1 ⋯ p_s^z_s, effective bounds

[[_index|..]]

[[pink_ziegler_2018_monatsh/equation_8|equation_8]]: Preprint page 8: for ξ in a complete field containing Q_p with
|ξ − 1|_p < p^(−1/(p−1)), |log_p(ξ)|_p = |ξ − 1|_p (7), equivalently
ν_p(log_p(ξ)) = ν_p(ξ − 1) (8); at |ξ − 1|_p = p^(−1/(p−1)) the
equalities become ≤ in (7) and ≥ in (8). A recalled property of the
p-adic logarithm, not a result of the paper.

[[pink_ziegler_2018_monatsh/theorem_2|theorem_2]]: Bugeaud–Laurent's Corollary 1 as Pink–Ziegler state it (preprint page
8): for positive integers b_1, b_2 and multiplicatively independent
algebraic p-adic units α_1, α_2, ν_p(α_1^b_1 α_2^b_2 − 1) ≤
24p(p^f − 1)D^4/((p − 1)(log p)^4) · B² h′(α_1)h′(α_2) with B from
(11); their Corollary 1 gives 947p^f/(log p)^4 · h′h′(log B′)² over
quadratic L.

***

## Source and access

István Pink and Volker Ziegler, *Effective resolution of Diophantine
equations of the form u_n + u_m = w p_1^{z_1} ⋯ p_s^{z_s}*, Monatshefte
für Mathematik **185** (2018), no. 1, 103–131. DOI
[10.1007/s00605-017-1121-3](https://doi.org/10.1007/s00605-017-1121-3)
(Crossref, whose issued date is 20 October 2017). The preprint is
arXiv:1604.04720v1 [math.NT], submitted 16 April 2016, the only version
on arXiv. The inspected copy is the preprint's arXiv file
(`https://arxiv.org/pdf/1604.04720v1`). The copy read was
`pink_ziegler_2018_monatsh.pdf` (327,074 bytes). The arXiv record names arXiv's
non-exclusive distribution license (arXiv:1604.04720), every other right
reserved. It has 25 pages stamped "arXiv:1604.04720v1 [math.NT] 16 Apr 2016" on
page 1, a LaTeX file with a reliable text layer; the statements below were read
on the page image of preprint page 8. The journal version was not inspected:
every page, section, display and theorem number on this card is the preprint's,
and the corpus's "eq. (8)" is matched against the preprint only. The pages read
print no usage notice.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

The paper (page 1) takes a non-degenerate binary recurrence u_n with
positive discriminant, a non-zero integer w and distinct primes
p_1, …, p_s with p_i ∤ w, and proves, "under mild technical
restrictions" (page 1), effective finiteness for the equation (1)
u_n + u_m = w p_1^{z_1} ⋯ p_s^{z_s} in non-negative integers n ≥ m,
z_1, …, z_s, with explicit upper bounds for n, m and the z_i and
"a rather efficient algorithm" (LLL-based: page 7 names "the
LLL-reduction step"); its first new aspect is to replace one of the two
complex linear forms of Bravo–Luca's method by a linear form in two
p_i-adic logarithms for each prime, so that a form in s + 2 logarithms is
traded for two-term p-adic forms. Section 3, "The Application of p-adic
methods" (pages 7–11), opens on pages 7–8 by setting up
L = Q_p(α_1, α_2), the valuation ν_p extending ord_p with ν_p(p) = 1, the
ramification index e and residual degree f of L/Q_p,
D = [Q(α_1, α_2) : Q]/f and h′(α_i) ≥ max{h(α_i), log p / D}, and by
noting that Bugeaud–Laurent's bound requires the algebraic numbers to be
"linearly independent" (the print's word for Theorem 2's multiplicative
independence) "in contrast to the results due to Yu [16, 17] which can
be applied without this assumption", the dependent case being handled
separately for the sake of smaller bounds. It then
recalls the p-adic logarithm on a complete field K ⊇ Q_p, with
log_p(xy) = log_p(x) + log_p(y) and log_p(ξ) = −Σ_{i≥1} (1 − ξ)^i / i for
|ξ − 1|_p < p^{−1/(p−1)}, and states
[[pink_ziegler_2018_monatsh/equation_8|the displays (7) and
(8)]]: |log_p(ξ)|_p = |ξ − 1|_p, equivalently
ν_p(log_p(ξ)) = ν_p(ξ − 1), provided |ξ − 1|_p < p^{−1/(p−1)}, with "≤"
in (7) and "≥" in (8) when |ξ − 1|_p = p^{−1/(p−1)} (page 8).
[[pink_ziegler_2018_monatsh/theorem_2|Theorem 2]] (page 8) is
Bugeaud–Laurent's [6, Corollary 1] as the authors state it: for positive
integers b_1, b_2 and multiplicatively independent algebraic α_1, α_2
with ν_p(α_1) = ν_p(α_2) = 0, and b′ = b_1/(D h′(α_2)) + b_2/(D h′(α_1))
(9), ν_p(α_1^{b_1} α_2^{b_2} − 1) ≤ 24p(p^f − 1)D⁴/((p − 1)(log p)⁴) ·
B² h′(α_1) h′(α_2) (10) with B = max{log b′ + log log p + 0.4, 10,
10 log p / D} (11). Their Corollary 1 (page 8) specializes to
L = Q_p(√Δ), where 1 ≤ d_L, D, e, f ≤ 2: with
B′ = max{b_1, b_2, p^{10}, e^{10}},
ν_p(α_1^{b_1} α_2^{b_2} − 1) < C_1(p) h′(α_1) h′(α_2) (log B′)² with
C_1(p) = 947 p^f / (log p)⁴, by the estimates
24p(p^f − 1)D⁴/((p − 1)(log p)⁴) < 768 p^f/(log p)⁴,
b′ ≤ (b_1 + b_2)/log p and B ≤ 1.11 log B′. The rest of Section 3,
Section 4 onward (Matveev's theorem as Theorem 3, the reduction, the
algorithm and the example) and all proofs were not read.

The corpus names the paper on one research page, twice.
[[../wiki/research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/_index|The
dlog_linear_forms_trichotomy route]] describes
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]]
(C.1)–(C.3) as carrying Bugeaud–Laurent 1996 Theorem 3 as a carded primary, with
Pink–Ziegler's Theorem 2 as a corroborating transcription of Corollary 1. It
cites preprint display (8)'s log isometry with its proviso, and later cites
"Bugeaud–Laurent, J. Number Theory 61 (1996), 311–342, Corollaries 1/2 (via the
agreeing transcriptions in Pink–Ziegler, Monatsh. Math. 185 (2018),
arXiv:1604.04720v1, Theorem 2 and the same thesis): constant 48/(log 2)⁴ =
207.95 at p = 2 on rationals, cap ≤ 207.95·h′(α₁)h′(α₂)·H² (κ = 2, smallest
constants at n = 2)". Against the preprint: display (8) holds under the proviso
|ξ − 1|_p < p^{−1/(p−1)} (for p = 2, ξ ≡ 1 mod 4), and it is a
property of the p-adic logarithm
recalled from the literature (the preprint cites its [15, Chapter 5.1]),
not a result of the paper; the constant 48/(log 2)⁴ is the prefactor of
(10) at p = 2, f = 1, D = 1, in agreement with the route, but it equals
207.9406… ≈ 207.94, so the route's "= 207.95" rounds up by about 0.01;
the route's H² stands for the B² of (10)–(11); the preprint quotes only
Bugeaud–Laurent's Corollary 1, as its Theorem 2, whereas L591's (C.1)
transcribes Bugeaud–Laurent's Theorem 3, with the exponent g in place of
p^f − 1, and L591 itself records that "Corollary 1 replaces g by
p^f − 1", so the preprint corroborates the Corollary 1 form of L591's
constants; whether the authors' statement is verbatim to
Bugeaud–Laurent's print is a question for the
[[bugeaud_laurent_1996_padic_distance_powers/_index|Bugeaud–Laurent
card]], which records the primary; and "the same thesis" is the Chim
thesis, not held. No claim consumes this paper.

**Read status: claims checked, preprint only.** Displays (7) and (8) with
their proviso, Theorem 2 with (9)–(11) and Corollary 1 with its proof
sketch were read clause by clause on the page image of preprint page 8;
the setting of page 7 and the introduction of page 1 were read on the
text layer. The journal version was not inspected, so its numbering is
unverified; the proofs and Sections 4 onward were not read, and nothing
here verifies a proof.

## Extracted results

- [[pink_ziegler_2018_monatsh/equation_8|Display (8): ν_p(log_p ξ) = ν_p(ξ − 1) for |ξ − 1|_p < p^{−1/(p−1)}]].
- [[pink_ziegler_2018_monatsh/theorem_2|Theorem 2 (Bugeaud–Laurent, quoted): the two-logarithm p-adic bound]].
