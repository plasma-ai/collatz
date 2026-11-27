---
name: theory/g0_cycles/shifted_gcd/L11914_feasible_discrepancy_profiles/_proof
title: "Proof: Feasible discrepancy profiles with few jumps"
desc: "Binary feasibility classifies profiles with at most three jumps and bounds the selected-root gcd in the three-jump case."
tags: []
sources: []
created: 2026-10-29T13:25:00Z
updated: 2026-10-29T13:25:00Z
---

# Proof: Feasible discrepancy profiles with few jumps

***

Use the conventions on the [claim page](_index.md).


## The selected residue and feasibility

In the ring Z/D, put u=b/a and lambda=3/2; these are units and
u^m=lambda^n. Choose integers r,s with rn+sm=1 and set
tau=u^r*lambda^s. Then tau^n=u and tau^m=lambda. Expanding S gives

\[
S=P\sum_{i=1}^m(b/a)^i(2/3)^{b_i}
  =P\sum_{i=1}^m\tau^{f_i}\pmod D.
\]

Shifting all f_i multiplies the sum by a unit. Thus for
F(X)=sum_i X^(f_i-min f), one has gcd(D,S)=gcd(D,F(tau)).
Successive discrepancies differ by n-m*x with x=0 or 1, which
proves (1). Conversely (1) reconstructs the bit

\[
x=\lfloor(\rho+n)/m\rfloor+k(\rho)-k((\rho+n)\bmod m).
\]

Following addition by n visits all m residues, returns to discrepancy
zero, and has exactly n B letters. Hence (1) is sufficient too.

## The jump classification

For theta^m=lambda, summation by parts gives

\[
(\theta-1)F(\theta)=
\sum_{\rho=1}^m\theta^\rho
 (\lambda^{k(\rho-1)}-\lambda^{k(\rho)}).          \tag{2}
\]

The endpoint convention k(m)=-1 supplies the closing term. Since k>=0
and k(0)=0, J=1 means k is identically zero. Then
(tau-1)F(tau)=tau^m-1=1/2, so both factors are units modulo D.

A terminal positive interval [h,m) is infeasible, even if its height
changes inside it. Its first entry must have h<n: otherwise the
nonwrapping predecessor h-n has level zero. If h<=m-n, the positive
level at m-n wraps to zero, a forbidden decrease. If h>m-n, h itself
wraps below h, also a forbidden decrease. This rules out J=2.

With J=3, the two internal changes must therefore create a single
constant positive interval [h,ell), followed by level zero. First entry
gives h<n. If ell>n, the position n is positive but has nonwrapping
predecessor zero; hence ell<=n. The same wrap argument gives ell<=m-n.
The predecessor h+m-n of h is now outside the interval, so (1) permits
height at most one. Its positive height is exactly one. Conversely these
endpoint bounds ensure that each entry wraps and each exit does not
wrap; the stated profile satisfies (1).

## The resultant with the full gcd

For the three-jump profile, (2) gives

\[
2(\theta-1)F(\theta)=1-\theta^h+\theta^\ell=H(\theta).
\]

The identity (tau-1)(1+tau+...+tau^(m-1))=1/2 shows that tau-1
is a unit, regardless of the profile. Therefore
G=gcd(D,S)=gcd(D,H(tau)). The integer Bezout identity defining the
resultant gives G dividing R=Res(2X^m-3,H), including all multiplicities.
The polynomial 2X^m-3 is irreducible by Eisenstein at three, while
deg H=ell<m, so R is nonzero.

Every root theta of 2X^m-3 has absolute value (3/2)^(1/m).
Since ell<=m/2,

\[
|R|\le2^\ell(1+2\sqrt{3/2})^m<5^m.
\]

Indeed sqrt(3/2)<5/4 and sqrt(2)<10/7. If D divides CS,
then D<=C*G<C*5^m, proving the stated conditional exclusion.

## Domain and controls

Coprimality of (m,n) is essential for this scalar representation.
The primitive word 000011 has m=6,n=2. Reducing to (3,1) would force
tau=b/a, but 2*tau^3-3 is nonzero modulo its full D. The evidence
checks this 2534-bit divisor directly. No count reduction is silently
used to cover it.

The balanced unit uses 3-2=1. With multiplier five, a=5,b=8 and
word 001, the full divisor is 399 and gcd(D,S)=3. Thus the unit
conclusion cannot be transferred to five. The native negative-offset
cycles remain outside any positive-offset exclusion. No integer cycle
has been inferred from a feasible profile alone.
