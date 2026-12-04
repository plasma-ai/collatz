---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/image_prices
desc: Exact finite two-phase, native-window, saturation and cubic prices, with original-source constraints retained.
tags: []
sources: []
created: 2026-10-28T21:07:58Z
updated: 2026-10-28T21:12:46Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/evaluated_transport/image_prices

***

The finite comparisons use the same primitive norm as their divisibility
bound: M=max(|A|,|B|), gain V-log2 M. A table entry marked greater than
an integer is certified by V-bit_length(M), without floating logarithms.
Numerical decimals below are approximations only.

## Stair image and two-shift repair

The [[theory/g1_tower/L3876_two_phase_short_image/_index|two-phase theorem]]
gives nontriviality and the sufficient bound
nu-log2(2 lambda_3) for a rank-four image.
Exact image reduction, kernel lifts, primitive refunds and both residuals
give the following finite certificates at h=16 and m=n.

| q, sign | n,r | Phase valuations nu_0,nu_1 | Three-vector gain greater than | Best tested pair gain, approximately |
| --- | --- | --- | ---: | ---: |
| 3,+ | 12,8 | 408,463 | 174 | 183.359063 |
| 3,+ | 24,16 | 952,1027 | 432 | 438.178362 |
| 3,+ | 36,24 | 1632,1727 | 746 | 749.940239 |
| 3,+ | 48,32 | 2448,2563 | 1112 | 1121.214083 |
| 3,- | 24,16 | 952,1027 | 432 | 436.693146 |
| 5,+ | 24,16 | 952,1027 | 407 | 412.126996 |

The three-vector certificate uses three actual independent reduced
vectors, so is an upper bound on the required vector norm, not an
assertion that LLL computes a successive minimum exactly. All six
determinants' factors outside 2 and q divide products of q^j+/-2^j
within 1<=j<=2(m+r), as the exact factor diagnostic verifies.
No general factorization formula or useful successive-minimum bound
follows from that census. Odd saturation provides the stronger exact
finite repair described by L3877.

## Native windows with positive cancellation order

For actual windows starting at ell=0 and ell=2, choose h separately
not exceeding the local D_i and k_i-1. Use the actual local coefficients

    c_i=A_(ell+i) 2^[K_(local,i)-i(h+1)]
                    q^[(i+1)h-P_(local,i+1)].

Require one shared Q of degree at most n to cancel m,...,m+r-1
in both convolutions. This is an exact system of 2r rational
homogeneous equations. P is the local low part. The connector
q^P_ell u_0+C_ell=2^K_ell u_ell converts it into

    a=q^h Q(z),
    b=a C_ell/q^P_ell+sigma 2^K_ell P(z)/q^P_ell,
    z=2^(h+1)/q^h.

The endpoint and residual are multiplied by the same connector.
Every earlier toll in C_ell and every convolution pair retains its
original support, sign, binary clock and multiplier phase.
All following normalization occurs after this source conversion.

The four tested images have rank four. Their direct price, odd-saturated
price and maximal binary-image price give these strict integer
certificates. All are finite selected-vector results.

| Fixture | n,m,r | Rows used | Original K,P | Direct | Odd saturation | Maximal binary image |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| Deep | 7,7,2 | 11 | 5649,5637 | 606 | 2306 | 2310 |
| Positive stair | 7,7,2 | 11 | 217,201 | 42 | 76 | 85 |
| Negative stair | 5,5,1 | 8 | 152,140 | 21 | 48 | 54 |
| Five-map stair | 5,5,1 | 8 | 152,140 | 7 | 48 | 55 |

The deep phases use h=511,512; the other windows use h=15,16.
All nineteen deep rows are replayed before selecting its windows.
No theorem of full rank for every positive-cancellation-order native
kernel is asserted. The unrestricted cubic of L3877 uses r=0 and
proves surjectivity separately, so does not rely on that missing theorem.

## Complete cubic lifts

All rows of each retained fixture can instead enter the cubic
isomorphism. Both independent forms and the eligible single-form
variant are lifted, with every rational cubic coefficient, E, R,
sign, 2- and q-valuation, and outside numerator/denominator regenerated.

| Fixture | Rows | Original K,P | Pair gain greater than | Tested integer-eligible gain greater than |
| --- | ---: | --- | ---: | ---: |
| Deep, source of 10289 bits | 19 | 9771,9749 | 4885 | 4886 |
| Positive stair | 14 | 287,266 | 142 | 144 |
| Negative stair | 8 | 152,140 | 73 | 78 |
| Five-map stair | 8 | 152,140 | 75 | 76 |

The CRT fixture has only two complete rows. It is not padded into the
three-row theorem; its complete original circuit is retained in the
parent evidence.

The plateau q=3,sigma=+1,d=3 has short form 11u+1.
At N=12,24 the independent pair gains are both approximately
3.471306, whereas the eligible single gains are approximately
44.540568 and 92.540568. L3878 explains this exact concentration
mechanism, rather than inferring an asymptotic law from the sample.
For q=3,-,d=2 and q=3,+,d=1, the cycle source 1 rejects the
corresponding vanishing form and has prefix-certified gain zero.
The q=5,+,d=3 control excludes only that constant-depth word.

The [entry point](evidence/main.py) also tests 48 independently generated
native determinant identities and 693 positive source classes.
The certificates do not force growth of the canonical residues on
one H1 orbit. That is the remaining arithmetic gap.
