---
name: theory/g2_divergence/L4690_mixed_excursion_bank_excess/_proof
title: Proof of the mixed-excursion bank excess
desc: Four exact original pairs and complete future positive-excess certificates.
tags: []
sources: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Proof of the mixed-excursion bank excess

***

Use T(n)=(3n+1)/2 on odd n and n/2 on even n, d(n)=v2(n+1),
J9(n)=(n+1)^9/2^(8d(n)), I=110, W_r=I^r0, and U(r,e)=I^r1^e0.
For the actual pair write y+1=a(x+1)+b=a(x+5)+q+1, so q=b-4a-1.
The original slope is p/2^k and evolves by the actual odd-count defect.

## The actual finite bank still fails on mixed excursions

Take the four originals

    m_13=13(n+5)/16-5,
    m_631=631(n+5)/1024-5,
    m_835=835(n+5)/1024-5,
    m_15=15(n+5)/16-5.

They are all positive and J9-paid at any positive original beginning I^6.
Retain every one through the same input head

    H=U(6,3) U(6,4),              length 45,

and suppose the rest of the input is a concatenation of W_r, r>=6. At the
end of H, their exact states and finite output deposits are:

| Original | a | b | q | Certified output prefix | Deposit E/3^O |
| --- | --- | --- | --- | --- | --- |
| m_13 | 13/144 | 49/36 | 0 | 00000000000000 | 16383 |
| m_631 | 631/6718464 | 3935863/1679616 | 979/729 | 11010011 | 20/9 |
| m_835 | 835/6718464 | 3182659/1679616 | 652/729 | 00110111 | 43/9 |
| m_15 | 5/229582512 | 70399337/57395628 | 361214/1594323 | 01000111010110 | 46919/2187 |

The first-prefix lengths are 18-k. The input x+5=0 modulo 2^18 therefore
certifies every listed output parity from its odd-denominator q. The full
remaining input deposit is at most C6=1339332/7153, as in L4687. Correct
pre-step normalization gives

    b_t/P_y(t) >= b + E/3^O - a*C6 = gamma > 0

after the listed output prefix, with exact gammas, in table order,

    1053687808/64377,
    213438976/46930833,
    312060928/46930833,
    2327838949376/102637731771.

Consequently none of these four fixed comparisons can return to its
negative-carry graph after that clock on this continuation. This is a
failure of this bank's return certificate, not a claim that its sources
fail H2, that the whole J bank fails, or that another comparison slope
could not help. A finite positive completion is not claimed divergent.


## Dependency and standing

[[theory/g2_divergence/L4687_sparse_gap_positive_excess/_proof|The sparse-gap deposit calculation proves C6 for the entire remaining input]].
The recurrence and positive-excess deductions are re-derived above. The
positive even deposits use the sign of literal 3x+1; the signed native
coordinate has the opposite even deposit. The quinary coordinate and
multiplier differ. This is an author-recorded obstruction to the four
specified comparison graphs, not a result about all originally paid sources.
