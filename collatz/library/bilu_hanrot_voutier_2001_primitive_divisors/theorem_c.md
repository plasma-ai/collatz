---
name: library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_c
title: "Theorem C (Voutier, quoted): defective pairs for 4 < n ≤ 30"
desc: |
  Voutier's 1995 classification, quoted as Theorem C: the n-defective Lucas
  pairs for 4 < n <= 30, n != 6 (Table 1) and Lehmer pairs for 6 < n <= 30,
  n != 8, 10, 12 (Table 2), up to equivalence.
tags: []
sources: []
created: 2026-09-09T15:23:06Z
updated: 2026-09-09T15:23:06Z
---

# Theorem C (Voutier, quoted): defective pairs for 4 < n ≤ 30

[[library/bilu_hanrot_voutier_2001_primitive_divisors/_index|Source digest]]

***

## Statement

As printed on page 5 of the report, where lettered theorems are "results
that are only quoted but not proved in the present paper" (footnote,
page 4):

"Theorem C [38] Let n satisfy 4 < n ≤ 30 and n ≠ 6. Then, up to
equivalence (see below), all n-defective Lucas pairs are of the form
((a − √b)/2, (a + √b)/2), where (a, b) are given in Table 1.
Let n satisfy 6 < n ≤ 30 and n ≠ 8, 10, 12. Then, up to equivalence, all
n-defective Lehmer pairs are of the form ((√a − √b)/2, (√a + √b)/2),
where (a, b) are given in Table 2."

Reference [38] is P. M. Voutier, *Primitive divisors of Lucas and Lehmer
sequences*, Math. Comp. 64 (1995), 869–888 (report bibliography, page
41), where "the Thue equations corresponding to n ≤ 30 were resolved,
using the method of Tzanakis and de Weger [37]" (page 5).

Table 1 (page 5), Lucas pairs, (a, b):

    n = 5:  (1, 5), (1, −7), (2, −40), (1, −11), (1, −15), (12, −76),
            (12, −1364)
    n = 7:  (1, −7), (1, −19)
    n = 8:  (2, −24), (1, −7)
    n = 10: (2, −8), (5, −3), (5, −47)
    n = 12: (1, 5), (1, −7), (1, −11), (2, −56), (1, −15), (1, −19)
    n = 13: (1, −7)
    n = 18: (1, −7)
    n = 30: (1, −7)

Table 2 (page 6), Lehmer pairs, (a, b):

    n = 7:  (1, −7), (1, −19), (3, −5), (5, −7), (13 − 3), (14, −22)
    n = 9:  (5, −3), (7, −1), (7, −5)
    n = 13: (1, −7)
    n = 14: (3, −13), (5, −3), (7, −1), (7, −5), (19, −1), (22, −14)
    n = 15: (7, −1), (10, −2)
    n = 18: (1, −7), (3, −5), (5, −7)
    n = 24: (3, −5), (5, −3)
    n = 26: (7, −1)
    n = 30: (1, −7), (2, −10)

The entry "(13 − 3)" in the n = 7 row of Table 2 is printed without a
comma and is transcribed as printed.

## Proof and use

**Read status: claims checked; not proved in the source.** Theorem C and
Tables 1–2 were read on the page images of report pages 5–6 (PDF pages
8–9). The theorem is Voutier's, quoted; its proof, the resolution of the
Thue equations for n ≤ 30, is in [38] and was not read.

[[theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] cites "their complete
defective-pair tables for 2 ≤ m ≤ 30 as corrected by Abouzaid 2006" as
one carrier of its external input [Z]; for 4 < n ≤ 30, n ≠ 6, the Lucas
table is this Table 1, Voutier's result reprinted rather than the
paper's own. No entry of Table 1 has a positive square b, so no pair of
coprime integers α > β ≥ 1, for which b = (α − β)² ≥ 1, is n-defective
at these indices, in agreement with Zsigmondy's range n > 6 recalled on
page 4; in particular the pair (3, 2) of L75's proof remark,
(a, b) = (5, 1), is absent. The indices n ≤ 4 and n = 6 belong to
Theorem 1.3, and Abouzaid's corrections were not inspected. Abouzaid's
corrections are carded at
[[library/abouzaid_2006_jtnb/theoreme_4_1|Théorème 4.1]]; they change the
n = 3, 4, 6 rows of Table 3 by sign choices and one added row, every added
row having b < 0.
