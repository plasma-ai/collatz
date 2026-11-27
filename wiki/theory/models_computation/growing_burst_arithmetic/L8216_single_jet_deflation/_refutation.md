---
name: theory/models_computation/growing_burst_arithmetic/L8216_single_jet_deflation/_refutation
title: "A single point congruence need not survive root removal"
desc: "Complete argument at the stated finite scope."
tags: []
sources: []
created: "2026-10-28T23:15:00Z"
updated: 2026-10-28T23:26:11Z
---

# A single point congruence need not survive root removal

***

Take p=9,q=8,N=24,L=18,H=272,t=26 and the digit word

    1011000110100110101001101001010000011010000.

Let B=X^9 B_0, with increasing coefficients

    B_0=(1,-2,1,0,-1,1,-1,1,-1,1,0,-1,2,-2,1),
    A=(9X-8)B.

Direct convolution gives A,B in Lambda, ||A||_1=272 and ||B||_1=16.
The conductor and precision inequalities are strict. A(8/9)=0, so A
satisfies every point congruence, but

    B(8/9)=-560495173560457756672/8862938119652501095929,
    (9/8)^25 |B(8/9)|<16.

Thus B has no further exact root and fails the requested inequality.
The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/evidence/_index|retained finite replay]] checks each convolution and constructs a positive ordinary source for the entire word with all intermediate parities and banks. One exact construction is to write M for its length, C=sum epsilon_j 9^(M-1-j)8^j, choose the least positive solution y_0 to 9^M y_0+C=0 mod8^M, and put x_0=2y_0-5. For this word x_0>0; its zero and one letters are respectively 110 and101. The replay checks the entire literal path.

The same B at the auxiliary ceiling source y_0=1, 2y'=3y+(y mod2), has
B(2/3)=512/3^23 and zero source value. This auxiliary recurrence is not
ordinary Collatz. Neither finite counterexample refutes a cofinal useful-row
supplier for an unchanged ordinary source. The reversed-jet repair handles
this exact-root defect, but its short-vector hypothesis remains open.
