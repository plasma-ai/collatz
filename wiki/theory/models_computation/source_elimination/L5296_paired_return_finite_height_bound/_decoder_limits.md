---
name: theory/models_computation/source_elimination/L5296_paired_return_finite_height_bound/_decoder_limits
title: Endpoint carries and tested factorization limits
desc: Exact carry identities, disjoint code images and physical-word support delimit direct arithmetic-to-source conversions.
tags: []
sources: []
created: '2026-10-27T00:00:00Z'
updated: '2026-10-27T00:00:00Z'
---

# Endpoint carries and tested factorization limits

***

Retain the constants and native return maps of the finite-height claim.
These calculations explain failed conversions of its arithmetic into a
smaller source. They do not refute all source splices or an all-height
bound. The shared exact evidence recomputes the finite support claims.

## Endpoint correction is the original displacement path

Let K_j=d*m_j+B0. The recurrence is
N*K_(j+1)=a*K_j+Delta*d*e_j. Hence the polynomial

    C_L(X)=Delta*d*F_L(X)+a*K_0-a*K_L*X^L
          =(N-aX)*sum_(j=0)^(L-1)K_(j+1)*X^j.

The carry recurrence h_0=0, h_(j+1)=(c_j+a*h_j)/N therefore gives
exactly 0,K_1,...,K_L,0. Multiplication by a short Q only convolves
these known displacements with its coefficients. The negative terminal
coefficient -a*K_L is not a physical-word constant. Differences of
native words may have signs, but constructing their guards and proving
original-rank payment is an additional step. An integer contact I=0
does not erase the endpoint error in the finite summation formula.

## Complete return codes do not merge distinct overlap roots

The two images f_e(m) have residues B_e*N^(-1) modulo a. They are
distinct since v3(B1-B0)=2<14, and both are2 modulo 3. Thus the
union of the two branches is injective on integer inputs. Initial
overlap drivers are1 modulo 3, so they are not such images. If two
whole-code paths starting at distinct overlap roots met, cancel their
last edges using injectivity. Equal lengths force equal roots; unequal
lengths force one root to be an image. Both alternatives contradict
the hypotheses. Other words and cross-coordinate meetings are untouched.

For equal-length codes, let j* be the last differing digit. Their
composed constant difference has exact valuation
2+14(L-1-j*), since that last summand is uniquely of least ternary
valuation. It is below14L, so dividing that difference by a^L cannot
give another integer input to the same endpoint. The finite length 1..4
tests check155 pairs; the last-difference argument is general.

## Square-factor and unequal-denominator repairs

Both native cylinders have m=2048t-1. The equal split of
a/N=(3^7/2^11)^2 would use h=2187t-1 and suffix
(2187h+D_e)/2048, with D_e=3205+9e. No length 11, seven-odd
physical word has either constant. An exposed decoder forces negative
remaining constants: prefix OEOEEO gives -17 from 3205, while EOOEO
gives -16 from 3214. Removing a first E halves the constant; removing
a first O replaces it by(D-3^(p-1))/2 and reduces p by one.

Every integral carry shift gives h_k=2187t-1+k and suffix constant
3205+9e-2187k. All330 seven-odd physical constants of length 11
lie between2059 and 32944, so only -13<=k<=0 can work. None does.
Deleting r=1,...,8 initial odds instead requires an eleven-letter
suffix with 3+r odds and constant 3^(3+r)+1018+9e. The complete
supports exclude all 16 possibilities. These are finite complete support
calculations, not a prohibition on arbitrary different splits.

The 10/12 denominator split has exactly one possible seven-odd suffix
per branch, giving

    h=2187*(m+1)/1024-3=4374t-3,
    f_0(m)=(2187h+8597)/4096,
    f_1(m)=(2187h+8615)/4096.

The native suffixes are OEOEOOEOEOEO and OOEOEOEEOOEO. They
repair suffix nativity, but h>m is odd and divisible by three. Every
odd shortcut output is 2 modulo 3, so every positive predecessor of h
is 2^k h. Its only odd incoming head is h, of rank h+1>m+1.
Additional inverse steps cannot make this intermediate a smaller driver
source. No comparison with an arbitrary original R is inferred.

## Integer tail normal form

On an infinite allowed continuation t_j=(m_j+1)/2048 is integral and
N*t_(j+1)=a*t_j+3066+9e_j. Modulo9 this forces t_j=6 for j>=1.
The tail coordinate u_j=(m_j+6145)/18432 is then a positive integer,

    N*u_(j+1)=a*u_j-195881+e_j,
    u_(j+1)-u_j=(588665u_j-195881+e_j)/N>0.

Conversely any infinite positive integer solution with binary e_j
reconstructs m_j=18432u_j-6145 and the native maps: final integrality
gives their full parity guards. This is an equivalent tail problem, not
an exit theorem. Unit-spaced digits and ordinary integrality remain;
there is no uniform lifetime conclusion beyond the finite-height claim.
