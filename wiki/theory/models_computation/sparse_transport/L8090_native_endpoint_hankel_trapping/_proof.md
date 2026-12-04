---
name: theory/models_computation/sparse_transport/L8090_native_endpoint_hankel_trapping/_proof
desc: "Complete author argument and exact limitations."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T03:12:43Z
---

# theory/models_computation/sparse_transport/L8090_native_endpoint_hankel_trapping/_proof

***

## Contacts trap the endpoint row

For a coefficient vector c put Z_s(c)=sum_i c_i Y_(s+i) and H(c)=sum_i|c_i|.
The recurrence gives

    B Z_(s+1)(c)=A Z_s(c)+Md sum_i c_i epsilon_(s+i).

If c has w contacts at t, then A^w Z_t(c)=B^w Z_(t+w)(c).
Because gcd(A,B)=1 and all endpoints are integers, B^w divides Z_t(c).
Also Y_(t+i)+d<=rho^i(Y_t+d), by induction from the recurrence, so

    |Z_t(c)| <= H(c) rho^D (Y_t+d).

The stated strict inequality forces Z_t(c)=0 on every vector in the
spanning family. Therefore the endpoint row y=(Y_t,...,Y_(t+D)) is in
the rational rowspace of E.

## Leading Hankel determinants give a persistent recurrence

For a rational sequence u define Delta_r=det(u_(i+j))_(0<=i,j<r),
Delta_0=1. If Delta_r!=0, fit the unique monic degree-r recurrence
gamma to u_0,...,u_(2r-1), and let b_j=gamma(S)u_j. The first r
residuals vanish. If its first failure is b_q=delta!=0, q>=r, put
m=q+1 and k=m-r. In the m by m Hankel matrix replace columns r,...,m-1
by the corresponding shifted recurrence forms. The transformation is
triangular with diagonal one. Its upper-right block is zero; its lower-right
k by k block is zero before the anti-diagonal and has that anti-diagonal
equal to delta. Consequently

    Delta_m=(-1)^(k(k-1)/2) Delta_r delta^k !=0.             (1)

If all sufficiently large leading determinants vanish, take the largest
r with Delta_r!=0. If no positive r exists, the first nonzero sequence
entry would itself give a nonzero leading anti-triangular determinant,
so the sequence is zero. Otherwise (1) rules out any first failure of the
degree-r recurrence. Thus eventual vanishing of these determinants gives
one rational recurrence for the entire sequence.

Apply this argument to u_i=Y_(t+i). At D=w the exact row transformation
epsilon=(BS-A)Y/(Md) gives

    det([y;E_w^(w)])=(B/(Md))^w Delta_(w+1)(u).             (2)

Membership of y in rowspace(E) makes this determinant zero, even if E is
rank deficient. Membership at any D>=w implies membership after restricting
to columns 0,...,w. The hypothesized affordable spans therefore make all
sufficiently large leading determinants of u vanish. Since u_0>0, the
nonzero case applies and Y has a fixed rational recurrence.

The same monic recurrence annihilates epsilon, since epsilon=(BS-A)Y/(Md).
Its finite binary state determines a unique next digit, so repetition of a
state makes epsilon eventually periodic.

## Positive ordinary integrality excludes the periodic tail

For a period p starting at s, write

    B^p Y_(s+p)=A^p Y_s+K, K>=0,
    H_s=(A^p-B^p)Y_s+K>0.

The same K applies at each successive period. Direct substitution gives
B^(pk) H_(s+kp)=A^(pk)H_s. Coprimality forces B^(pk)|H_s for every
k, contradicting H_s>0. This uses positivity and ordinary integer endpoints;
it does not identify a positive rational or 2-adic lift with an integer orbit.

The displayed exponential supplier pays the fixed source once because
H_w rho^D_w(Y_t+d)/B^w tends to zero when kappa+c log2(rho)<63.
No such supplier is proved. Conversely, a hypothetical infinite native path
must have nonzero Delta_(w+1)(u) at infinitely many widths. At each such w,
every full integer span at every D>=w contains a detecting vector, forcing
maximum H>=B^w/(rho^D(Y_t+d)). The all-width condition remains an extinction
condition, not a certified strictly weaker keystone.
