---
name: theory/g2_divergence/L4728_signed_cycle_packet/_proof
title: Proof of the priced signed-cycle packet
desc: Actual exponent words merge with gain 2^h, whose source-height bound defeats a cofinal original-source supplier.
tags: []
sources: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:12:00Z
---

# Proof of the priced signed-cycle packet

***

Let h>=1 and let u>=1 be odd with

    9^(h-1)u = 1 mod 128.

For n=2^(3h+1)u-5 define

    m=2^(2h+1)u-1=(n+5)/2^h-1.

Then 0<m<n, and n,m have a common tail with inverse-price gain 2^h.
No bounded infinite coupling or H2 hypothesis is needed for this
finite statement.

Proof. The exact identities x_(2k)+5=2^(3(h-k)+1)*9^k*u and
x_(2k+1)+7=3*2^(3(h-k))*9^k*u show that the packet takes n in 2h odd steps, at price
P=(9/8)^h, to

    x=2*9^h*u-5 = 13 mod 256.

Meanwhile 2h exponent-one steps take m, at price Q=(9/4)^h, to

    y=2*9^h*u-1=x+4.

The sources and all these steps are ordinary positive integers. Starting
the local histories at x and y, the congruence gives the exact exponents

    original:   3, 4, a;
    companion:  2, 3, a+2,

where a=v2(3x_2+1). Indeed the carry states, beginning with s0=0, are

    (s,K)=(0,4) -> (1,3) -> (2,1) -> (0,0).

At the last state the sources merge: N=3K-2^s+1=0. The total length
of these three original and companion words is equal, and each has
three odd steps, so their prices are equal. Therefore the full price
gain from m to the common state over the full original prefix is

    Q/P = 2^h.

For a divergent source, Lambda(m)=Lambda(n)/2^h. As the two orbits
have a common tail, H2 is also identical. Thus no global or component
Lambda-minimum can be in the displayed family.

The corresponding exact word rewrite is

    (1,2)^h,3,4,a   ->   1^(2h),2,3,a+2

on odd exponents, with the initial source changed by the displayed
integer formula for m. This is an infinite family of finite descent
certificates, not an assertion that every minimum contains the word.

Example: h=2,u=57 gives n=7291,m=1823. The original four-clock
endpoint is x=9229, the companion endpoint is y=9233, and after three
further aligned odd clocks both reach 487. The full price gain is 4.

A related reset uses y=2x+9. For x=13 mod 256 its carry
states are (1,9)->(3,13)->(2,1)->(0,0), with exponents (3,4,a) and
(1,5,a+2). It gives gain 2^(h-1), half the gain of the x+4 reset.

## The source-height limitation

If the packet starts later at z=x_t on a fixed original divergent
source, whose full original price is P_t, the new source has

    Lambda(m)=P_t*Lambda(n)/2^h.

It improves the original minimum only if 2^h>P_t. But u>=1 forces

    2^h <= ((z+5)/2)^(1/3),
    m >= 2^(1/3)*(z+5)^(2/3)-1.

On the fixed divergent source, z/P_t -> Lambda(n)>0. Consequently
P_t eventually exceeds the displayed upper bound on 2^h. This exact
packet alone cannot supply improvements at cofinal original anchors.
The gain is paid from the packet's source n; an earlier anchor
retains the additional price P_t.

The immediate repair of iterating this same packet on the new source
also fails:

    v2(m+5)=v2(2^(2h+1)u+4)=2,

whereas another nonempty packet would require v2(m+5)=3k+1>=4.
That is an exact obstruction to repeating this rewrite alone, not to
mixed inverse tails or to a different companion after the reset.


## Controls and verification scope

The identities use the positive ternary offset and actual integer
valuations. The signed 5,7 cycle is a finite shadow mechanism, not
a positive 3x+1 orbit. The words do not persist upon substituting
3x-1 or 5x+1. No coverage theorem or control-map divergence exclusion
is inferred. Thirty exact positive instances supplement this symbolic
proof; all conclusions here remain author-recorded.
