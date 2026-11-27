---
name: theory/g2_divergence/L4826_phase_packet_product_ceiling/_proof
title: "Proof of L4826"
desc: "Author proof of L4826: Cosets of the retained frequency lattice give the exact product-weighted form; one mixed source admits a certified all-degree optimization ceiling."
tags: []
sources: []
created: 2026-10-27T19:11:37Z
updated: 2026-10-27T19:11:37Z
---

# Proof of L4826

***

For q supported in Lambda, the product chi_(beta_C)P_C q is supported in the coset beta_C+Lambda. Distinct cosets have disjoint Fourier support and hence are orthogonal. Summing their squared norms proves

    ||Qq||^2=sum_C||P_C q||^2=integral(sum_C|P_C|^2)|q|^2.

A singleton P_C has constant modulus one. Products of frequencies in Lambda remain in Lambda, so polynomial closure never creates a new lattice direction.

An increasing sequence of subgroups of Z^2 stabilizes after finitely many strict changes. Before rank two, once a rank-one group is nonzero its primitive direction is fixed and its positive generator index can only decrease by divisibility. Upon reaching rank two, its finite index in Z^2 can only decrease by divisibility. There are only finitely many proper decreases in either case. This observation does not imply that the real grouped algebra or its coefficient density stabilizes.

## The original source-27 witness

The exact source and full-future shallow memberships are reconstructed by the evidence. At cut 64 with V=2 and r=4, the only eligible positive frequency is (15,486), with original correlation two. Earlier cuts and scales supply only proportional columns, so the retained bank is span{1,phi}. At multiples k(15,486), the successor correlations for k=0,...,4 are 64,2,1,0,0; larger k have time lag greater than 63. The successor points (6,107),(21,593),(36,1079) form one three-point packet. All other 61 points are singleton packets for Lambda=Z(15,486).

For any polynomial in phi, the exact packet density is therefore

    Y=61+|1+z+z^2|^2
     =64+2(z+z^(-1))+(z^2+z^(-2))
     =61+4(cos(theta)+1/2)^2.

The pushforward of Haar measure under z=s^15 u^486 is Haar measure on the circle. This is evaluation after fixing the original trial; it is not an independent-phase model for the orbit.

Pointwise completion of the square gives

    |1-q|^2+lambda Y|q|^2
      =lambda Y/(1+lambda Y)
        +(1+lambda Y)|q-1/(1+lambda Y)|^2.

Here Y is a polynomial in phi, and |Y-64|<=6. Since lambda=1/256,

    1/(1+lambda Y)=(4/5)sum_(j>=0)(-(Y-64)/320)^j,
    |(Y-64)/320|<=rho=3/160.

The partial sums are polynomials in phi and converge uniformly. They therefore approach the pointwise minimum also in the weighted integral. This proves the stated infimum over all finite product degrees, not merely a lower bound from a larger lattice space. The pointwise floor Y>=61 also gives the coarser lower bound 61/317.

Write D(z)=2(z+z^(-1))+(z^2+z^(-2)). The constant coefficients of D^j for j=0,...,10 are

    1,0,10,24,198,880,5380,28560,164934,924000,5303340.

Set center=1-(4/5)sum_(j=0)^10 (-1)^j [D^j]_0/320^j. The integrated remainder has absolute value at most

    epsilon=(4/5)rho^11/(1-rho)
           =177147/2157791569510400000000000.

The endpoints center minus and plus epsilon are exactly the two rationals in the statement. Independently solving the linear and quadratic full Gram systems gives 2567/12839 and 3285319/16432967. Rational subtraction bounds the entire possible gain below the original linear bank by 0.000015243815 and the gain remaining below the quadratic bank by 2.54 times 10^(-9).

All source points, shallow memberships, coefficients and all successor parity cross terms are computed from the original history. This finite ceiling says nothing about new original directions or density transport across later windows.
