---
name: de_weger_1989_algorithms_diophantine_equations/lemma_2_6
title: "Lemma 2.6 (Yu): the explicit p-adic linear-forms bound"
desc: |
  Yu's explicit upper bound on the p-adic valuation
  ord_P(alpha_1^b_1 ... alpha_n^b_n - 1) under a Kummer independence condition,
  restated with its constant table from pages 31-32 of the tract.
tags: []
sources: []
created: 2026-09-09T15:23:06Z
updated: 2026-10-07T07:36:37Z
---

# Lemma 2.6 (Yu): the explicit p-adic linear-forms bound

[[de_weger_1989_algorithms_diophantine_equations/_index|Source digest]]

***

## Statement

Lemma 2.6 of the tract (page 31), attributed there to Yu, bounds how
divisible α_1^{b_1} ⋯ α_n^{b_n} − 1 can be by a prime ideal 𝔭 of the field
the α_j generate. Its setting, in this card's notation with 𝔭 for the
prime ideal and h for the absolute logarithmic height of Section 2.1
(page 24):

Take n ≥ 2 nonzero algebraic numbers α_1, …, α_n, the field
L = Q(α_1, …, α_n) they generate, and its degree d = [L : Q]; the
exponents b_1, …, b_n are rational integers. Fix a prime ideal 𝔭 of L
over the rational prime p, with ramification index e_𝔭 and residue class
degree f_𝔭, so that on the completion L_𝔭 of L at 𝔭 the two valuations
are related by ord_𝔭 = e_𝔭 · ord_p. Fix an auxiliary rational prime q
with

    q ∤ p · (p^{f_𝔭} − 1).

Real parameters V_1, …, V_n, V⁺_{n−1}, B_0, B_n, B', B and W dominate the
heights and the exponents:

    V_j ≥ max(h(α_j), f_𝔭 · (log p)/d)   for j = 1, …, n,
        chosen with V_1 ≤ … ≤ V_{n−1},   V⁺_{n−1} = max(1, V_{n−1}),
    B_0 ≥ min_{1≤j≤n, b_j≠0} |b_j|,   B_n ≥ |b_n|,
    B' ≥ max_{1≤j≤n−1} |b_j|,
    B ≥ max(|b_1|, …, |b_n|, 2),
    W ≥ max(log(1 + (3/(4n)) · B), log B_0, f_𝔭 · (log p)/d).

Four conditions are assumed: every α_j is a 𝔭-adic unit, ord_𝔭(α_j) = 0
for j = 1, …, n; the Kummer independence condition

    [L(α_1^{1/q}, …, α_n^{1/q}) : L] = q^n                        (2.1)

holds for the chosen q; the last exponent has the smallest p-adic order,
ord_p(b_n) ≤ ord_p(b_j) for j = 1, …, n; and the product
α_1^{b_1} ⋯ α_n^{b_n} differs from 1. Under these conditions

    ord_𝔭(α_1^{b_1} · … · α_n^{b_n} − 1)
      < C_1(p, n) · a_1^n · n^{n+5/2} · q^{2n} · (q − 1) · log²(n · q)
        · (p^{f_𝔭} − 1) · (2 + 1/(p − 1))^n · (f_𝔭 · (log p)/d)^{−(n+2)}
        · V_1 · … · V_n · (W/(6n) + log(4d))
        · (log(4 · d · V⁺_{n−1}) + f_𝔭 · (log p)/(8n)).

The factor a_1 is 56e/15 when n ≤ 7 and 8e/3 when n ≥ 8. The factor
C_1(p, n) is read off the table below for p = 2 and p = 3; for p ≥ 5 it
is C'_1(p, n) · (2 + 1/(p − 1))², with C'_1(p, n) the table's third row.

The table on page 32:

    n           2       3       4       5       6       7       ≥ 8
    C_1(2, n)   768523  476217  373024  318871  284931  261379  2770008
    C_1(3, n)   167881  104028  81486   69657   62243   57098   116055
    C'_1(p, n)  87055   53944   42255   36121   32276   24584   311077

The remark that follows the table (page 32): "Yu [1989] gives a result
in which 'independence condition' (2.1) has been removed, with more or
less the same constants. This result will be easier to apply if d ≥ 1."
In the tract's bibliography Yu [1987] is the Bonn report MPI/87-20
"Linear forms in the p-adic logarithms" (to appear in Acta Arith.) and
Yu [1989] is "Linear forms in p-adic logarithms, to appear". The height
h is the absolute logarithmic height of Section 2.1 (page 24). B_n and
B' are defined among the parameters but do not occur in the bound, as
printed. The print types the last summand of the bound inline as
f_𝔭·(log p)/8·n; Section 6.2 (page 116) specializes the same summand to
the built fraction (log p_s)/(8·t) with n = t and d = f_𝔭 = 1, which
fixes the grouping as (log p)/(8n), the reading used above.

## Proof and use

**Read status: claims checked; proof not in the source.** The lemma is
quoted in Section 2.4, which quotes Gelfond–Baker results without proof;
the statement, table and remark were read on the page images (PDF pages
38–39 of the CWI scan). Yu's proof is not verified by this card.

[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]] transcribes
the statement as its display (B.1)–(B.2) and the table, and specializes
it to p = 2, L = Q, d = e_𝔭 = f_𝔭 = 1, where p^{f_𝔭} − 1 = 1,
(2 + 1/(p − 1))^n = 3^n and q is any odd prime, giving its cap (B.3) with
a_1 = 56e/15 for n ≤ 7; L591's annotation of record 2 notes that n ≥ 8
switches both a_1 and the table column. The transcription was compared
with the print clause by clause for this card and agrees. Cautions
carried by the statement: the Kummer condition (2.1) must be verified
for the chosen q; the coefficient condition ord_p(b_n) ≤ ord_p(b_j) fixes
which coefficient is b_n; and α_1^{b_1} ⋯ α_n^{b_n} ≠ 1 is a hypothesis,
not a conclusion, which L591's degenerate-case ledger item 3 discharges
on a Collatz bridge. The remark's independence-free variant is not
consumed by the corpus, which does not transfer the printed constants to
it.
