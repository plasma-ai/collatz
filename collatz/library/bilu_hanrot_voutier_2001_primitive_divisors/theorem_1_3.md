---
name: library/bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_3
title: "Theorem 1.3: defective pairs at small indices"
desc: |
  Every Lucas pair is 1-defective and every Lehmer pair 1- and 2-defective;
  the n-defective Lucas pairs for n in {2, 3, 4, 6} (Table 3) and Lehmer
  pairs for n in {3, 4, 5, 6, 8, 10, 12} (Table 4) are listed up to
  equivalence.
tags: []
sources: []
created: 2026-09-09T15:23:06Z
updated: 2026-09-09T15:23:06Z
---

# Theorem 1.3: defective pairs at small indices

[[library/bilu_hanrot_voutier_2001_primitive_divisors/_index|Source digest]]

***

## Statement

As printed on pages 5–6 of the report:

"Theorem 1.3 Any Lucas pair is 1-defective, and any Lehmer pair is 1-
and 2-defective.
For n ∈ {2, 3, 4, 6}, all (up to equivalence) n-defective Lucas pairs
are of the form ((a − √b)/2, (a + √b)/2), where (a, b) are given in
Table 3.
For n ∈ {3, 4, 5, 6, 8, 10, 12}, all (up to equivalence) n-defective
Lehmer pairs are of the form ((√a − √b)/2, (√a + √b)/2), where (a, b)
are given in Table 4."

Table 3 (page 6), with the printed notation "q is a non-zero integer, k
and m are positive integers":

    n = 2:  (1, 1 − 4q), q ≠ 1;
            (2^k, 4^k − 4q), q ≡ 1 mod 2, (k, q) ≠ (1, 1)
    n = 3:  (m, 4 − 3m²), m > 1;
            (m, 4 · 3^k − 3m²), m ≢ 0 mod 3, (k, m) ≠ (1, 2)
    n = 4:  (m, 2 − m²), m > 1, m ≡ 1 mod 2;
            (m, 4 − m²), m > 2, m ≡ 0 mod 2
    n = 6:  (m, (4 − m²)/3), m ≥ 4, m ≢ 0 mod 3;
            (m, (4^{k+1} − m²)/3), m ≡ ±1 mod 6;
            (m, 4 − m²/3), m ≡ 0 mod 3;
            (m, 2^{k+2} − m²/3), m ≡ 3 mod 6

Table 4 (page 7) lists the Lehmer entries for n = 3, 4, 5, 6, 8, 10, 12
in terms of a non-zero integer q, non-negative integers k and l, the
Fibonacci numbers φ_k, the companion sequence ψ_k (ψ_0 = 2, ψ_1 = 1,
ψ_{k+1} = ψ_k + ψ_{k−1}), the Pell-type sequences π_k and ρ_k, and four
sequences ς_k^{(i)}; it is not transcribed here because no corpus page
consumes the Lehmer side.

Equivalence (page 5): Lucas pairs (α_1, β_1) and (α_2, β_2) are
equivalent if α_1/α_2 = β_1/β_2 = ±1, Lehmer pairs if this common ratio
lies in {±1, ±√−1}; equivalent pairs are defective for the same n.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
Table 3 were read on the page images of report pages 5–6 (PDF pages
8–9); Table 4 was looked at on page 7 and not transcribed. The proof is
Section 3 ("Small n"), "a rather straightforward consequence of the
cyclotomic criterion" (page 7), and was not read.

With Theorem C for 4 < n ≤ 30 and Theorem 1.4 for n > 30, the theorem
completes the report's list of Lucas and Lehmer numbers without
primitive divisors.
[[theory/g0_cycles/L75_ray_zsygmondy/_proof|L75's proof remark]] relies
on the absence of the pair (3, 2), that is (a, b) = (5, 1), from Tables 1
and 3 for 2 ≤ m ≤ 30. For pairs of coprime integers α > β ≥ 1, where
(a, b) = (α + β, (α − β)²) has a ≥ 3 and b a positive square, Table 3
reproduces Zsigmondy's exceptions: the n = 2 entry (2^k, 4^k − 4q) is the
case α + β a power of 2, the n = 6 entry (m, 4 − m²/3) at m = 3 is
(α, β) = (2, 1), and the n = 3 and n = 4 entries admit no such (a, b) —
a check made for this card, not a printed remark. The tables "as
corrected by Abouzaid 2006" that L75 cites are not inspected here: a
reader relying on an index 2 ≤ n ≤ 30 must consult the corrections, and
the published version's tables may differ from the report's. Abouzaid's
corrections are carded at
[[library/abouzaid_2006_jtnb/theoreme_4_1|Théorème 4.1]]; they change the
n = 3, 4, 6 rows of Table 3 by sign choices and one added row, every added
row having b < 0.
