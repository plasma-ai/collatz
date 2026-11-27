---
name: theory/g0_cycles/L2569_periodic_affine_phase_certificates/_proof
desc: "Phase-dependent dyadic maps certify every same-count conductor-divisor target, but do not select one."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2569_periodic_affine_phase_certificates/_proof

***

Expand the affine identity at the variable x. Its slope and constant terms
give exactly

    c_(i+1)=2^(a_i-e_i)c_i,
    d_(i+1)=(m d_i+b(1-c_i))/2^e_i.                 (1)

Dyadic coefficients remain dyadic. At equal counts c_K=c_0. Composition
gives the precise seam condition

    d_K=d_0 iff b N_v=c_0 b N_w+D d_0.             (2)

This is also y_0=c_0 x_0+d_0. Starting from that equality, every subsequent
phase evaluation follows from (1); (2) closes the coefficient family.

If x_0=u/q in lowest terms and the prescribed target y_0=v/q' has q'|q,
choose a positive integer c_0 solving

    c_0 u = v(q/q') mod q.

The inverse of u exists modulo q; adding a positive multiple of q makes c_0
nonzero. Then d_0=y_0-c_0 x_0 is an integer. Recurrence (1) and (2) give the
required dyadic certificate. Conversely, a localized evaluation of x_0 can
introduce only denominator factors dividing 2m in addition to q. Every closed
target denominator divides |2^A-m^K|, coprime to 2m. Hence q'|q. This proves
the equivalence and explains why finding a certificate for a supplied target
does not force a target to exist.

For the four-phase expression write r=d_i/b. A weighted sum, with weights
(1/4,1/4,1/2), of the three actual source rows
2^a_j x_(j+1)-m x_j=b gives

```text
H_i(x_i) = (c_i-mr/4)x_i
         + (2^a_i-m)r x_(i+1)/4
         + (2^a_(i+1)/4-m/2)r x_(i+2)
         + 2^a_(i+2)r x_(i+3)/2.              (3)
```

For b=1 its coefficients are dyadic. For other b the division by b must
remain visible; localized affine coefficients need not make (3) localized.
Short cycles can repeat a source phase in (3); the retained source has four
distinct phases and all four displayed initial coefficients are nonzero.

For w=(1^12,2,3,7), q=2428309=13*186793, the first four phase numerators
are (14455403,22897259,35560043,54554219). Its maximum is 2188171493/q.
The first three exponents are one, so

    1=(-3x_0-x_1-4x_2+4x_3)/4.

For v=(1,1,1,3,1,1,1,1,1,2,1,2,1,2,5), take

    c_0=186793/16777216,   d_0=167950761/16777216,
    y_0=(-503105111x_0-167950761x_1
         -671803044x_2+671803044x_3)/67108864 = 131/13.

The target phases are (131,203,311,473,179,275,419,635,959,1445,1087,
1637,1231,1853,1393)/13. Its primitive rank is (15,1853/13), strictly
below the source rank. This is the target already available in
[[theory/g0_cycles/L2565_cyclic_source_literal_returns/_index|L2565's literal return]];
the additional object is its incident affine certificate.

For the five-word v=(1,2,1,2,2), present v three times only to match the full
source counts, and take

    c_0=186793/33554432,   d_0=822262185/33554432,
    y_0=(-2466039383x_0-822262185x_1
         -3289048740x_2+3289048740x_3)/134217728 = 319/13.

Its primitive phases are (319,485,367,557,421)/13 and its rank is (5,557/13).
Recurrence (1) checks all fifteen coefficient identities and the seam for
both witnesses. The evidence retains every map and verifies every literal
valuation, phase and primitive rank. Conductor 13 remains; neither witness
is ordinary.

There is a related count restriction. In binary time, with source bit a and
target bit e, coefficient propagation is

    r_next=m^(e-a)r,
    d_next=(m^e d+b e-r_next b a)/2.

A nonzero periodic slope forces equal total weights at a common binary
length. More generally an affine identity between the full returns forces
m^(K_target-K_source)2^(A_source-A_target)=1, hence both full counts agree.
Pointwise closure at the source phase is weaker than equality of affine maps.
This blocks count changes within periodic nonconstant affine certificates,
not count changes by every possible source construction.

The native controls certify the allowed 5x+1 descent (13,33,83) to
(17,43,27) and the offset-59 six-cycle descent, while identity certificates
on their least controls fail strict rank and negative conjugates fail
positivity. For positive unit forcing the product identity
product_i(m+1/x_i)=2^A also rules out reducing every phase strictly against
a permutation at equal counts. Maximum descent may raise some phases.
