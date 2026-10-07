---
name: yu_1989_linear_forms_padic_logarithms/theorem_1
title: "Theorem 1: the explicit p-adic bound under the Kummer condition"
desc: |
  For nonzero algebraic P-adic units alpha_j satisfying the Kummer
  condition (0.6) and the coefficient condition (0.7), with
  alpha_1^b_1 ... alpha_n^b_n != 1, ord_P(alpha_1^b_1 ... alpha_n^b_n - 1)
  is below the explicit product with C_1(p, n) from the printed table
  (Acta Arith. 53, pages 109-110).
tags: []
sources: []
created: 2026-09-09T20:24:11Z
updated: 2026-10-07T07:31:04Z
---

# Theorem 1: the explicit p-adic bound under the Kummer condition

[[yu_1989_linear_forms_padic_logarithms/_index|Source digest]]

***

## Statement

As printed on pages 108–110, in this card's rendering of the notation,
with 𝔭 for the prime ideal.

Let α_1, …, α_n (n ≥ 2) be non-zero algebraic numbers,
K = Q(α_1, …, α_n) and D = [K : Q]. Let 𝔭 be a prime ideal of the ring
of integers of K lying above the rational prime p, with ramification
index e_𝔭 and residue class degree f_𝔭, so that N𝔭 = p^{f_𝔭}, and write
ord_𝔭 for the order at 𝔭, so that ord_𝔭 β = e_𝔭 ord_p β for β in the
completion K_𝔭. Let h(α) be the logarithmic absolute height of an
algebraic number α (Chapter 2 of the paper), let b_1, …, b_n be rational
integers and let q be a rational prime such that

    (0.1)  q ∤ p(p^{f_𝔭} − 1).

Let V_1, …, V_n, V^+_{n−1}, B_0, B_n, B′, B, W be real numbers with

    (0.2)  V_j ≥ max(h(α_j), f_𝔭 log p / D)   (1 ≤ j ≤ n),
           V_1 ≤ … ≤ V_{n−1},   V^+_{n−1} = max(1, V_{n−1}),

    (0.3)  B_0 ≥ min_{1≤j≤n, b_j≠0} |b_j|,   B_n ≥ |b_n|,
           B′ ≥ max_{1≤j<n} |b_j|,   B ≥ max{|b_1|, …, |b_n|, 2},

    (0.4)  W ≥ max{log(1 + (3/(8n)) (f_𝔭 log p / D)(B_n/V_1 + B′/V_n)),
                   log B_0, f_𝔭 log p / D}
                                          if min_{1≤j≤n} ord_p b_j > 0,
           W ≥ max{log(1 + (3/(8n)) (f_𝔭 log p / D)(B_n/V_1 + B′/V_n)),
                   f_𝔭 log p / D}         if min_{1≤j≤n} ord_p b_j = 0.

(The print adds that, by (0.2), (0.4) is implied by
W ≥ max{log(1 + 3B/(4n)), log B_0, f_𝔭 log p / D} in the first case and
by W ≥ max{log(1 + 3B/(4n)), f_𝔭 log p / D} in the second.)

THEOREM 1. Suppose that

    (0.5)  ord_𝔭 α_j = 0   (1 ≤ j ≤ n),
    (0.6)  [K(α_1^{1/q}, …, α_n^{1/q}) : K] = q^n,
    (0.7)  ord_p b_n ≤ ord_p b_j   (1 ≤ j ≤ n − 1)

and

    (0.8)  α_1^{b_1} ⋯ α_n^{b_n} ≠ 1.

Then

    ord_𝔭(α_1^{b_1} ⋯ α_n^{b_n} − 1)
      < C_1(p, n) a_1^n n^{n+5/2} q^{2n} (q − 1) log²(nq) (p^{f_𝔭} − 1)
        · (2 + 1/(p − 1))^n / (f_𝔭 log p)^{n+2}
        · D^{n+2} V_1 ⋯ V_n (W/(6n) + log(4D))
        · (log(4D V^+_{n−1}) + f_𝔭 log p / (8n)),

where a_1 = (56/15) e for 2 ≤ n ≤ 7 and a_1 = (8/3) e for n ≥ 8, and
C_1(p, n) is given by the following table with
C_1(p, n) = C′_1(p, n) (2 + 1/(p − 1))² for p ≥ 5:

    n           2       3       4       5       6       7       n ≥ 8
    C_1(2, n)   768523  476217  373024  318871  284931  261379  2770008
    C_1(3, n)   167881  104028  81486   69657   62243   57098   116055
    C′_1(p, n)  87055   53944   42255   36121   32276   24584   311077

The Remark that follows (page 110): C_1(2, n) a_1^n ≤ 2770008 (8e/3)^n
for all n ≥ 2, and C_1(p, n) a_1^n ≤ 311077 (2 + 1/(p − 1))² (8e/3)^n ≤
2770008 (8e/3)^n for all p ≥ 3 and n ≥ 2; hence
C_1(p, n) a_1^n ≤ 2770008 (8e/3)^n for all p and n ≥ 2, and Theorem 1
implies Theorem 1 of Yu [36], the Durham symposium paper.

## Proof and use

**Read status: claims checked; proof not verified.** The statement, the
setting (0.1)–(0.4), the table and the Remark were read on the page
images (PDF pages 2 and 3 of the scan, identified on the source digest). The
proof runs through Chapters 1–5 (pages 112–183), Chapter 3 being "A proposition
towards the proof of Theorem 1" and Chapter 5 "Completion of the proofs of
Theorems 1 and 2" (contents, page 107), with the Appendix on pages 183–185;
none of it was read.

The theorem is the statement that de Weger's tract quotes as Lemma 2.6
(Yu) from the Bonn report MPI/87-20, the print's reference [37]; the
tract's statement and table agree with the print, except that the tract
states the simplified sufficient condition on W, with log B_0 in both
cases, in place of (0.4), as recorded on the source digest. In the
corpus, [[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]]
consumes the tract's statement as its (B.1)–(B.2), with the table, and
its p = 2, K = Q specialization as the cap (B.3), at tier 0 through the
[[de_weger_1989_algorithms_diophantine_equations/lemma_2_6|de
Weger card]]; L591's (B.1) is the tract's W, so its cap holds under a W
that satisfies (0.4). Cautions carried by the print: the Kummer
condition (0.6) must be verified for the chosen q, which must satisfy
(0.1); the coefficient condition (0.7) fixes which coefficient is b_n
(the print's Corollary of Theorem 2, not Theorem 1, removes it, at the
price of Theorem 2's constants and the condition (0.10)); (0.8) is a
hypothesis, not a conclusion; and the n ≥ 8 column switches both a_1
and C_1. The removal of the Kummer condition that page 112 announces as
studies in progress with Wüstholz is not this theorem; the print gives
no constants for it, and the table's are Theorem 1's.
