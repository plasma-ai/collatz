---
name: theory/g1_tower/L12410_controlled_unit_source_obstruction/_proof
desc: One fixed positive integer admits a divergent controlled source with tending pd depths, the literal support and binary orders, finite real mass and integral quotient.
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# theory/g1_tower/L12410_controlled_unit_source_obstruction/_proof

***

## One ordinary integer throughout

Since 3^D_i u_i is odd, the displayed residue h_i is odd and nonzero. It is between 1 and 2^(D_(i+1)+2)-1. The numerator 3^D_i u_i+h_i is congruent to 2^(D_(i+1)+1) modulo 2^(D_(i+1)+2); division gives positive odd u_(i+1). Starting from y_i=2^D_i u_i, its D_i odd operations give 3^D_i u_i. The controlled even operation gives 2^D_(i+1) u_(i+1). Induction constructs one infinite ordinary trajectory from C.

This is not a change of finite realizer at each truncation. It is also not a literal Collatz trajectory: E_i has an adjustable odd offset. At C=16 its first offset is 111; at C=48 it is 77, both different from 1.

The odd mantissas satisfy

```text
u_(i+1) > ((3/2)^D_i/4) u_i.
```

The factor is greater than one for D_i>=4 and grows. Consequently u_i tends to infinity. Every value within its O-block is at least u_i, and its next value is the next stage start, proving divergence of the controlled trajectory.

## Whole-future pd times

Write t_i=sum_(j<i)(D_j+1) for the start time and s_i=3D_i-2t_i. The difference s_(i+1)-s_i=1-2D_i is negative, and s_i tends to minus infinity. Inside a stage at offset 0<=r<=D_i the depth is D_i-r and its absolute score is s_i-5r. Every later stage has a smaller start score and all its inner scores are smaller still. Thus the future maximum is attained either at the current offset or at the next start. The current offset is pd exactly when

```text
s_i-5r >= s_(i+1), equivalently 5r<=2D_i-1.
```

All its pd depths are at least (3D_i+1)/5, tending to infinity. The E time at depth zero is not pd. The supremum is an attained maximum here; the statement does not import literal-orbit pd lemmas into the modified system.

## Original source and both evaluations

There have been k_i=sum_(j<=i)D_j=i(i+7)/2 odd operations and i-1 earlier even operations at the i-th source contribution. The affine prefix identity therefore gives c_(k_i)=2^(i-1)h_i. Its binary order is i-1. Replacing every h_i by 1 produces the literal comparison word with precisely the same support and orders, hence the same kappa function.

At the end of stage i,

```text
C+F_prefix(2/3)=2^(k_i+i)y_(i+1)/3^k_i.
```

The binary valuation tends to infinity, proving the single identity C=-F(2/3) in Z_2. Also h_i<2^(i+6), so

```text
0<=c_(k_i)(2/3)^k_i < 2^(2i+5)(2/3)^(i(i+7)/2).
```

The right side is summable, proving finite real mass. The coefficient recurrence for (C+F)/(2-3z) gives dyadic rational coefficients. The binary identity makes them 2-adically integral, so they are ordinary integers; C>0 and F>=0 make them positive. This rederives the needed quotient fact directly.

For a primitive positive pair (a,b), the ordinary integer aC+b is positive and at most C(a+b), as C>=16. Divisibility by 2^v2(aC+b) then proves the stated surplus bound. It applies to every polynomial contact's positive image, regardless of its construction.

## What the countermodel decides

The full comparison retains support, valuations, tending pd depths, real summability, ordinary positivity and the integral quotient. The discarded datum is the literal requirement c_k=2^E(2^e-1), with coherent bank E. With one E per block it requires h_i=1. A proposed bound that ignores that datum must fail on this countermodel. A bound genuinely using it is not refuted.

The exact optimizer gives certificates 3,3,3 for C16 and 5,5,5 for C48 at (n,N)=(54,100),(104,200),(204,400). The C16 images have binary contents 106,212,420, while all three C48 selections have binary content zero. Thus a uniform height argument cannot be repaired merely by controlling binary gcd. The literal comparison gives 54,107,211 on these finite cuts; no claim about an infinite ordinary literal realization follows.

The source coefficients have logarithmic height O(sqrt(N)) up to degree N. This also tests a small-coefficient contact argument: if n<=theta N with theta<1/log2(3), then any sequence of contacts with coefficient height 2^o(N) has image height at most 3^n 2^o(N). Contact order gives 2^N|AC+B. For this ordinary C, eventually |AC+B|<2^N, so all those cheap images are roots AC+B=0, including the image-zero subspace. Small contact coefficients alone cannot force the required nonroot direction.

This is an author proof of a scoped control, not a refutation of L527. The usual signed and multiplier-five cycles and the original polynomial-clock Delta remain untouched.
