---
name: library/gouillon_2006_two_logarithms
title: "Gouillon (2006): explicit lower bounds in two logarithms"
desc: |
  Gouillon (2006): explicit two-logarithm lower bounds by Schneider's method
  with multiplicity and interpolation determinants; Corollary 2.3 is the
  real-pair bound read at (2, 3) by L413's two-log lead.
tags: []
sources: []
license:
  gouillon_2006_two_logarithms_cedram.pdf: reserved
  gouillon_2006_two_logarithms_numdam.pdf: reserved
created: 2026-09-09T15:23:06Z
updated: 2026-09-09T19:02:04Z
---

# Gouillon (2006): explicit lower bounds in two logarithms

[[library/_index|..]]

[[library/gouillon_2006_two_logarithms/corollary_2_3|corollary_2_3]]: For multiplicatively independent real algebraic alpha_1, alpha_2 > 0 and
non-zero integers b_1, b_2, log|b_1 log alpha_1 - b_2 log alpha_2| >= -7200
(3.409 + 1.705/D + 0.946 log D) D^4 h log A_1 log A_2, with the printed h,
b and A_i.

[[library/gouillon_2006_two_logarithms/gouillon_2006_two_logarithms_cedram.pdf|gouillon_2006_two_logarithms_cedram.pdf]]: ...

[[library/gouillon_2006_two_logarithms/gouillon_2006_two_logarithms_numdam.pdf|gouillon_2006_two_logarithms_numdam.pdf]]: ...

***

## Source and access

Nicolas Gouillon, *Explicit lower bounds for linear forms in two
logarithms*, Journal de Théorie des Nombres de Bordeaux **18** (2006),
no. 1, 125–146. DOI
[10.5802/jtnb.537](https://doi.org/10.5802/jtnb.537) (Crossref; the
print's own header reads "Journal de Théorie des Nombres de Bordeaux 18
(2006), 125-146", manuscript received 11 March 2004). The inspected copy
is the journal's open-access file at the Centre Mersenne
(`https://jtnb.centre-mersenne.org/item/10.5802/jtnb.537.pdf`, the link
Crossref records for the DOI). Held as
[gouillon_2006_two_logarithms_cedram.pdf](gouillon_2006_two_logarithms_cedram.pdf):
602,777 bytes, SHA-256
`acf43807ababbdde64541efdad01ee41ccdd65cb404f55f0dc35a24a5d355cce`. It has
23 PDF pages (a cedram cover sheet, then pages 125–146; printed page n is
PDF page n − 123), produced by NUMDAM from the author's TeX with a
reliable text layer; the statements below were nevertheless read on the
page images. A second copy at Numdam
(`https://www.numdam.org/item/JTNB_2006__18_1_125_0.pdf`) has the same
cover text and was not read page by page. Held as
[gouillon_2006_two_logarithms_numdam.pdf](gouillon_2006_two_logarithms_numdam.pdf):
607,880 bytes, SHA-256
`aaff26d22297f307d32bfcc403b226257673d2c79fc62238a0f64a865d6719a9`.
The inspected cedram copy's cover sheet prints this notice, quoted
verbatim: "© Université Bordeaux 1, 2006, tous droits réservés. L'accès
aux articles de la revue « Journal de Théorie des Nombres de Bordeaux »
(http://jtnb.cedram.org/), implique l'accord avec les conditions
générales d'utilisation (http://jtnb.cedram.org/legal/). Toute
reproduction en tout ou partie cet article sous quelque forme que ce
soit pour tout usage autre que l'utilisation à fin strictement
personnelle du copiste est constitutive d'une infraction pénale. Toute
copie ou impression de ce fichier doit contenir la présente mention de
copyright." (© Université Bordeaux 1, 2006, all rights reserved. Access
to the articles of the journal implies agreement with the general terms
of use. Any reproduction of all or part of this article, in any form and
for any use other than the strictly personal use of the copier, is a
criminal offence. Every copy or printout of this file must carry this
copyright notice.) The card records the notice as printed and infers no
license from it.

## Digest and reading status

The paper gives explicit lower bounds for Λ = b_1 log α_1 − b_2 log α_2,
with α_1, α_2 non-zero complex algebraic numbers, log α_i any non-zero
determinations of their logarithms and b_1, b_2 non-zero rational
integers, by specializing Waldschmidt's Schneider method with
multiplicity to two logarithms and combining it with interpolation
determinants (abstract; Section 1). Its notation (page 126): h(α) is the
absolute logarithmic height, (1/d)(log|a| + Σ log max(1, |α^{(i)}|)) for
the minimal polynomial a ∏(X − α^{(i)}) over Z, and
D = [Q(α_1, α_2) : Q]/[R(α_1, α_2) : R]. The main result, Theorem 2.1
(pages 126–127), is a parametric statement: for integers K, L ≥ 1,
T_i, R_i, S_i ≥ 0 and a real E ≥ e, under the cardinality conditions (1)
and the numerical condition (2) on the parameters, |Λ'| ≥ e^{−V}, where
Λ' is Λ times an explicit factor and V is explicit in the parameters.
Three corollaries for multiplicatively independent α_1, α_2 (pages
127–128) put b = b_1/(D log A_2) + b_2/(D log A_1) with
log A_i ≥ max{h(α_i), |log α_i|/D, 1/D} (the b_i are signed on page 126
and the preamble prints no sign convention for b, so the log b below is
defined only for b > 0; see the corollary page): Corollary 2.2 gives
log|Λ| ≥ −9400(3.317 + 1.888/D + 0.946 log D) D⁴ h log A_1 log A_2 with
h = max{log b + 3.1, 1000/D, 498 + 284/D + 142 log D};
[[library/gouillon_2006_two_logarithms/corollary_2_3|Corollary 2.3]], for
α_1, α_2 real and positive, sharpens the constants to
−7200(3.409 + 1.705/D + 0.946 log D) D⁴ h log A_1 log A_2 with
h = max{log b + 3.1, 1000/D, 512 + 256/D + 142 log D}; Corollary 2.4
treats positive real determinations linearly independent over Q with an
extra parameter E. The author notes that the constant 1000 in h is
arbitrary, that the multiplicative constants tend to about 8800, 6800 and
8450 as b → ∞, that they are roughly the square roots of the constants
of Matveev [7] and Waldschmidt [10], and that against
Laurent–Mignotte–Nesterenko [5] the new bounds win only for roughly
log b ≥ 3000 log(eD) (page 128). Sections 3–5 prove the zero estimate,
the theorem and the corollaries; none is reproduced here.

The corpus consumes Corollary 2.3 at one pair and on research pages only.
[[research/g2_divergence/div/twin_dwell_cap_l413/leads/two_log_second_measure/_index|L413's
two_log_second_measure lead]] specializes it at (α_1, α_2) = (2, 3),
D = 1, log A_1 = 1, log A_2 = log 3, h = max{log b + 3.1, 1000}, reading
the bound as one constant floor while log b + 3.1 ≤ 1000 and a
polynomial tail beyond, as a Rhin-independent second cover of the
j ≥ 4500 leg of
[[theory/g2_divergence/div/L413_twin_dwell_cap/_index|L413]] that
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] alone
supplies; the
[[research/g2_divergence/div/twin_dwell_cap_l413/leads/composed_rider_closure/_index|composed_rider_closure]]
and
[[research/g2_divergence/div/twin_dwell_cap_l413/leads/board_supply_hardening/_index|board_supply_hardening]]
leads cite the same reading. All three record the bound as tier-0
literature context, consumed by nothing and, when they were written,
held nowhere; their recorded upgrade is a certified (2, 3) specialization
with a computed crossover, filed as its own claim. That specialization
does not exist yet, so the hook to L413 is prospective. On the
linear-forms shelf, [[library/diophantine_linear_forms|the shelf guide]]
places the two-logarithm genre beside
[[library/yamada_2025_argument_algebraic_power/_index|Yamada 2025]],
which the leads named as the nearest held text before this card.

**Read status: claims checked.** The setup of Section 2 (Λ, h, D), the
corollaries' common preamble (b, A_i) and Corollaries 2.2 and 2.3 were
read clause by clause on the page images of pages 126–128; Theorem 2.1's
statement was read on the same images as the source of the corollaries
but is consumed nowhere; Corollary 2.4 and Sections 3–5 were not read
beyond their statements and headings, and no proof is verified. The
lead's (2, 3) reading matches the print; its constant c_0 evaluates to
7200 × 5.114 × 1000 × log 3 ≈ 4.05 × 10⁷ and its tail exponent to
7200 × 5.114 × log 3 ≈ 4.05 × 10⁴, and the print's b is
b_1/log 3 + b_2 at this pair, not the coefficient q alone.

## Extracted result

- [[library/gouillon_2006_two_logarithms/corollary_2_3|Corollary 2.3: the two-logarithm lower bound for real positive pairs]].
