---
name: theory/g2_divergence/L10291_fixed_time_order_energy_obstruction/_proof
title: "Fixed time order cannot bound distinct-orbit energy: argument"
desc: "A sourcewise displacement count forces the time degree of a bounded-energy predictor to grow, even with unrestricted spatial coefficients."
tags: []
sources: []
created: 2026-10-28T19:50:00Z
updated: 2026-10-28T19:50:00Z
---

# Fixed time order cannot bound distinct-orbit energy: argument

***

All integrals use normalized Haar measure. Fix a lag l<N and set

    A_l(u)=sum_(t<N-l)u^(x_(t+l)-x_t),
    c_(l,d)=#{t<N-l: x_(t+l)-x_t=d}.

For a fixed length-l parity word with o odd steps, the displacement from
its starting state x is (a^o/2^l-1)x+B_word/2^l. The slope is nonzero:
if o=0 it is 2^(-l)-1, and if o>0 the odd number a^o cannot equal 2^l.
Distinctness of the original states therefore gives at most one start per
word and displacement. Thus c_(l,d)<=2^l and

    integral |A_l|^2=sum_d c_(l,d)^2<=2^l(N-l).          (1)

Set A_l=0 for l>=N. Let E be the set where sum_(1<=l<=p)|A_l|>N/4.
Cauchy-Schwarz and (1) give

    measure(E)<=16p sum_(l=1)^p 2^l/N=D_p/N.            (2)

Outside E, the time Gram matrix for multiplication by F_N has diagonal N.
The sum of absolute off-diagonal coefficients in each row is at most
2 sum_l|A_l|<=N/2. Expanding its quadratic form and using
2|h_j h_k|<=|h_j|^2+|h_k|^2 yields

    integral_s |hF_N|^2 >= (N/2)sum_j|h_j(u)|^2.        (3)

Everywhere, the norm of h itself supplies sum_j|h_j|^2. Hence the total
energy is at least integral v(u)|h_0(u)|^2, with v=1+N/2 off E and v=1
on E. Jensen in u gives integral log|h_0|>=0. Arithmetic/geometric mean
and (2) now prove the claimed bound. This remains valid for measurable
positive-time coefficients, since (3) is a finite-dimensional inequality
at almost every u. Analytic H2 coefficients h_0 follow by radial limits
or the usual Jensen inequality; a polynomial assumption is unnecessary.

If E_N<=C and log(1+N/2)>log C, the bound implies

    D_(p_N)>=N[1-log C/log(1+N/2)].                     (4)

Since D_p=O(p 2^p), this forces the first degree estimate. It is a necessary
condition for a bounded-energy construction, not an impossibility theorem
for growing degree.

For the two seven-step blocks, a length-l subword crosses at most
ceil((l+6)/7) blocks and has seven possible initial phases. Therefore at
most K_l=7*2^ceil((l+6)/7) parity words occur. Replace 2^l in (1) and
(2) by K_l. The resulting constant 16p sum_(l<=p)K_l is O(p 2^(p/7)),
which proves the second estimate by (4). All subwords are taken from the
same original orbit. No independence of blocks or varying source is used.

A repeated-state cycle violates distinctness, precisely where a persistent
filter 1-s^p can have bounded energy. The displacement argument applies also
to the native signed and five maps; it supplies no ternary-only estimate.
