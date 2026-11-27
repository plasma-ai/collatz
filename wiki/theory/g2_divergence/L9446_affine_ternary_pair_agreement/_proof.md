---
name: theory/g2_divergence/L9446_affine_ternary_pair_agreement/_proof
title: "Proof: Affine agreement of three ternary digit parities"
desc: "Period reduction, an exact Chinese remainder count and a bounded 27-residue variance give a uniform affine pair bound."
tags: []
sources: []
created: 2026-10-28T08:57:55Z
updated: 2026-10-28T08:57:55Z
---

# Proof: Affine agreement of three ternary digit parities

***

Endpoints of the finitely many intervals have measure zero. The vector
c(x) is periodic with period one and constant on each interval
[j/27,(j+1)/27). Write C(j) for that value, j=0,...,26, and
w_v=number of j with C(j)=v. Then w_v=2^(3-|v|), and
sum_v w_v^2=125.

## Reducing the offsets

Dividing m,n by their gcd does not change the distribution: the
original interval contains that many periods. We may therefore assume
gcd(m,n)=1 and, by symmetry, m<n. Translation removes the first offset,
leaving c(mx) and c(nx+tau).

Their agreement measure is periodic in tau with period 1/m. Indeed
translation of x by 1/m leaves the first function unchanged and
translates the second offset by n/m; coprimality gives period 1/m.
As tau varies, an endpoint of a second interval meets an endpoint of
a first interval only when

    tau=(km-nj)/(27m).

Between these breakpoints the lengths of all intersection intervals
are affine in tau. Consequently the maximum is attained at one of
tau=k/(27m), k=0,...,26. This argument applies to arbitrary real
offsets, not only offsets on the displayed grid.

## An exact Chinese remainder formula

For an integer N>=0, a residue r in {0,...,26}, and v in F_2^3, put

    A_N(r,v)=sum_(0<=j<27, C(j)=v)
      [floor(((j+1)N-1-r)/27)-floor((jN-1-r)/27)].

For positive N this counts integers t in [0,27N) with t=r mod 27
and C(floor(t/N))=v. The same formula gives A_0=0. Its row sums are N
and its column sums are N w_v.

At the offset k/(27m), set t=27mn x. All boundaries are integers in
the t coordinate. On the unit interval starting at the integer t,
the two codes are

    C(floor(t/n) mod 27), C(floor((t+k)/m) mod 27).

Conditional on t=r mod 27, the remaining residues modulo m and n are
independent and uniform by the Chinese remainder theorem. Thus the
agreement measure is exactly

    P_(m,n)(k)=1/(27mn) sum_(r,v) A_n(r,v) A_m(r+k mod 27,v).       (1)

This is an integer formula with a positive, explicit denominator.

## All large products from 27 variances

If N=27q+b, 0<=b<27, direct division in the counting formula gives

    A_N(r,v)=q w_v+A_b(r,v).

Put E_b(r,v)=A_b(r,v)-b w_v/27. Its sum over r is zero, so (1) becomes

    P_(m,n)(k)=125/729
      +1/(27mn) sum_(r,v) E_(n mod 27)(r,v) E_(m mod 27)(r+k,v).  (2)

The integer numerators 27 sum_(r,v) A_b(r,v)^2-125b^2, in order
b=0,...,26, are

    0,604,1012,2520,1996,2356,3600,2380,1828,8100,3268,2020,
    7920,7684,7684,7920,2020,3268,8100,1828,2380,3600,2356,
    1996,2520,1012,604.

These are the 27 finite evaluations of the stated floor formula,
recomputed by the evidence entry point. Dividing by 729 shows
(1/27)sum E_b^2<=100/9. Cauchy--Schwarz in (2) therefore gives

    P_(m,n)(k)<=125/729+100/(9mn).

For mn>=90 this is at most 215/729, strictly below 8/27=216/729.

## The remaining finite products

For m<n, gcd(m,n)=1 and mn<=89, there are 156 pairs. Formula (1),
evaluated for their 27 offset breakpoints, gives the following maxima.
The second column counts all eligible n, not just the maximizing one.

| m | Eligible n | Maximum over n and k | An attaining (n,k) |
| --- | --- | --- | --- |
| 1 | 88 | 8/27 | (2,13) |
| 2 | 21 | 7/33 | (11,0) |
| 3 | 18 | 35/162 | (4,0) |
| 4 | 9 | 13/45 | (5,13) |
| 5 | 10 | 187/945 | (14,0) |
| 6 | 3 | 215/1134 | (7,7) |
| 7 | 5 | 23/126 | (8,13) |
| 8 | 2 | 217/1188 | (11,12) |

Every entry is at most 8/27. Together with the large-product bound and
the offset reduction, this proves the statement, including its equality
case. This finite part is a necessary component of the author proof;
it is not an assertion based on a random sample or on cached output.

## Why the support restriction matters

For the three affine arguments x,2x+13/27,3x+13/27, the measure of

    c(x)+c(2x+13/27)+c(3x+13/27)=0 in F_2^3

is 35/81, which exceeds 2/5. Even with zero offsets and all frequencies
strictly within a factor three, the four arguments 3x,4x,6x,7x have
zero-sum measure 25/63. This exceeds 8/27, though it is below 2/5
by 1/315. Both values are exact interval counts retained by the checker.

These are counterexamples to unrestricted extensions of the pair lemma.
They are not counterexamples to an actual-clock growing-support theorem.
In particular, the first frequency ratio reaches the boundary three,
and the frequency seven in the second example is absent from a literal
two-prime clock sector. Near such configurations, their detuning,
allowed offsets and sector measure must be charged rather than discarded.
