---
name: theory/models_computation/L9670_shifted_norm_defect_detector/_proof
desc: "A finite family of shifted norms detects an assumed denominator defect at every prime greater than K."
tags: []
sources: []
created: 2026-10-29T03:49:28Z
updated: 2026-10-29T03:49:28Z
---

# theory/models_computation/L9670_shifted_norm_defect_detector/_proof

***

Let h(T)=(T^K-3^K)/(T-3) and set

    H(t)=Res_T(h(T),F(T)+t(T-3)).

Modulo p^e the monic polynomial T^K-2^A equals (T-3)h(T).
Resultants are polynomial expressions in the coefficients and are
multiplicative in the first argument. Therefore

    Q(t) = N H(t) (mod p^e).

As a polynomial in t, H has degree K-1 and leading coefficient

    Res(h,T-3)=(-1)^(K-1)h(3)=(-1)^(K-1)K3^(K-1).

Since D is prime to six, p is not 3. The condition p>K makes this
leading coefficient nonzero modulo p. A polynomial of degree K-1 over
F_p has at most K-1 roots. The K residues 0,...,K-1 are distinct,
so one has H(t) nonzero modulo p. If v_p(N)<e, multiplication by this
unit leaves N H(t) nonzero modulo p^e. This proves the detector.

For an integral source, L9668 gives B in R_Z and F=(T-3)B.
The determinant norm is multiplicative, so

    Q(t)=Norm_R(F+t(T-3))
        =(-1)^(K+1)D Norm_R(B+t).

The last norm is an integer, proving the divisibility for every t.

## Limits and exact failures of smaller families

One fixed norm does not detect all nonintegral sources. For K=8, A=13
and D=1631=7*233, the following words have D dividing Q(0) but not N:

| Word | N | N mod 7 | N mod 233 | A nonselected root of F mod 233 |
| --- | ---: | ---: | ---: | ---: |
| (1,1,1,1,2,2,1,4) | 7553 | 0 | 97 | -3 |
| (1,1,1,2,1,1,3,3) | 8113 | 0 | 191 | 34 |
| (1,1,1,3,2,1,2,2) | 12881 | 1 | 66 | -58 |

For the third word F also vanishes at the nonselected root -3 modulo 7.
The shift t=1 removes the spurious divisibility modulo 233 in all three.
These facts are exact checks on the displayed words, not a universal claim.

Even two fixed shifts can fail. At w=(1,2,3,2), D=175 and N=133,

    F=T^3+2T^2+8T+64,
    Q(0)=Q(1)=0 (mod 175),
    Q(-1)=77, Q(2)=168 (mod 175).

The source is (19,41,37,17)/25. It refutes universal two-shift detection
on positive rational words; it does not satisfy all-rotations-above-one.
The finite-family theorem requires p>K and an already established defect.
Completeness at smaller primes is open here. Even a complete detector
would still require a source argument forcing a defect on the hypothetical
ordinary source, where no defect is currently supplied.
