---
name: beukers_1981_ramanujan_nagell
title: "Beukers (1981): the generalized Ramanujan–Nagell equation I"
desc: |
  Beukers (1981): x² − D = 2^n through Padé approximants to √2 and gap
  principles -- Theorem 1's |x/p^{1/2} − 1| > 2^{−43.5} p^{−0.9} for odd
  powers p of 2, the Browkin–Schinzel conjecture (Theorem 2), at most four
  solutions for odd D > 0 (Theorems 3–4). Lemmas 4, 6 and 8 are the Padé
  determinant and the two gap principles that the pair_rigidity_saturation
  route names as one printed costume of its engine; nothing is imported.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-09T17:59:05Z
updated: 2026-12-04T02:09:50Z
---

# Beukers (1981): the generalized Ramanujan–Nagell equation I

[[_index|..]]

[[beukers_1981_ramanujan_nagell/beukers_1981_ramanujan_nagell.pdf|beukers_1981_ramanujan_nagell.pdf]]: ...

[[beukers_1981_ramanujan_nagell/lemma_4|lemma_4]]: For the hypergeometric Padé pairs (G, H) of Lemma 1 and (G*, H*) of the
next index pair, G*(z) H(z) − H*(z) G(z) = c z^{n+1} with a constant c ≠ 0
(page 392): the determinant that lets one of two approximant pairs be chosen
with a non-zero remainder in the proof of Theorem 1.

[[beukers_1981_ramanujan_nagell/lemma_6|lemma_6]]: For D > 0, D ≡ 1 (mod 8), D not a square, three solutions x² − D = 2^k,
y² − D = 2^l, z² − D = 2^m with m > l > k ≥ 1 and y − x ≥ 6 force either
the type III family with m − 2l = 1 and explicit (x, y, z, k, l, m), or
m − 2l ≥ 51 (page 397): the gap principle behind Theorem 3.

[[beukers_1981_ramanujan_nagell/lemma_8|lemma_8]]: For D > 0, D ≡ 1 (mod 8), D not a square, two solutions A'² − D = 2^{n'},
A² − D = 2^n with n > n' and 2^{n'} > 49D force
n > (1/8.8)(log D/log 2)(2^{n'}/D)^{1/2} (page 399): the gap principle from
the unit group of Q(√d) that, with Corollary 1, bounds the second-largest
solution in Theorem 3.

***

## Source and access

F. Beukers, *On the generalized Ramanujan–Nagell equation I*, Acta
Arithmetica **38** (1981), no. 4, 389–410, DOI
[10.4064/aa-38-4-389-410](https://doi.org/10.4064/aa-38-4-389-410)
(Crossref; the IMPAN record for the DOI links the full text at
`http://matwbn.icm.edu.pl/ksiazki/aa/aa38/aa3844.pdf`, the Polish Virtual
Library of Science digitization). Received 8 March 1978, revised 10 May 1978
(page 410); the running header reads "ACTA ARITHMETICA XXXVIII (1981)".
Part II, *On the generalized Ramanujan-Nagell equation, II*, Acta Arith. 39
(1981) 113–123 (Crossref DOI 10.4064/aa-39-2-113-123), is a distinct paper,
not held.

The inspected copy is the Internet Archive's capture of that matwbn file
(`https://web.archive.org/web/20160305195156id_/http://matwbn.icm.edu.pl/ksiazki/aa/aa38/aa3844.pdf`).
Held as
[beukers_1981_ramanujan_nagell.pdf](beukers_1981_ramanujan_nagell.pdf).
IMPAN's article page offers the PDF "Free download under CC-BY license",
no version named (https://doi.org/10.4064/aa-38-4-389-410, read 2026-10-02). It
has 12 landscape PDF pages each carrying a two-page spread (PDF page 1 holds
printed page 388, the end of the preceding article, beside page 389; PDF page k
holds pages 386 + 2k and 387 + 2k; PDF page 12 holds page 410 beside the start
of the following article), with no text layer. The live matwbn file was not
compared byte for byte with the capture. The pages read carry no usage notice.
Every statement below was read on the page images.

## Digest and reading status

The paper studies x² − D = 2^n (D ∈ Z) in positive integers x, n
(Introduction, pages 389–390). The Ramanujan–Nagell equation x² + 7 = 2^n
has the five solutions (x, n) = (1, 3), (3, 4), (5, 5), (11, 7), (181, 15);
Apéry showed that for D < 0, D ≠ −7, there are at most two solutions, and
Browkin and Schinzel conjectured that there are two if and only if D = −23
or D = 1 − 2^k for some k > 3; Theorem 2 proves this conjecture for odd D.
For odd D > 0 Theorem 4 gives at most four solutions, infinitely many D
admit exactly four, and Theorem 3 classifies the D < 10^{12} with three or
four. Theorems 2–4 depend on Corollary 1 of Theorem 1,
n < 435 + 10 log|D|/log 2 for any solution, which makes each equation
solvable in finitely many steps, and Theorem 1 is a lower bound for the
approximation of √2 by rationals with power-of-two denominators, proved
by an adaptation of Siegel's hypergeometric method, the method Baker
refined for ∛2. Theorem 5 (§7) is an analog for other integers; the
appendix (§8, pages 408–409) tabulates all odd D with |D| < 1000 and two
or more solutions (Table I), powers of two and the nearest odd squares
(Table II), and the binary expansion of √2 (Table III).

§1 (pages 390–392) sets up the hypergeometric function
F(a, β, γ, z) = 1 + (aβ/(1·γ)) z + (a(a + 1)β(β + 1)/(1·2·γ(γ + 1))) z² + ...
Lemma 1: for positive integers n_1, n_2 with n = n_1 + n_2 and n_2 ≥ n_1,
G(z) = F(−1/2 − n_2, −n_1, −n, z) and H(z) = F(1/2 − n_1, −n_2, −n, z) are
polynomials of degrees n_1 and n_2 with G(z) − √(1 − z) H(z) =
z^{n+1} G(1) E(z), E(z) = F(n_2 + 1, n_1 + 1/2, n + 2, z)/F(n_2 + 1, n_1 +
1/2, n + 2, 1); Lemma 2 bounds the remainder and gives
G(1) = binom(n, n_1)^{−1} ∏_{m=1}^{n_1} (1 − 1/(2m)); Lemma 3: binom(n, n_1)
G(4z) and binom(n, n_1) H(4z) lie in Z[z];
[[beukers_1981_ramanujan_nagell/lemma_4|Lemma 4]] (page 392) is the
non-vanishing of the determinant G* H − H* G of two consecutive approximant
pairs. §2 (pages 392–394): Lemma 5 bounds binomial coefficients, and
Theorem 1 (page 392): for p an odd power of 2 and every x ∈ Z,
|x/p^{1/2} − 1| > 2^{−43.5}/p^{0.9}, proved from 181² + 7 = 2^{15}
(w = 2^{15}, δ = 7) with the approximants evaluated at δ/w. §3 (pages
394–395): Corollary 1, n < 435 + 10 log|D|/log 2 for any solution of
x² − D = 2^n, and Corollary 2, n < 18 + 2 log|D|/log 2 when |D| < 2^{96},
from Table III. §4 (pages 395–397): Theorem 2, for odd D ∈ N the equation
x² + D = 2^n has two or more solutions in positive integers iff D = 7, 23
or 2^k − 1 with k ≥ 4, the exceptional solutions listed. §5 (pages
397–401) prepares Theorem 3:
[[beukers_1981_ramanujan_nagell/lemma_6|Lemma 6]] (page 397), the
three-solution gap principle; Lemma 7 (page 399), that
(A + B√d)/2 = ((p + qB√d)/2)^a with a > 1, p ≡ qB (mod 2), d ≡ 1 (mod 8)
square-free, d > 1, forces a = 2 and p, q ∈ {−1, 1}; and
[[beukers_1981_ramanujan_nagell/lemma_8|Lemma 8]] (page 399), the
two-solution gap principle. §6 (pages 401–405): the type I, II, III families
of D with three or four solutions, Theorem 3 (page 402) — for odd D ∈ N a
type I, II, III equation has at most 5, 4, 4 solutions and any other at most
3, and for D < 10^{12} exactly 4, 3, 3 and at most 2 — and Theorem 4
(page 403), at most four solutions for every odd D ∈ N, by a 2-adic power
series argument on √(1 + z² − 6z). §7 (pages 405–408): Theorem 5, the
analog of Theorem 1 for odd powers of an integer N under a hypothesis
x² + Δ = w. The conventions matter for reuse: D is fixed and the unknowns
are a square and a power of two; Lemmas 6 and 8 assume D ≡ 1 (mod 8) and D
not a square, which for odd x with k ≥ 3 is the residue forced by the
equation itself.

The corpus names the paper in one place and imports nothing from it.
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|The
pair_rigidity_saturation route]], in the survey-level novelty pass that
discharges its literature obligation for congruences 3^n ≡ −a (mod 2^k)
with small a, records that its cross-d rigidity engine "is printed in three
costumes": Bennett 2001 (display (3.5) and Lemma 4.1), carded on
[[bennett_2001_pillai_exponential_equations/_index|the Bennett card]];
this paper's "Lemmas 4/6/8: the 2-adic gap principle and Padé determinant";
and de Weger's CWI Tract 65, §3.9 and §3.11, carded on
[[de_weger_1989_algorithms_diophantine_equations/_index|the de Weger
card]] — while the route's own statement (two pure-form hits with free small
cofactors at spacing s force a_d = 3^s a_e) is located in no print. The
route consumes the three lemmas as names in that verdict, not as inputs.

Against the route's label, the three lemmas divide as follows: Lemma 4 is
the Padé determinant; Lemma 6 is the gap principle proved by congruences
modulo powers of 2; Lemma 8 is a gap principle too, but its proof runs
through the unit group of Q(√d) (Lemma 7), not through a 2-adic argument.
All three concern x² − D = 2^n with a fixed D, so the route's congruence
shape, powers of 3 near −a modulo 2^k, is a different object; the route
itself draws that line by saying its statement is unlocated.

**Misprints in the print.** Read once against the PDF and not checked again.
Each item gives the page, what the print has and the intended reading.

- Page 398: the print has "by (8)" followed by `2^{l−2} < 2^{2l}`. The
  intended right side is `2^{21}`, with the digits 2 and 1.
- Page 400: the print has `α = (r′, n′ − 2/e)` and `β = (r, n − 2/e)`. The
  intended reading is `α = (r′, (n′ − 2)/e)` and `β = (r, (n − 2)/e)`.
- Page 401: the print has `−2^{k+l} − 2^{k+1}`. The intended reading is
  `−2^{k+l+1} − 2^{k+1}`.
- Page 402: the print has `2^n = 1 − D ≢ 0 (mod 8)` with an equality sign.
  The intended reading is the congruence `2^n ≡ 1 − D ≢ 0 (mod 8)`.

**Read status: claims checked.** Lemmas 1–4 (pages 390–392), Theorem 1
(page 392), Corollaries 1–2 (pages 394–395), Theorem 2 (page 395), Lemmas
6–8 (pages 397–399), Theorems 3–4 (pages 402–403) and Theorem 5 (page 405)
were read clause by clause on the page images of the spreads, the pages
carrying Lemmas 1, 4, 6, 7 and 8 at higher resolution. No proof
is verified, and the tables of the appendix were not checked.

## Extracted results

- [[beukers_1981_ramanujan_nagell/lemma_4|Lemma 4: the Padé determinant of consecutive approximant pairs]].
- [[beukers_1981_ramanujan_nagell/lemma_6|Lemma 6: the three-solution gap principle for x² − D = 2^n]].
- [[beukers_1981_ramanujan_nagell/lemma_8|Lemma 8: the two-solution gap principle from the unit group of Q(√d)]].
