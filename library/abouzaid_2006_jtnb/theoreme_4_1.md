---
name: abouzaid_2006_jtnb/theoreme_4_1
title: "Théorème 4.1: the complete small-index defective-pair tables"
desc: |
  Théorème 4.1 (pages 312–313): every Lucas pair is 1-defective and
  every Lehmer pair 1- and 2-defective; up to equivalence the n-defective
  Lucas pairs for n in {2, 3, 4, 6} and Lehmer pairs for
  n in {3, 4, 5, 6, 8, 10, 12} are the (a, b) of the two printed tables.
tags: []
sources: []
created: 2026-09-09T20:24:11Z
updated: 2026-10-07T19:21:43Z
---

# Théorème 4.1: the complete small-index defective-pair tables

[[abouzaid_2006_jtnb/_index|Source digest]]

***

## Statement

As printed on pages 312–313 ("4. Conclusion"), in the coordinates of
page 307: a Lucas pair is written α, β = (a ± √b)/2 with m = α + β,
q = αβ ≠ 0, a = m and b = m² − 4q; a Lehmer pair is written
α, β = (√a ± √b)/2 with p = (α + β)², q = αβ ≠ 0, a = p and b = p − 4q;
ε ∈ {±1}; k and l are integers; equivalence is that of page 307
(α_1/α_2 = β_1/β_2 = ±1 for Lucas pairs, in {±1, ±i} for Lehmer pairs).

"Théorème 4.1. Toute paire de Lucas est 1-défectueuse et toute paire de
Lehmer est 1- et 2-défectueuse.

Pour n ∈ {2, 3, 4, 6}, à équivalence près, toute paire de Lucas
n-défectueuse est de la forme ((a + √b)/2, (a − √b)/2) où (a, b) est
donné dans la table ci-dessous.

Pour n ∈ {3, 4, 5, 6, 8, 10, 12}, à équivalence près, toute paire de
Lehmer n-défectueuse est de la forme ((√a + √b)/2, (√a − √b)/2) où
(a, b) est donné dans la table ci-après."

(Every Lucas pair is 1-defective and every Lehmer pair 1- and
2-defective. For n ∈ {2, 3, 4, 6}, up to equivalence, every n-defective
Lucas pair is of the form ((a + √b)/2, (a − √b)/2) with (a, b) in the
first table; for n ∈ {3, 4, 5, 6, 8, 10, 12}, up to equivalence, every
n-defective Lehmer pair is of the form ((√a + √b)/2, (√a − √b)/2) with
(a, b) in the second.)

Lucas pairs (page 312), (a, b):

    n = 2:  (1, 1 − 4q), q ≠ 1;
            (2^k, 4^k − 4q), k > 0, q ≡ 1 mod 2, (k, q) ≠ (1, 1)
    n = 3:  (m, −4 − 3m²);
            (m, 4 − 3m²), m > 1;
            (m, 4·3^k·ε − 3m²), m ≢ 0 mod 3, k > 0, (ε, k, m) ≠ (1, 1, 2)
    n = 4:  (m, 2ε − m²), m ≡ 1 mod 2, m ≠ 1;
            (m, 4ε − m²), m ≡ 0 mod 2, (ε, m) ≠ (1, 2)
    n = 6:  (m, (4 − m²)/3), m ≢ 0 mod 3, m > 3;
            (m, ((−2)^{k+2} − m²)/3), k > 0, m ≡ ±1 mod 6, (k, m) ≠ (1, 1);
            (m, 4ε − m²/3), m ≡ 0 mod 3;
            (m, 2^{k+2}·ε − m²/3), k > 0, m ≡ 3 mod 6

Lehmer pairs (page 313), (a, b):

    n = 3:  (1 + q, 1 − 3q), q ≠ 1;
            (3^k, 3^k − 3q), k > 0, q ≢ 0 mod 3, (k, q) ≠ (1, 1)
    n = 4:  (1 + 2q, 1 − 2q), q ≠ 1;
            (2^k + 2q, 2^k − 2q), k > 0, q ≡ 1 mod 2,
              (k, q) ∉ {(1, 1), (2, 1)}
    n = 5:  (φ_{k−2ε}, φ_{k−2ε} − 4φ_k), k > 2;
            (ψ_{k−2ε}, ψ_{k−2ε} − 4ψ_k), k ≠ 1
    n = 6:  (1 + 3q, 1 − q), q ≠ 1;
            (2^k + 3q, 2^k − q), k > 0, q ≡ 1 mod 2, (k, q) ≠ (1, −1);
            (3^l + 3q, 3^l − q), l > 0, q ≢ 0 mod 3, (l, q) ≠ (1, −1);
            (2^k 3^l + 3q, 2^k 3^l − q), k, l > 0, q ≡ ±1 mod 6
    n = 8:  (ρ_{k−ε}, ρ_{k−ε} − 4π_k), k > 1;
            (2π_{k−ε}, 2π_{k−ε} − 4ρ_k), k > 1
    n = 10: (φ_{k−2ε} + 4φ_k, φ_{k−2ε}), k > 2;
            (ψ_{k−2ε} + 4ψ_k, ψ_{k−2ε}), k ≠ 1
    n = 12: (ζ^{(i)}_{k−ε}, −ζ^{(i)}_{k+ε}),
              (i, k) ∉ {(0, 0), (0, 1), (1, 0), (2, 0)}, (i, k, ε) ≠ (2, 1, −1)

The sequences (page 313 refers to §§ 3.5, 3.7 and 3.9): (φ_k) is the
Fibonacci sequence, and ψ_0 = 2, ψ_1 = 1, ψ_{k+2} = ψ_{k+1} + ψ_k (page
309); ρ_0 = ρ_1 = 1, ρ_{k+2} = 2ρ_{k+1} + ρ_k, and π_0 = 0, π_1 = 1,
π_{k+2} = 2π_{k+1} + π_k (page 311);
ζ^{(i)}_{k+1} = 4ζ^{(i)}_k − ζ^{(i)}_{k−1} for i ∈ {0, 1, 2, 3}, with
(ζ^{(i)}_0, ζ^{(i)}_1) = (0, 1), (1, 2), (ε, 2ε + 1), (1, 3ε + 2) (page
312).

Two features of the print, recorded as printed: the n = 3 Lehmer row
prints (3^k, 3^k − 3q), where the case analysis of § 3.3 (page 308)
derives (a, b) = (3^k + q, 3^k − 3q) for k ≥ 1, so the table's first
coordinate lacks the "+ q" of the text; and the n = 3 Lucas row
(m, −4 − 3m²) carries no side condition in the table, § 3.3 noting in
bold that m = 1 is allowed there.

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
both tables were read on the page images of pages 312–313 (PDF pages
15–16 of the copy read, identified on the source digest). The theorem summarizes
the case analyses of Section 3 (pages 307–312), which rest on the cyclotomic
criterion of Théorème 2.1 and the arithmetic of Section 2; the case analyses
were read for their bold marks and printed (a, b) forms and were not audited,
and Section 2 was read only for the statement of Théorème 2.1 and the
definition of P′(n) on pages 305–306.

The theorem is the corrected form of Theorem 1.3 of the
Bilu–Hanrot–Voutier report, whose Table 3 is transcribed on
[[bilu_hanrot_voutier_2001_primitive_divisors/theorem_1_3|that
card's Theorem 1.3 page]]; the source digest lists the rows that differ
and notes that every added Lucas row has b < 0. In the corpus,
[[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_proof|L75's proof]] relies, in
its closing remark, on the absence of the Lucas pair (3, 2), that is
(a, b) = (5, 1) with q = 6, from the corrected tables for 2 ≤ m ≤ 30: the
Lucas table above has no row with (a, b) = (5, 1), as the digest checks
row by row, and the indices 4 < n ≤ 30, n ≠ 6 belong to Voutier's list
([[bilu_hanrot_voutier_2001_primitive_divisors/theorem_c|Theorem
C on the BHV card]]), which this paper cites as exhaustive and does not
correct. The pair (3, 2) is also a Lehmer pair, with
(a, b) = ((α + β)², (α − β)²) = (25, 1), and the print's remark on pages
300–301 makes Lucas and Lehmer n-defectiveness coincide for n ≠ 2, so
the Lehmer table offers a second route to the same absence, not walked
here. [[../wiki/theory/g0_cycles/L75_ray_zsygmondy/_index|L75]] cites the
tables as one of three carriers of its external input [Z]; no other page
consumes the theorem.
