---
name: abouzaid_2006_jtnb
title: "Abouzaid (2006): Lucas and Lehmer numbers without primitive divisor"
desc: |
  Abouzaid (2006): the complete lists of n-defective Lucas pairs for
  n in {2, 3, 4, 6} and Lehmer pairs for n in {3, 4, 5, 6, 8, 10, 12},
  redoing Bilu–Hanrot–Voutier's small-index cases with the corrections
  set in bold; Théorème 4.1 with its two tables is the corrected table
  that L75's Zsigmondy backbone cites. The paper prints no theorem
  numbered 1.4 and cites the n > 30 result from Bilu–Hanrot–Voutier.
tags: []
sources: []
license: reserved
created: 2026-09-09T20:24:11Z
updated: 2026-10-13T05:32:04Z
---

# Abouzaid (2006): Lucas and Lehmer numbers without primitive divisor

[[_index|..]]

[[abouzaid_2006_jtnb/theoreme_4_1|theoreme_4_1]]: Théorème 4.1 (pages 312–313): every Lucas pair is 1-defective and
every Lehmer pair 1- and 2-defective; up to equivalence the n-defective
Lucas pairs for n in {2, 3, 4, 6} and Lehmer pairs for
n in {3, 4, 5, 6, 8, 10, 12} are the (a, b) of the two printed tables.

***

## Source and access

Mourad Abouzaid, *Les nombres de Lucas et Lehmer sans diviseur primitif*,
Journal de Théorie des Nombres de Bordeaux **18** (2006), no. 2, 299–313.
DOI [10.5802/jtnb.545](https://doi.org/10.5802/jtnb.545) (Crossref; the
print's header reads "Journal de Théorie des Nombres de Bordeaux 18
(2006), 299-313", the manuscript was received 5 October 2004, and the
Numdam item is JTNB_2006__18_2_299_0). The inspected copy is the
journal's file at the Centre Mersenne
(`https://jtnb.centre-mersenne.org/item/10.5802/jtnb.545.pdf`, the link
Crossref records for the DOI). The copy's retrieval date was not recorded. The
copy read was `abouzaid_2006_jtnb.pdf` (556,620 bytes). It
has 16 PDF pages (a cedram cover sheet, then pages 299–313; printed page
n is PDF page n − 297), produced by NUMDAM from the author's TeX with a
reliable text layer. The statements below were read on the page images,
where the bold type that marks the corrections is visible. The cover
sheet prints this notice, quoted verbatim: "© Université Bordeaux 1,
2006, tous droits réservés. L'accès aux articles de la revue « Journal
de Théorie des Nombres de Bordeaux » (http://jtnb.cedram.org/), implique
l'accord avec les conditions générales d'utilisation
(http://jtnb.cedram.org/legal/). Toute reproduction en tout ou partie
cet article sous quelque forme que ce soit pour tout usage autre que
l'utilisation à fin strictement personnelle du copiste est constitutive
d'une infraction pénale. Toute copie ou impression de ce fichier doit
contenir la présente mention de copyright." (© Université Bordeaux 1,
2006, all rights reserved. Access to the articles of the journal implies
agreement with the general terms of use. Any reproduction of all or part
of this article, in any form and for any use other than the strictly
personal use of the copier, is a criminal offence. Every copy or
printout of this file must carry this copyright notice.) The card
records the notice as printed and infers no license from it.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Definitions (pages 299–300). A Lucas pair is a pair (α, β) of algebraic
integers, roots of a degree-two polynomial with positive discriminant,
with α + β and αβ in Z − {0} coprime and α/β not a root of unity; its
Lucas numbers are u_n = u_n(α, β) = (α^n − β^n)/(α − β), and a prime
divisor of u_n is primitive if it does not divide (α − β)² u_1 ⋯ u_{n−1}.
A Lehmer pair is a pair of algebraic integers, roots of a degree-two
polynomial with strictly positive discriminant, with (α + β)² and αβ in
Z − {0} coprime and α/β not a root of unity; its Lehmer numbers are
ũ_n = (α^n − β^n)/(α − β) for n odd and (α^n − β^n)/(α² − β²) for n
even, and a prime divisor of ũ_n is primitive if it does not divide
(α² − β²)² ũ_1 ⋯ ũ_{n−1}. A pair is n-defective when the n-th term of
its sequence has no primitive divisor (page 300). Page 300 also recalls
Schinzel's [7] extension of both definitions to negative discriminants:
the definitions as written require a positive discriminant, while the
tables of Théorème 4.1 contain pairs with b < 0, where b = (α − β)² is
the discriminant in the coordinates of Section 3. The abstract and page
300 recall that Bilu, Hanrot and Voutier [1] proved that for every Lucas
or Lehmer pair and every n > 30 the n-th term has a primitive divisor,
and that Voutier [9] gives the exhaustive list of
n-defective Lucas pairs for 4 < n ≤ 30, n ≠ 6, and of n-defective Lehmer
pairs for 6 < n ≤ 30, n ∉ {8, 10, 12}. The paper's object (page 300) is
to redo in detail the proofs of [1] in order to fill the gaps left by
Voutier and give a complete list of the defective Lucas and Lehmer pairs:
"Les corrections apportées à [1] seront notées en gras, sauf dans le cas
n = 12 où l'approche est un peu différente." A remark (pages 300–301)
notes that every Lucas pair is a Lehmer pair, with u_n = ũ_n for n odd
and u_n = (α + β) ũ_n for n even, so that for n ≠ 2 a Lucas pair is
n-defective if and only if it is n-defective as a Lehmer pair. The paper
prints no theorem numbered 1.4; the n > 30 statement is cited from [1].

Section 2 (pages 301–307) develops the arithmetic of Lehmer sequences
(Proposition 2.1, Corollaries 2.1–2.3, Proposition 2.2) and proves the
cyclotomic criterion, Théorème 2.1 (page 306): for an integer n > 4
distinct from 6 and 12, a Lehmer pair (α, β) is n-defective if and only
if Φ_n(α, β) ∈ {±1, ±P′(n)}, and it is 12-defective if and only if
Φ_12(α, β) ∈ {±1, ±2, ±3, ±6}, with Φ_n the homogeneous cyclotomic
polynomial of (1.1)–(1.2), and P′(n) = P(n/(n, 3)) with P(n) the
largest prime divisor of n (page 305). Section 3 (pages 307–312) treats
the cases n = 2, 3, 4, 5, 6, 8, 10, 12 in the coordinates (a, b): a
Lehmer pair is written α, β = (√a ± √b)/2 with p = (α + β)², q = αβ ≠ 0,
a = p and b = p − 4q; a Lucas pair is written α, β = (a ± √b)/2 with
m = α + β = √p, a = m and b = m² − 4q (page 307). Equivalent pairs
(α_1/α_2 = β_1/β_2 = ±1, or in {±1, ±i} for Lehmer pairs) are defective
together, and the restrictions (3.1)
(p, q) ∉ {±(1, 1), ±(2, 1), ±(3, 1), ±(4, 1)}, (3.2)
(m, q) ∉ {(1, 1), (2, 1)} for Lucas pairs with m > 0, and (3.3)
(ũ_n, q) = (Φ_n, q) = (p, q) = 1 govern the case analyses (pages
307–308). The corrections set in bold are: in the Lucas case n = 3
(page 308), "En particulier, m = 1 est permis" for k = 0, ε = −1, and
"En particulier, ε = −1 permet (k, m) = (1, 2)"; in the Lucas case n = 4
(page 309), "En particulier, ε = −1 permet m = 2"; in the Lehmer case
n = 6 (page 310), "Pour k = 1, (3.1) impose q ≠ −1" and "Pour l = 1,
(3.1) impose q ≠ −1"; and in the Lucas case n = 6 (page 310), "On a donc
(a, b) = (m, (1/3)((−2)^{k+2} − m²)), m ≡ ±1 mod 6 et pour k = 1, (3.2)
impose m ≠ 1". The case n = 12 (pages 311–312) carries no bold, as
announced. Section 4 states the result as
[[abouzaid_2006_jtnb/theoreme_4_1|Théorème 4.1]] (pages
312–313): every Lucas pair is 1-defective and every Lehmer pair 1- and
2-defective; up to equivalence the n-defective Lucas pairs for
n ∈ {2, 3, 4, 6} and the n-defective Lehmer pairs for
n ∈ {3, 4, 5, 6, 8, 10, 12} are the pairs (a, b) of two tables. So the
paper's corrections bear on the small indices, the range of Theorem 1.3
of the Bilu–Hanrot–Voutier report (its Tables 3 and 4) on the
[[bilu_hanrot_voutier_2001_primitive_divisors/_index|Bilu–Hanrot–Voutier
card]]; Voutier's tables for the other indices up to 30
([[bilu_hanrot_voutier_2001_primitive_divisors/theorem_c|Theorem
C there]]) are cited as exhaustive and are not corrected here.

Against the report's Table 3 as transcribed on
[[bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_3|the
BHV card's Theorem 1.3 page]], the Lucas table of Théorème 4.1 differs
as follows (a comparison made for this card): for n = 3 it adds the row
(m, −4 − 3m²) and the sign ε in (m, 4·3^k·ε − 3m²), with
(ε, k, m) ≠ (1, 1, 2) in place of (k, m) ≠ (1, 2); for n = 4 it adds the
sign ε to both rows, with (ε, m) ≠ (1, 2) in place of m > 2; for n = 6 it
replaces (4^{k+1} − m²)/3 by ((−2)^{k+2} − m²)/3 with k > 0 and
(k, m) ≠ (1, 1), and adds the sign ε to the two rows with m ≡ 0 mod 3;
the rows for n = 2 agree. Every entry so added has b < 0, so no pair of
coprime rational integers α > β ≥ 1, for which b = (α − β)² > 0, is
added, and the BHV card's reading of Zsigmondy's exceptions in Table 3
survives the corrections. The report's Table 4 is not transcribed on
that card, so the Lehmer table is not compared here.

The corpus consumes the corrected tables through one theory page.
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] lists, among the
citable carriers of its external input [Z], the Bilu–Hanrot–Voutier
"complete defective-pair tables for 2 <= m <= 30 as corrected by
Abouzaid 2006 together with their Theorem 1.4"; the theorem so named is
Bilu–Hanrot–Voutier's
([[bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_4|Theorem
1.4 on that card]]), and what this paper supplies is the corrected
small-index tables. [[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_proof|L75's
proof]] applies "the corrected BHV/Abouzaid tables" in its closing
remark to the Lucas pair (α, β) = (3, 2), whose u_m = 3^m − 2^m: in the
coordinates of the Lucas table this pair is (a, b) = (m, m² − 4q) = (5, 1)
with q = 6, and it matches no row (a check made for this card): the
n = 2 rows need a = 1 or a = 2^k; at m = 5 the n = 3 rows give b = −79,
b = −71 or b = 4·3^k·ε − 75 ≠ 1; the n = 4 rows need 2ε − 25 = 1 or m
even; and the n = 6 rows give b = −7, need (−2)^{k+2} = 28 or need
m ≡ 0 mod 3. With Voutier's list for 4 < n ≤ 30, n ≠ 6, where the BHV
card records the same absence, and Theorem 1.4 for n > 30, the pair is
n-defective for no n ≥ 2, as the remark states. The
[[../wiki/research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|bhv_primitive_ladder
door]] names "Bilu-Hanrot-Voutier 2001 (with Abouzaid 2006's
corrections to the small-index tables)" as the strongest classical
primitive-divisor machinery and walls its transport to the coprime
directions; it consumes no statement of this paper.

**Read status: claims checked.** The definitions and the program of
pages 299–301, the coordinates and restrictions (3.1)–(3.3) of pages
307–308, the case analyses of pages 308–312 (read for the bold marks and
the printed (a, b) forms, not audited as proofs) and Théorème 4.1 with
both tables on pages 312–313 were read on the page images, as were the
statement of Théorème 2.1 (page 306) and the definition of P′(n) before
it (page 305). Proposition 2.1, Corollaries 2.1–2.3 and Proposition 2.2
(pages 301–305) were not read beyond their headings, and no proof is
verified.

## Extracted result

- [[abouzaid_2006_jtnb/theoreme_4_1|Théorème 4.1: the complete small-index defective-pair tables]].
