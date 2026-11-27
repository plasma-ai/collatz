---
name: theory/g1_tower/L3160_repeated_reset_compression/_proof
desc: |
  Exact affine compression, nondegenerate signed sums, and the
  fixed-term arithmetic argument with one fixed integer.
tags: []
sources: []
created: 2026-10-26T05:32:07Z
updated: 2026-10-26T05:32:07Z
---

# theory/g1_tower/L3160_repeated_reset_compression/_proof

***

The arithmetic source is used through
[[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's recorded fixed-term inequality]].
Its full published proof is an external premise. Everything else below is
an elementary deduction in the stated positive-integer domain.

Begin on the g=1 face. Write

```
Y_j=3^d_j m_j,   r_d=3^d/2^(d+1).
```

The exact reset gives

```
Y_(j+1)=r_(d_(j+1)) (Y_j+1).
```

For d>=2, r_d>=9/8. A one-reset map has the fixed-point form

```
f_d(Y)=r_d(Y+c_d)-c_d,
c_d=3^d/(3^d-2^(d+1)),   1<c_d<=9.
```

Its fixed point is -c_d, a negative rational number, so it is not a
positive exit coordinate. More generally let u=(d_1,...,d_l) be a
nonempty base block with every d_i>=2. Its map is

```
F_u(Y)=R_u(Y+c_u)-c_u,
R_u=3^D_u/2^K_u,
D_u=sum_i d_i,  K_u=D_u+l.
```

Here c_u=C_u/(3^D_u-2^K_u), with a positive integer C_u. The constant
c_u lies in (1,9]: composing affine maps expresses it as a convex
combination of the individual c_d, with positive weights
(r_d-1) times the later products, divided by R_u-1. In particular
3^D_u-2^K_u is positive and odd. Repeating u L times gives exactly

```
F_u^L(Y)+c_u=R_u^L(Y+c_u).                       (1)
```

These are rational identities. Integrality enters only when they are
evaluated on the same actual integer orbit.

### Fixed-number compressed budget

Suppose an actual finite g=1 chain, with all future depths at least 2,
is concatenated as u_1^L_1 ... u_q^L_q, where L_h>=1. Put

```
D=sum_h L_h D_h,  K=sum_h L_h K_h,  S=sum_h D_h,
A_h=3^(L_h D_h), B_h=2^(L_h K_h), R_h=A_h/B_h,
Delta=product_h (3^D_h-2^K_h).
```

S measures the depth mass of the un-repeated descriptions, not of the
full chain. If its initial exit Y>72, then for every eps>0,

```
K <= (1+eps)log2 Y + eps*alpha*D
     +(q+1+eps)*alpha*S + C(q,eps),              (2)
```

where alpha=log2 3 and C(q,eps) is finite on the published Evertse
premise, independent of the blocks, repetitions and realizing integer.

Proof. Repeated substitution in (1) gives the q+1-term expression

```
Y_out = (Y+c_1) product_h R_h
   + sum_(h<q) (c_(h+1)-c_h) product_(t>h) R_t - c_q.
```

Multiply by Delta*2^K. Its integer coordinates are

```
X_0=Delta (Y+c_1) product_h A_h,
X_h=Delta(c_(h+1)-c_h) product_(t<=h)B_t product_(t>h)A_t,
X_q=-Delta c_q product_h B_h.
```

Their sum is Delta*2^K Y_out, with exact 2-valuation K because both
Delta and the actual exit Y_out are odd. Zero correction coordinates
may be omitted.

For increasing constant depths, c_h decreases, so X_0 is positive and
every other term negative. Their total is positive; this immediately
excludes every nonempty zero subsum. Arbitrary blocks need one extra
argument. Divide the expression by product R_h. Its total negative part
is at most

```
9 sum_(h=1)^q (8/9)^h < 72.
```

Since Y+c_1>72, no zero subsum can contain X_0. Remove zero subsums
among the correction terms successively. The sum is unchanged, X_0
survives, and at most q+1 integer coordinates remain with no nonempty
zero subsum. This removal requires neither an unproved independence
statement nor a hidden choice of another seed.

For a nonzero integer z let out(z)=|z|/(2^v2(z)3^v3(z)). All powers of
2 and 3 multiplying the displayed coefficients disappear from their
outside parts. Write v=v2(X_0) and s=min v2(X_i) over the retained set.
Because X_0 survives, s<=v. Also

```
product_i out(X_i)
    <= (10 Delta Y)(9 Delta)^q 2^(-v),
H=max_i |X_i| <= 10 Delta Y 3^D,
log2 Delta <= alpha S.
```

Deleting coordinates cannot increase the outside-part product, since
each such part is a positive integer. The first estimate keeps the
potentially large valuation of X_0; discarding that saving would break
the argument. The height estimate uses B_h<A_h and 1<c_h<=9.

Evertse's Theorem 2, with S_places={infinity,2,3} and T_places={2},
gives K-s<=log2(product out(X_i))+eps log2 H+C(q,eps), after taking
the worst of finitely many term counts at most q+1. Substituting the
three bounds and s<=v proves (2), absorbing log2(10)+q log2(9) into
the constant. This is a proof of a fixed-q statement, not a bound on
the dependence of C upon q.

### A genuine sufficient compression criterion

Consider an infinite g=1 depth tape with all sufficiently late depths
at least 2. Let H_n be the sum of its destination depths through the
nth reset. Suppose cofinally many endpoints have a preceding segment
described by at most q repeated base blocks for one fixed q, with total
depth F_n and base-description depth S_n satisfying, with the selected
start indices tending to infinity,

```
liminf F_n/H_n > p=(alpha-1)/alpha,
S_n/H_n -> 0.                                    (3)
```

Then no positive integer realizes the tape, conditional on the same
published fixed-term premise. The statement does not require H1;
its application to H1 is a class exclusion.

Indeed an actual exit sequence grows at least as (9/8)^j. Hence the
sum of log2(1+1/Y_j) is finite, and exact iteration gives

```
log2 Y_i = log2 Y_0 + alpha H_i - K_i
            + sum_(j<i) log2(1+1/Y_j)
         <= (alpha-1)H_i + O_(Y_0)(1).
```

This uses the one fixed initial integer. At the start of a selected
segment H_i=H_n-F_n, and the assumption on selected starts gives Y_i>72
eventually. Insert the height bound into (2), use K_segment>=F_n and S_n=o(H_n),
and divide by H_n. Writing theta=F_n/H_n gives

```
theta <= (1+eps)(alpha-1)(1-theta)
            +eps alpha theta+o(1).
```

A sufficiently small fixed eps contradicts the strict inequality in
(3), since its limiting threshold at eps=0 is p. All fixed source
constants and the initial bank disappear after this division.

### Executed case: several long plateaus, no single sufficient plateau

Take g=1, and repeat each depth d=2,3,... exactly

```
L_d=ceil((5/4)^d)
```

times in the destination-depth sequence. This specifies destination depths, without asserting an integer realizer.

For a geometric sequence with base b>1,

```
sum_(d<=h) d ceil(b^d) ~ h b^(h+1)/(b-1).
```

Ceilings add only O(h^2), and the weighted geometric sum has the stated
asymptotic by its elementary closed formula. The last q plateau masses
therefore occupy a fraction tending to 1-b^(-q), while their total
description depth is O_q(h)=o(H_h). For b=5/4 and q=3 this fraction is
61/125>3/8>p. Formula (3) excludes an integer realizer. In fact the
same argument handles every fixed b>1 by choosing q sufficiently large.

This is not merely the old single periodic-approximant test. For b=5/4,
one plateau occupies fraction 1/5, and its depth mass divided by the
preceding depth mass tends to 1/4, below alpha-1. The elementary
one-plateau precision-versus-height comparison therefore has negative
leading margin. Jointly keeping three compressed endpoint pairs is what
lets the fixed-term arithmetic theorem use their combined mass.

The comparison with periodic approximation is developed in the
[research account](../../../research/spine_potential/g1_tower_kill_l527/adaptive_carry/repeated_reset_compression.md).


## Controls and verification scope

For odd multiplier a and carry sign c, the shifted coordinate
z=(a-2)x+c gives reset

```
2^(g+d')m'=a^d m+c(2^g-1).
```

For 3x+1 the depth-1, gap-1 bank-1 cycle makes (3^d-2^(d+1))m+1
zero; depth at least 2 is essential. For 3x-1 the depth-2, gap-1
bank-1 cycle makes (3^d-2^(d+1))m-1 zero. The leading factor is then
Y-9, so the positive-sign proof cannot be transferred. The 5x+1 bank-1
cycle has depth 2 and gap 3 and satisfies 32=25+7, outside this g=1
hypothesis. Its actual-state filter is 2^d m=1 modulo 3.

The same integer is used in integrality of the finite coordinates and
in the bounded initial-height constant in the sufficient criterion.
No equality of real and 2-adic infinite sums is asserted. All claims are
author-recorded; the executable evidence checks finite identities, not
the published premise or the infinite limits.
