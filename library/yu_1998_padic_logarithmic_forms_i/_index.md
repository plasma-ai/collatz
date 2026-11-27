---
name: yu_1998_padic_logarithmic_forms_i
title: "Yu (1998): p-adic logarithmic forms and group varieties I"
desc: |
  Kunrui Yu (1998), J. Reine Angew. Math. 502, 29–92: the first paper of
  the p-adic logarithmic forms and group varieties series; Theorem 1
  (page 31) bounds ord_𝔭 Ξ, Ξ = α_1^{b_1} ⋯ α_n^{b_n} − 1 ≠ 0, by C(n,
  d, 𝔭) h′(α_1) ⋯ h′(α_n) log B with the explicit constant (1.10) under
  (1.2) and (1.9), and Theorem 2 (pages 31–32) is the δ-form with B_n
  and Ψ. L12989 consumes Theorem 1 for a fixed-prime exchange-price bound.
  Publisher's PDF read; claims checked, no proof read.
tags: []
sources: []
license: reserved
created: 2026-09-22T20:21:41Z
updated: 2026-10-30T00:23:12Z
---

# Yu (1998): p-adic logarithmic forms and group varieties I

[[_index|..]]

***

## Source and access

Kunrui Yu, *P-adic logarithmic forms and group varieties I*, Journal für
die reine und angewandte Mathematik **502** (1998), 29–92. DOI
[10.1515/crll.1998.090](https://doi.org/10.1515/crll.1998.090). The
first page prints the running head "J. reine angew. Math. 502 (1998),
29–92", "Journal für die reine und angewandte Mathematik © Walter de
Gruyter Berlin · New York 1998", the title, the dedication "Dedicated to
Professor Alan Baker on the occasion of his forthcoming 60th birthday on
19 August 1999", "By Kunrui Yu at Hong Kong", the heading "1.
Introduction" and a grant footnote; the last page (92) prints the
references [14]–[26], the author's address at the Hong Kong University
of Science and Technology and "Eingegangen 9. Januar 1997, in
revidierter Fassung 5. November 1997". The copy read is the publisher's
PDF, De Gruyter's per-article download, fetched 2026-09-22 through
`https://doi.org/10.1515/crll.1998.090` (the paper is not open access;
the file prints no license notice, and this card claims no
redistribution right). It has 64 PDF pages carrying the printed pages
29–92, a 2009 Acrobat Distiller file whose text layer is glyph-coded
(none of its embedded fonts carries a ToUnicode map), so text extraction
returns glyph codes while the pages render normally: the paper can be
read only on the page images, and its identity was checked on the image
of the first page; no download stamp or license notice is printed on the
pages read. The copy read was
`yu_1998_padic_logarithmic_forms_i.pdf`
(378,656 bytes).

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

Parts II and III of the series are carded at
[[yu_1999_padic_logarithmic_forms_ii/_index|Yu (1999)]] and
[[yu_2007_padic_logarithmic_forms_iii/_index|Yu (2007)]], each card carrying its
own read status; the 1989 Acta Arith. paper the corpus consumes through de
Weger's tract is carded at
[[yu_1989_linear_forms_padic_logarithms/_index|Yu (1989)]]. The author is not
the Han Yu of [[yu_han_2021_tams_arxiv/_index|Han Yu (2021)]].

## Digest and reading status

The paper is the first of Yu's series on p-adic logarithmic forms and
group varieties. Its results are Theorems 1 and 2 of Section 1 (pages
31–32), both deduced in Sections 14 and 15 (pages 87–91) from the
central Theorem 7.1 (page 50), which Sections 8–13 (pages 50–87) prove
through Proposition 9.1 (page 58). Sections 2–6 (pages 33–49) supply the
tools: extrapolation and interpolation lemmas (Lemmas 2.1 and 2.2)
proved through a Schnirelman-integral analogue of the Cauchy formula
(2.2), Masser's discriminant lemma (Lemma 3.1), Lehmer's problem and
linear dependence of logarithms (Voutier's height bound (4.1), the
linear-dependence Lemma 4.1 with its coefficient bound, and Lemma 4.2's
bound of |Log α| by the height), the successive-minima and
Kummer-descent construction that defines ω_q(n) and c* (Section 5), and
the multiplicity estimate on group varieties (Proposition 6.1). Page
numbers below are the printed ones; PDF page k carries printed page k +
28.

Setting (pages 29–31). α_1, …, α_n (n ≥ 1) are non-zero algebraic
numbers in a number field K of degree d; 𝔭 is a prime ideal of O_K above
the rational prime p, with ramification index e_𝔭 and residue class
degree f_𝔭; ord_𝔭 α is the exponent of 𝔭 in the principal fractional
ideal (α), with ord_𝔭 0 = ∞, and on the completion K_𝔭, embedded in C_p,
ord_𝔭 γ = e_𝔭 ord_p γ with ord_p the exponential valuation of C_p. So
the print's ord_𝔭 is the order at the prime ideal, e_𝔭 times the p-adic
order, and equals it only when 𝔭 is unramified. Ξ = α_1^{b_1} ⋯
α_n^{b_n} − 1 (1.1) with rational integers b_j, and Ξ ≠ 0. Hypothesis
(1.2) on the ground field K holds throughout except in Sections 2, 3, 4
and 6, so it binds Theorems 1, 2 and 7.1: ζ_3 ∈ K when p = 2, and either
p^{f_𝔭} ≡ 3 (mod 4) or ζ_4 ∈ K when p > 2; the print does not spell out
the case K = Q, where it fails at p = 2 and holds at p > 2 exactly when
p ≡ 3 (mod 4). q = 2 for p > 2 and q = 3 for p = 2 (1.3); u is the
largest k with ζ_{q^k} ∈ K and α_0 = ζ_{q^u} (1.4); h′(α_j) =
max(h_0(α_j), f_𝔭 log p / d) (1.5), where h_0 is the absolute
logarithmic Weil height (1.6), the sum of log a_0 and of log max(1,
|α^{(i)}|) over the conjugates, divided by the degree, a_0 > 0 the
leading coefficient of the minimal polynomial over Z; Φ(𝔭) = p^{f_𝔭} − 1
(1.7); B ≥ max(|b_1|, …, |b_n|, 3) (1.8); and ω_q(n) (q = 2, 3) are the
sequences of positive rationals defined in Section 5, with ω_q(n) ≤
n!/2^{n−1} noted on page 31.

Theorem 1 (page 31). Under (1.9), ord_𝔭 α_j = 0 for 1 ≤ j ≤ n, and Ξ ≠
0, ord_𝔭 Ξ < C(n, d, 𝔭) h′(α_1) ⋯ h′(α_n) log B, where (1.10) sets C(n,
d, 𝔭) = c a^n · n^n (n+1)^{n+2}/n! · ω_q(n) · Φ(𝔭)/q^u · (d/(f_𝔭 log
p))^{n+2} · max(f_𝔭 log p, log(e^4 (n+1) d)), with a = 16 and c = 1544
for p > 2, a = 32 and c = 81 for p = 2, and a = 8(p − 1)/(p − 2)
admissible when p ≥ 5 and e_𝔭 = 1. Under the Kummer condition (1.11),
[K(α_0^{1/q}, α_1^{1/q}, …, α_n^{1/q}) : K] = q^{n+1}, the factor ω_q(n)
is dropped. (1.12) sets C*(n, d, 𝔭) = C(n, d, 𝔭)/(n + 1). Though the
print does not say it, the leading n-dependence of C(n, d, 𝔭), the
factor a^n n^n (n+1)^{n+2} ω_q(n)/n! (n also enters the exponent n + 2
of d/(f_𝔭 log p) and the term log(e^4 (n+1) d)), is at most 2 (a/2)^n
n^n (n+1)^{n+2} by the page-31 bound on ω_q(n): the constant is
super-exponential in the number of logarithms. Page 30 displays a bound
the paper presents as a simple consequence of Theorem 1, ord_𝔭 Ξ < 12
(6(n+1) d/√(log p))^{2(n+1)} (p^{f_𝔭} − 1) log(e^5 nd) h_1 ⋯ h_n log B
with h_j = max(h_0(α_j), log p) and B satisfying (1.8); the display
stands before (1.2) and (1.9) are introduced and does not restate which
hypotheses of Theorem 1 it inherits beyond (1.8) for B.

Theorem 2 (pages 31–32). Under (1.9) and (1.13), ord_p b_n = min_j ord_p
b_j (the order at the rational prime, the b_j being rational integers),
with B, B_n and Ψ satisfying (1.14), max_j |b_j| ≤ B, |b_n| ≤ B_n ≤ B
and Ψ = p^{f_𝔭} (8 n³ d log(5d))^n, and Ξ ≠ 0: for every real δ with 0 <
δ ≤ d^{n−1} h′(α_1) ⋯ h′(α_{n−1}) f_𝔭 log p, ord_𝔭 Ξ < C*(n, d, 𝔭)
d^{−n} max(d^n h′(α_1) ⋯ h′(α_n) h̃, δ B/B_n), where h̃ = 3 log(δ^{−1} Ψ
(d^{n−1} h′(α_1) ⋯ h′(α_{n−1}))² B_n). Under (1.11), C* is divided by
ω_q(n) and Ψ may be taken as max(p^{f_𝔭}, (5n)^{2n} d). (1.14) does not
repeat the floor B ≥ 3 of (1.8). Page 32 adds that versions over K_0 =
Q(α_1, …, α_n) without (1.9), and versions for rational α_j, follow as
in [26], Section 4; the print does not state them.

Constants (pages 33, 42, 50, 54). Section 5 defines ω_q(1) = ω_q(2) = 1
and, for n > 2, ω_2(n) = 4^{s−n} (s + n + 1)!/(2s + 1)! with s = [1/4 +
√(n + 17/16)] (5.1, 5.3) and ω_3(n) = 6^{t−n} (2t + n + 1)!/(3t + 1)!
with t the unique rational integer at which g(t) = 9t³ − 8t² − (8n + 5)t
− 2n(n + 1) ≤ 0 < g(t + 1) (5.2, 5.4). Page 33 explains ω_q(n) as the
reduced cost of removing (1.11), basically n!/2^{n−1} in [25] and [26],
and records ω_2(n)/(n!/2^{n−1}) ≤ n^{−√n} for n ≥ 83 and
ω_3(n)/(n!/2^{n−1}) ≤ (2/3)^n n^{−n^{2/3}} for n ≥ 2833. Theorem 7.1
(page 50), the central result, assumes (1.9), (1.13), multiplicatively
independent α_j and b_j not all zero, and gives ord_𝔭 Ξ < C*(n, d, 𝔭)
h′(α_1) ⋯ h′(α_n) (h* + log c*) (7.1), with c* from (5.24) (page 47, not
read) and h* the maximum of log((f_𝔭 log p/(2d)) max_{j<n}
(|b_n|/h′(α_j) + |b_j|/h′(α_n))), log B°, 6n log(5n) + 1.2 log d and 2
f_𝔭 log p (7.2), B° the least non-zero |b_j| (7.3); under (1.11) C* is
divided by ω_q(n) and log c* is dropped. Section 14 reduces Theorem 1 to
the multiplicatively independent case (Lemma 14.1, page 87), notes on
page 88 that (1.13) may be assumed because Theorem 1's inequality is
symmetric in the α_j, and closes on page 89 with the comparison constant
c̃ of (14.9); Section 15 does the same for Theorem 2 (Lemma 15.1, page
89; pages 90–91). The table (9.2) on page 54 prints the parameters c_0,
…, c_5 and the bounds f_6 ≤ 598, 461, 430 (block I: p = 3, or p = 5 with
e_𝔭 ≥ 2), 1072, 845, 837 (block II: p ≥ 5 with e_𝔭 = 1), 1544, 1249,
1197 (block III: p ≥ 7 with e_𝔭 ≥ 2) and 81, 60, 55 (block IV: p = 2)
over the ranges 2 ≤ r ≤ 6, 7 ≤ r ≤ 15 and r ≥ 16; the largest entries of
the p > 2 and p = 2 blocks are the values c = 1544 and c = 81 of (1.10),
and how they enter is proof matter not checked here. Page 50 also fixes
θ by (8.1): (1 + 10^{−100}/(2n)) θ = (p − 2)/(p − 1) if p ≥ 5 with e_𝔭 =
1 and p^κ/(2e_𝔭) otherwise, κ the integer with φ(p^κ) ≤ 2e_𝔭 <
φ(p^{κ+1}) (Lemma 8.1); page 33 announces that part II replaces the term
n^{n−1} in C(n, d, 𝔭) and C*(n, d, 𝔭) by c_𝔭^{n−1} with c_𝔭 = 2eθ e_𝔭
f_𝔭 log p, an improvement when n > c_𝔭.

Tools (pages 33–34, 39, 41–42, 48). Section 2 integrates a C_p-valued
function over a discrete circle, the points γ + Γξ with ξ running over
the m-th roots of unity, as the limit over m with |m|_p = 1 of the
average of its values (the Schnirelman integral); (2.1) bounds the
integral by the supremum of |f|_p on the circle, and (2.2) writes the
k-th derivative of an analytic f at a point inside the circle as k!
times such an integral, the analogue of the Cauchy formula. Lemma 2.1
(page 34) carries a normal function F from the points r p^θ, |r| ≤ R,
with derivatives to order M, to the fractional points (l/q) p^θ, l ∈ Z
and q a prime other than p: under the hypothesis (2.3) on the orders of
those derivatives, ord_p F((l/q) p^θ) ≥ (M + 1)(2R + 1) θ for all l ∈ Z.
Lemma 3.1 (page 39) is Masser's, printed with Masser's proof: when a number
field of degree d has generators over Q whose absolute heights H(α) =
e^{h_0(α)} are at most H, its discriminant is bounded in absolute value
by d^d H^{2d(d−1)}; it serves the discriminant in the Bombieri–Vaaler
form of Siegel's lemma, and page 41 notes that it improves Silverman
[15], Theorem 2 in the case F = Q with S_Q the archimedean valuation
alone, and [5], Lemma 2. Section 4 (page 41) records Voutier's [17]
Corollary 1, h_0(α) > 2/(δ (log(3δ))³) for α of degree δ ≥ 2 that is not
a root of unity, and combines it with h_0(β) ≥ log 2 for rational β ≠ 0,
±1 into (4.1), h_0(α) > 2/(δ (log(5δ))³) for every non-zero algebraic α
of degree δ that is not a root of unity. Lemma 4.1: if l_1, …, l_m ∈ C
are linearly dependent over Q with every e^{l_j} ∈ K, then there are
integers t_1, …, t_m, not all zero, with t_1 l_1 + ⋯ + t_m l_m = 0 and
|t_k| ≤ (4(m − 1) d² log log(6d))^{m−1} V_1 ⋯ V_m/V_k for 1 ≤ k ≤ m,
where V_j = max(h_0(e^{l_j}), |l_j|/(2πd)) (4.2); the proof adjusts
Waldschmidt [18], Lemma 4.1 by (4.1). Lemma 4.2 (page 42): for non-zero
α ∈ K, |Log α|/(2πd) ≤ max(h_0(α), log 2/d), Log the branch with
argument in (−π, π]; with (1.5) and (4.2) this gives (4.3), V(Log α) ≤
h′(α). Section 6 (page 48) restates, after [5], the multiplicity
estimate of [21] as Proposition 6.1, for a non-zero polynomial in C[Y_0,
…, Y_r] of degree at most D_j in Y_j, differential operators built from
a linear form with rational coefficients, and multiplicatively
independent algebraic θ_1, …, θ_r; its alternatives, (6.3) at the foot
of page 48 and (6.4) on page 49, not read.

Relation to the earlier papers (pages 29, 32–33, 91–92). [24] is Yu's
Linear forms in p-adic logarithms (Acta Arith. 53 (1989)), and [25] and
[26] are its sequels II and III (Compositio Math. 74 (1990) and 91
(1994)); [24] is carded at
[[yu_1989_linear_forms_padic_logarithms/_index|Yu (1989)]]. The
gains over [26] are the deletion of the factors log V and log V_{n−1}
from [26]'s Theorems 1 and 2, by Kummer descent as in Baker–Wüstholz [5]
with the Vahlen–Capelli theorem behind (1.2) (equivalent to [26],
(0.3)°), the Schnirelman-integral Lemma 2.1 in place of [24], Lemma 1.4,
extrapolation at fractional points s/q over all prime ideals above 𝔭,
and smaller a and c than [26], Theorem 2.1's a = 40, c = 199586 (p > 2)
and a = 48, c = 105204 (p = 2). The modified height (1.5) drops the
complex-logarithm term of [26], (0.7)* and (0.9)*.

**Hooks.**
[[../wiki/theory/g2_divergence/L12989_fixed_prime_exchange_price/_index|L12989 consumes Theorem 1]]
to bound the native valuation of a ratio of units supported on a fixed finite
prime set. It checks the field condition separately over Q at 3 and over
Q(zeta_3) at 2, the unit hypotheses, the coefficient bound and nonvanishing;
the result is an inverse-polylogarithmic lower bound for the complete exchange
price, not an orbit-exclusion or source-recurrence theorem. The setting and
Theorem 1 on printed pages 30--31 were checked on the page images for this
specialization on 2026-10-30. No proof of the imported theorem was verified.
The following pages also name the paper.
[[diophantine_linear_forms|The linear-forms shelf]] carries a
hook that transcribes Theorem 1 as a bound on ord_𝔭(α_1^{b_1} ⋯
α_n^{b_n} − 1) by C(n, d, 𝔭) h′(α_1) ⋯ h′(α_n) log B with the constant
(1.10) under the hypotheses (1.2), (1.8), (1.9) and Ξ ≠ 0, and Theorem
2 as the δ-form: the page, label, shape, equation number, order and
constant at the prime ideal and hypotheses agree with the print, and
its parenthetical read status matches this card's.
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/moved_corner_residue_pincer/_index|L528's
moved_corner_residue_pincer route]] lists the series "Yu I: J. reine
angew. Math. 502 (1998), II: Acta Arith. 89 (1999), III: Forum Math. 19
(2007)" as the lineage of the Acta Math. 211 (2013) constant "~(38n)^n"
in a theorem-level comparison of published constants; the journal,
volume and year agree with the running head, the 2013 constant is not in
this print, and (1.10) has the super-exponential n-dependence the route
ascribes to the lineage.
[[yu_2007_padic_logarithmic_forms_iii/_index|The Yu (2007)
card]] and [[yu_1999_padic_logarithmic_forms_ii/_index|the Yu
(1999) card]] name this paper as part I with the same bibliographic
data, which agree with the print (the DOI is the publisher's and is not
printed), and the Yu (1999) card's "refining the 1998 part I" matches
the page-33 announcement.
[[yu_1989_linear_forms_padic_logarithms/_index|The Yu (1989)
card]] names the series as later work than the theorem
[[../wiki/theory/g1_tower/L591_linear_forms_import_row/_index|L591]] consumes
through de Weger's tract, as the received date 9 January 1997 and the
citation of [24] confirm.
[[gyory_yu_2006_s_unit_decomposable_form_bounds/_index|The
Győry–Yu (2006) card]] says that paper cites neither part I nor part II,
which nothing in this print can check, and records no statement of part
I. Theorem 2 and the central Theorem 7.1 have no direct corpus consumer here.

**Read status: claims checked.** Pages 29–34, 39, 41, 42, 48, 50, 51, 54
and 87–92 were read on the page images. Read clause by clause: the
setting (1.1)–(1.8) with the ord_𝔭 convention (pages 29–31); Theorem 1
with (1.9)–(1.12) (page 31); Theorem 2 with (1.13)–(1.14), its δ-range
and h̃ (pages 31–32); the definitions (5.1)–(5.4) of ω_q(n) (page 42);
Theorem 7.1 with (7.1)–(7.3) and θ by (8.1) with Lemma 8.1's κ (page
50); and the table (9.2) as printed (page 54). Read as statements only:
the displayed consequence on page 30, the comparison with [26] and the
part II announcement on pages 32–33, the Schnirelman integral with
(2.1), (2.2) and Lemma 2.1 (pages 33–34), Lemma 3.1 (page 39), (4.1) and
Lemmas 4.1 and 4.2 with (4.2) and (4.3) (pages 41–42), the setting of
Section 6 and the hypotheses of Proposition 6.1 (page 48), Lemmas 14.1
and 15.1 with the structure of Sections 14 and 15 (pages 87–91), and the
references (pages 91–92). The checked statements were compared with the
shelf hook's transcription and
the bibliographic mentions recorded above. Pages 35–38, 40, 43–47, 49,
52–53 and 55–86 were scanned at thumbnail resolution only, to map the
sections; every proof, Lemma 2.2, the alternatives (6.3)–(6.4) of
Proposition 6.1 (pages 48–49), Lemmas 8.2, 10.1 and 11.1–11.4,
Proposition 9.1, and the rest of Section 5 including c* (5.24) are
unread, and no proof is verified. This card extracts no result page.
