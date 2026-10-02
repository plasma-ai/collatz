---
name: library/bilu_hanrot_voutier_2001_primitive_divisors
title: "Bilu–Hanrot–Voutier (2001): Lucas and Lehmer primitive divisors"
desc: |
  Bilu–Hanrot–Voutier (2001): every Lucas and Lehmer number of index n > 30
  has a primitive divisor, and the defective pairs for n <= 30 are tabulated;
  the citable backbone of L75's Zsigmondy input.
tags: []
sources: []
license: reserved
created: 2026-09-09T15:23:06Z
updated: 2026-09-09T19:02:04Z
---

# Bilu–Hanrot–Voutier (2001): Lucas and Lehmer primitive divisors

[[library/_index|..]]

[[library/bilu_hanrot_voutier_2001_primitive_divisors/bilu_hanrot_voutier_2001_primitive_divisors.pdf|bilu_hanrot_voutier_2001_primitive_divisors.pdf]]: ...

[[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_3|theorem_1_3]]: Every Lucas pair is 1-defective and every Lehmer pair 1- and 2-defective;
the n-defective Lucas pairs for n in {2, 3, 4, 6} (Table 3) and Lehmer
pairs for n in {3, 4, 5, 6, 8, 10, 12} (Table 4) are listed up to
equivalence.

[[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_4|theorem_1_4]]: For every integer n > 30, the n-th Lucas number and the n-th Lehmer number
of every Lucas or Lehmer pair has a primitive divisor, as printed in the
1999 report.

[[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_c|theorem_c]]: Voutier's 1995 classification, quoted as Theorem C: the n-defective Lucas
pairs for 4 < n <= 30, n != 6 (Table 1) and Lehmer pairs for 6 < n <= 30,
n != 8, 10, 12 (Table 2), up to equivalence.

***

## Source and access

Yuri Bilu, Guillaume Hanrot and Paul M. Voutier, with an appendix by
Maurice Mignotte, *Existence of primitive divisors of Lucas and Lehmer
numbers*, Journal für die reine und angewandte Mathematik **539** (2001),
DOI [10.1515/crll.2001.080](https://doi.org/10.1515/crll.2001.080). No
corpus page prints a page range (L75 cites the paper only as
"Bilu-Hanrot-Voutier 2001"); the range 75–122 is taken from reference
[5] of the Stewart 2013 card's bundled PDF, Crossref lists volume 2001,
issue 539 and no page field, and the journal version is not open access
and was not inspected.

The inspected copy is the authors' INRIA research report RR-3792
("Existence of primitive divisors of Lucas and Lehmer numbers", November
1999, 41 pages), deposited in HAL as
[inria-00072867](https://inria.hal.science/inria-00072867) (version 1,
submitted 24 May 2006) and fetched from its file link
(`https://inria.hal.science/inria-00072867/file/RR-3792.pdf`). Held as
[bilu_hanrot_voutier_2001_primitive_divisors.pdf](bilu_hanrot_voutier_2001_primitive_divisors.pdf):
815,492 bytes, SHA-256
`7394f551d71c49de5f204819f0cb38184d463c3488c6fc9f3ac832603d20c4a1`. It has
45 PDF pages (HAL cover sheet, INRIA cover, then the report, whose page n
is PDF page n + 3). The report's fonts are bitmaps, so its text layer is
unusable and every statement below was read on the page images. The HAL
cover sheet carries HAL's standard deposit statement and no license line, and
none is inferred. Theorem and table numbers are the report's; the published
version's numbering and tables were not checked against it.

## Digest and reading status

A Lucas pair is a pair (α, β) of algebraic integers such that α + β and
αβ are non-zero coprime rational integers and α/β is not a root of unity;
its Lucas numbers are u_n = (α^n − β^n)/(α − β). A Lehmer pair has
(α + β)² and αβ non-zero coprime rational integers, and its Lehmer numbers
ũ_n divide α^n − β^n by α − β for odd n and by α² − β² for even n (page
3). A prime p is a primitive divisor of u_n if p divides u_n but not
(α − β)² u_1 ⋯ u_{n−1} (of ũ_n: not (α² − β²)² ũ_1 ⋯ ũ_{n−1}); a pair
whose n-th number has no primitive divisor is n-defective, and n is
totally non-defective if no Lucas and no Lehmer pair is n-defective
(pages 4–5). Two Lucas pairs are equivalent if α_1/α_2 = β_1/β_2 = ±1
(Lehmer pairs: in {±1, ±√−1}), and equivalent pairs are defective
together (page 5).

The introduction recalls the classical results, lettering the statements
that are quoted but not proved in the paper: Zsigmondy [44] proved that
u_n(α, β) has a primitive divisor for n > 6 when α, β ∈ Z, "best
possible, since 2^6 − 1 = (2² − 1)²(2³ − 1)", the same result being
obtained independently by Birkhoff and Vandiver [9] in 1904 (page 4);
Theorem A (Carmichael, Ward): for n > 12 there are no n-defective real
pairs; Theorem B (Voutier [40]): none for n > 30030; and
[[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_c|Theorem C
(Voutier [38])]]: for 4 < n ≤ 30, n ≠ 6, every n-defective Lucas pair is
equivalent to ((a − √b)/2, (a + √b)/2) with (a, b) in Table 1, and for
6 < n ≤ 30, n ≠ 8, 10, 12, every n-defective Lehmer pair is equivalent to
((√a − √b)/2, (√a + √b)/2) with (a, b) in Table 2. The paper's own
[[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_3|Theorem
1.3]] settles the remaining small indices (every Lucas pair is
1-defective and every Lehmer pair 1- and 2-defective; Tables 3 and 4 list
the n-defective Lucas pairs for n ∈ {2, 3, 4, 6} and Lehmer pairs for
n ∈ {3, 4, 5, 6, 8, 10, 12}), and its main result,
[[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_4|Theorem
1.4]], states that every integer n > 30 is totally non-defective;
"Theorems C, 1.3 and 1.4 taken together completely solve the main
problem" (page 6). The proof (Sections 2–8) runs through a cyclotomic
criterion and norm equation, a reduction to odd square-free n, the
closeness of β/α to a primitive n-th root of unity, a lower bound for
arg(β/α)^n from the Laurent–Mignotte–Nesterenko two-logarithm estimate in
the form refined in Mignotte's appendix (settling all odd square-free
n > 2145 and all primes n > 787), and the numerical solution of Thue
equations of very high degree for the remaining n (page 7). None of it is
reproduced here.

The corpus consumes the paper as the citation backbone of the classical
external input [Z] of [[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]],
which lists three citable carriers, in this order and pairing: the range
form n > 6 with its sharpness example 2^6 − 1 = 63 = 7 · 9, which the
paper prints as Zsigmondy's and Birkhoff–Vandiver's theorem rather than
as a result of its own; the complete defective-pair tables for
2 ≤ n ≤ 30 "as corrected by Abouzaid 2006" together with Theorem 1.4
(every n > 30 totally non-defective), the tables being Tables 1–2 of the
quoted Theorem C with Tables 3–4 of Theorem 1.3 and the corrections not
inspected by this card; and Stewart's P-form P(a^m − b^m) ≥ m + 1 for
m > 2 (Stewart 2013, display (2)), which absorbs the (2, 1, 6) exception
exactly.
[[theory/g0_cycles/L75_ray_zsygmondy/_proof|L75's proof]] uses
these only in its closing remark: (α, β) = (3, 2) is a Lucas pair with
u_m = 3^m − 2^m and (α − β)² = 1, so for m ≥ 2 a primitive divisor in the
paper's sense is a prime of 3^m − 2^m dividing no 3^j − 2^j with j < m.
In the tables' coordinates this pair is (a, b) = (α + β, (α − β)²) =
(5, 1), whose normal form ((5 − 1)/2, (5 + 1)/2) = (2, 3) is the same
pair with α and β exchanged; (5, 1) occurs in no row of Table 1 and
matches no entry of Table 3 as printed in the report (checked here entry
by entry: the n = 2 entries need a = 1 or a = 2^k; at m = 5 the entries
(m, 4 − 3m²), (m, 2 − m²), (m, (4 − m²)/3) give b = −71, −23, −7, the
entries (m, 4 · 3^k − 3m²) and (m, (4^{k+1} − m²)/3) would need 3^k = 19
or 4^{k+1} = 28, and the remaining entries need m even or divisible by
3), so the report's tables with Theorem 1.4 give u_m a primitive divisor
for every m ≥ 2, as L75's remark states. The ray argument of L75(i)–(ii)
consumes the a^m − b^m form directly and never the Lucas-pair machinery.
The
[[research/g0_cycles/ray_zsygmondy_l75/doors/bhv_primitive_ladder/_index|bhv_primitive_ladder
door]] restates the Lucas-pair definition and the n > 30 theorem
faithfully and walls the transport to the coprime directions, where no
pair realizes 2^n − 3^k; the
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/korobov_repetend_reformulation/_index|korobov_repetend_reformulation
route]] names the paper only as the genre's sharpest effective member,
binary recurrences only, in its prime-support-vacuum note; and the
[[research/spine_potential/g1_tower_kill_l527/leads/valuation_axis_ceiling/_index|valuation_axis_ceiling
lead]] records a Zsigmondy/BHV import in its sweep of kills, rejected
for the g1 horn because the primes go into the carries, not the banks.
Neither consumes a statement. The
[[library/stewart_2013_divisors_lucas_lehmer/_index|Stewart 2013 card]]
holds L75's third carrier, the P-form of the same backbone.

**Read status: claims checked.** The definitions of Lucas and Lehmer
pairs, numbers, primitive divisors, defectiveness and equivalence, the
recalled Zsigmondy statement, Theorems A–D, Theorem 1.3 with Tables 1–4
and Theorem 1.4 were read clause by clause on the page images of report
pages 3–7; Tables 1–3 are transcribed on the result pages and Table 4 is
described but not transcribed. The proofs (Sections 2–8 and the appendix)
were not read, and neither the published version's numbering and tables
nor Abouzaid's corrections to them were inspected. Abouzaid's
corrections are carded at
[[library/abouzaid_2006_jtnb/theoreme_4_1|Théorème 4.1]]; they change the
n = 3, 4, 6 rows of Table 3 by sign choices and one added row, every added
row having b < 0.

## Extracted results

- [[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_c|Theorem C (Voutier, quoted): defective pairs for 4 < n ≤ 30]].
- [[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_3|Theorem 1.3: defective pairs at small indices]].
- [[library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_4|Theorem 1.4: every n > 30 is totally non-defective]].
