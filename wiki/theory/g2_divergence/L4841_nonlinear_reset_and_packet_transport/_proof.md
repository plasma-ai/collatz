---
name: theory/g2_divergence/L4841_nonlinear_reset_and_packet_transport/_proof
title: "Proof of L4841"
desc: "Author proof of L4841: Actual parity resets retain a signed covariance and a nonnegative nonlinear penalty; halving terminals have exact odd-successor identities under the original denominator weights."
tags: []
sources: []
created: 2026-10-28T00:47:37Z
updated: 2026-10-28T00:47:37Z
---

# Proof of L4841

***

## Exact reset

Put d=1+lambda Z. Scalar division gives

    lambda(Z+R)/(d+lambda R)-lambda Z/d
      =lambda R/d^2-lambda^2 R^2/[d^2(d+lambda R)].

Integrate. Both denominators are positive and the last term has a
nonnegative numerator. A positive conditional average preserves Z+R>=0,
so the same calculation applies after a common root average. For the
original source split F=E(s,u^2)+uO(s,u^2), its diagonal density is even
under u -> -u and its cross term changes sign. Thus its Gamma is zero.
The successor split A=sE(s,u), B=s u^((a+c)/2)O(s,u^a) has no such general
symmetry. The positive covariance witness in L4842 shows why Gamma must
remain in the identity.

## Packets and boundaries

After an odd input at p, put y=x_(p+1) and ell=v2(y). Its output packet is

    s^(p+1) sum_(j=0)^ell s^j u^(y/2^j),

truncated to j<=N-p-1 at the last cut. These packets and the initial
halving head partition every successor term, including time N.
Every positive even position j has the predecessor j-1, whose spatial
exponent is twice as large and whose time exponent is one smaller. Pairing
these terms proves A_1=s^(-1)A_0(s,u^2)+C. Each completed odd-position
terminal is an odd state; only the possible last truncated term can be
an even state. Removing that time-N term defines C_int.

For each term s^t u^x of C_int, its next successor is exactly
s^(t+1)u^((ax+c)/2), and lies in B. Doubling the successor exponent gives
B_C(s,u^2)=s u^c C_int(s,u^a). If that successor is even and t+2<=N,
its following halving gives (ax+c)/4, proving the fourfold identity.
Both time shifts and the affine c are retained. Neither the other B terms
nor the unpaired C terms are discarded.

## Arbitrary true weights

Haar invariance under u -> u^2 gives

    integral w|B_C|^2
      =integral w(s,u^2)|B_C(s,u^2)|^2
      =integral w(s,u^2)|C_int(s,u^a)|^2
      =integral P_a[w(s,u^2)]|C_int|^2.

The unit monomials s u^c have modulus one. The analogous substitution
u -> u^4 proves the second assertion. Also

    integral w|s^(-1)A_0(s,u^2)|^2=integral(P_2 w)|A_0|^2.

For b=2 or 4, coprime to a, R_(a,b) sends the spatial Fourier mode u^d
to zero unless a divides d, and otherwise to u^(bd/a); time modes do
not change. This proves the finite coefficient test used by the evidence
for every weight, including the actual nonlinear denominators.

The state map (3x+c)/4 has linear factor 3/4, whereas (5x+c)/4 has
factor 5/4. This does not contract arbitrary transported weights:
R_(a,b) sends 1+cos(a phi)/2 to 1+cos(b phi)/2, with derivative norm
ratio b/a. In particular the ternary weight operator has ratio 4/3.

## Scope

These are exact identities on one original source and also algebraic
identities on broader inputs satisfying their stated relations. Signed
positive cycles are allowed. They imply no permanent covariance payment.
The source head can be paid once: changing a vector polynomial by a
head of L terms changes W_(4^-r) by at most L 2^-r, since the gradient
of lambda|v|^2/(1+lambda|v|^2) has norm at most sqrt(lambda).
Summing r>=r0 costs at most 2L 2^-r0. The interior polynomial C can have
linearly many terms and is not part of that fixed head.
