---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/paid_linear_images
title: Paid linear images and the integer-root gap
desc: Adaptive primitive collisions supply cofinal prescribed sources at full literal cost; H1-specific escape from their fixed integer root remains open.
tags: []
sources: []
created: 2026-10-27T16:40:00Z
updated: 2026-10-27T16:40:00Z
---

# Paid linear images and the integer-root gap

***

The target is [[theory/spine_potential/L527_g1_tower_kill/_index|L527's exclusion of divergent positive integer orbits whose checkpoint depths tend to infinity along all late present-dominated times]]. The complete original run-gap word, including every shallow burst, supplies

```text
f(x)=1+sum_(j>=1) 2^G_(j-1)(2^g_(j-1)-1) x^S_j,
q=2/p,     eta=f(q)=-e(p-2)x_0 in Z_2.
```

Only one original ordinary integer x_0 identifies this dyadic value with a bank. Finite real sums price coefficients; no real infinite sum or changing finite residue replaces that integer. A fixed initial even prefix keeps its exact affine pullback and fixed cost. The strict Thue--Morse relation x_0=4M-1 and rho=M remains a calibration, with no automatic transfer to arbitrary H1 words.

All results here are author-recorded, tier 0 where filed. L527 is open.

## Whole-target argument

1. Assume a divergent positive shortcut orbit with tending depths at every sufficiently late pd time. Keep its original x_0 and its complete word.
2. [[theory/g1_tower/L3509_critical_height_source_cost/_index|L3509 supplies critical coefficient growth from divergence]]: with F_L=sum_(i<=L) f_i q^i, one has F_L=2^o(L). No real convergence or regular slope is assumed.
3. [[theory/g1_tower/L3521_cofinal_paid_linear_images/_index|L3521 constructs cofinal prescribed linear sources with full positive margins]]. Their evaluated precision satisfies nu/L -> 2 log2 p, their full literal cost is at most K p^L(b+F_L), and their full content is the stabilized positive odd coefficient gcd h.
4. **[GAP]** Use tending pd structure to force a paid source to be nonzero at the same admissible negative integer bank. In the constructed family this means escape from a persistent primitive linear factor z+x_0. No H1-specific operation proving this is supplied.
5. [[theory/g1_tower/L3498_graded_source_ceiling/_index|L3498 supplies the ordinary integer ceiling]]: a nonzero image at that bank has magnitude at least 2^nu times its odd content and at most its full literal norm. The large gain would contradict this ceiling.

The root obligation is not a new strictly weaker keystone: [[theory/g1_tower/L3522_paid_linear_integer_root_criterion/_index|L3522 identifies it with finite integer-bank nonrealization in this critical-growth setting]]. Its equivalence is author-recorded, with no independent referee classification.

## The cost construction

The [[theory/g1_tower/L3515_exact_correction_images/_index|exact image module]] and [[theory/g1_tower/L3516_controlled_correction_lift/_index|controlled literal lift]] apply at J=D=1. For any k, a two-variable pigeonhole collision gives nonzero integers U,Vv of magnitude at most 2^k with

```text
U+Vv*eta = 0 modulo 2^(2k).
```

Divide by the whole gcd g, choose the coprime pair (u,v) with v>0, and set nu=2k-v2(g). Then nu>=k, u and v are odd, and max(|u|,|v|)^2<=2^nu. Let L be maximal with p^(2L)<=2^nu. The image V=h(u+vz) has content exactly h and coefficients less than hp^(L+1). Its difference from p^L z-B_L has even coefficients, old evaluated contact L+1, and evaluation zero at 1 modulo h. It therefore has the required correction lift.

Adding the base source gives

```text
P(x,z)=A(x)z-[A(x)f(x)]_<=L,       A(0)=1,
V=p^L P(q,z),
W_(L,b)(P)<=K p^L(b+F_L),
2^nu h/W_(L,b)(P)>=h p^L/[K(b+F_L)] -> infinity.
```

The fixed K is explicit in L3521 in terms of one finite Bezout prefix. The numerator and every denominator are paid. Formal x-contact is at least L+1; the greater nu is evaluated contact. Selection uses a finite original-word prefix through precision 2k, not only the first L coefficients. These distinctions prevent an unsupported replacement of older formal-contact conditions.

Degree one suffices for this cost step. It does not supply the stronger small image ball, a fixed arbitrary precision schedule, or nonvanishing at the bank.

## What the integer root costs

For fixed b, eta outside {-1,...,-b} is equivalent to eventual root separation of the constructed family. The slope hv is odd, so a root at a would force the contact to equal v2(eta-a), which is bounded on this finite set unless eta equals one of its members.

Conversely, if eta=-M is an ordinary integer, every sufficiently late primitive collision satisfies |u-Mv|<(2^nu) and u-Mv=0 modulo 2^nu. Hence (u,v)=(M,1), and every constructed image is h(z+M). This is a forced root, not a numerical failure of lattice reduction.

The [[theory/g1_tower/L3519_integer_target_coset_minimum/_index|exact integer-target minimum]] also shows why a strict image ball is stronger than cost. Put N=(p^L a-B_L)/2^J at a=sM and g=gcd(h,1-a). If 2|N|<2^(nu-J) and |N|>=M(h/g-1), the minimum W_M(E) over the full target coset is |N|, attained in degree one. For a=-M, its image-ball ratio is (M+F_L)/(1+F_L)>=1. This is not an H1 counterexample; it isolates the geometry that H1 would have to exclude.

Removing this root is not a repair. [[theory/g1_tower/L3520_prescribed_image_root_division/_index|L3520 proves that every prescribed image is a dyadic isometry]]. Dividing by a retained integer root leaves a polynomial equal to 1 modulo two, with contact zero everywhere in Z_2. Literal synthetic division costs at most D/b times the original norm but cannot restore that lost contact.

## Controls and finite certificates

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/evidence/_index|portable evidence]] retains thirty complete collision sources at k=64,128,256 for ten specified series. It checks the collision box, full gcd loss, prescribed coefficient, numerator identity, image, full content, evaluated order and the explicit K bound. At k=256 and b=16:

| Series | L | nu | Full gain floor | Bank root |
| --- | --- | --- | --- | --- |
| Strict Thue--Morse | 161 | 512 | 249 | none in the tested interval |
| Variable shallow filler | 161 | 511 | 249 | none in the tested interval |
| Critical floor | 161 | 512 | 240 | none in the tested interval |
| Critical ceiling | 161 | 512 | 232 | none in the tested interval |
| Digit bank seven | 161 | 512 | 251 | -7 |
| Rational bank -7/5 | 161 | 512 | 251 | rational root only |
| Quadratic control | 161 | 512 | 249 | none in the tested interval |
| Plus-three cycle | 161 | 512 | 184 | -1 |
| Minus-three cycle | 161 | 512 | 250 | +5 |
| Plus-five cycle | 110 | 512 | 234 | -3 |

The cyclic finite margins do not assert critical growth for their series. Their exact bank roots survive. The negative-offset bank is positive and is not excluded by a negative-bank guard. The multiplier-five bank is -(p-2)x_0, and the affine control Delta(s)=9(s-7)/4096 retains its admissible root seven.

The strict and variable-filler samples give no cofinal root-separation theorem. The infinite cost theorem is proved by pigeonhole and the literal lift, not extrapolated from this table.

## Stronger guards and precision controls

The [[theory/g1_tower/L3517_fixed_support_image_guard/_index|fixed-J evaluated image guard]] remains sufficient: 2^J W_b(E)<p^L(1+F_L) makes the image negative on the whole trial interval while L3516 separately pays the literal norm. A failed sufficient literal sign bound does not mean this evaluated guard fails.

An integer-only guard is weaker still. For a rational eta=a/c with c>1 odd, fixed J, and gcd(a,c)=1, choose kappa near p^L/c with kappa*c=p^L modulo 2^J and kappa(c-a)=0 modulo h. Such a kappa exists by taking a suitable odd multiple of h/gcd(h,c-a). Then V=kappa(cz-a) lifts by L3515, its full source costs p^L 2^o(L) by L3516, and it has no integer root. Nine retained lifts for -7/5,-13/3,-1/3 verify this calculation. The first two values fail the interval image-ball guard while passing the integer guard. They are controls, not H1 run-gap words.

Nor is p^L cost valid at every imposed precision slope. [[theory/g1_tower/L3523_quadratic_prescribed_precision_bound/_index|L3523 gives a noninteger bounded-digit control]]: for the odd dyadic root of z^2+z-4, every V=z+1 modulo two with contact nu obeys W_3(V)^2>=2^nu. Thus nu/L>2 log2 3 prevents 3^L 2^o(L) image height, in every degree. The twenty-four degree/slope tests preserve that distinction. Adaptive precision in L3521 tends to the limiting ratio and does not contradict the bound.

## Exact remaining input

For a precise consumer, fix any integer b>=1 and the complete run-gap
word of a hypothetical divergent positive 3x+1 shortcut orbit with
checkpoint depths tending to infinity along every sufficiently late
pd time. Keep its original odd x_0 and all shallow gaps. Write
S_j=d_0+...+d_(j-1) and G_j=g_0+...+g_(j-1); the series above
uses the actual positive run lengths d_j and even gaps g_j. Its
dyadic value is eta=-x_0, and divergence gives the stated critical
growth. A sufficient new input would force, at arbitrarily large k,
a primitive collision (u,v) from the finite prefix through precision
2k with

```text
u-Mv != 0 for every integer 1<=M<=b.
```

The collision must retain all hypotheses of L3521, including its
whole-gcd precision loss and choice of L. The resulting source has
the full paid norm

```text
W_(L,b)(P)=sum_(i=0..L, j=0..1) |P_ij| 2^i 3^(L-i) b^j
          <= K 3^L(b+F_L),
V=3^L P(2/3,z), content(V)=h,
2^nu h > W_(L,b)(P) eventually.
```

An alternative construction is acceptable if it proves the same
nonvanishing and pays its own full numerator, denominator and content.
The initial-even-prefix pullback described above retains the original
integer when necessary. A result about unbounded depths, a regular
grammar, a changing integer bank, or an unpriced image does not supply
this input. L3522 explains why generic critical growth cannot separate
the root. The missing H1 implication is unknown here, not refuted by
any of the controls.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/modular_contact/quotient_transport|complete kernel transport]] removes a restricted-correction obstruction but gives no H1 root-escape theorem. Short good pd windows alone provide no bound forcing the primitive collision denominator away from one. H1 must enter through additional arithmetic; generic critical growth is insufficient, as the digit-bank control demonstrates without being an H1 word.

The strict branching theta system has its separate joint-specialization gap. Its two transforms are (X,Y)->(X^4,Y^2) and (X,Y)->(X^4,X^4Y^2). At level two the diagonal exponents are (16,4) and the shifts are 0,8,16,24. The identity

```text
Psi(X,Y)=sum_(j=0..3) (-1)^tau(j) X^(j^2) Y^j Psi(X^16,X^(8j)Y^4)
```

does not provide a finite vector under one fixed transformation. Merely changing the absolute value to a dyadic one does not supply that functional hypothesis. The published Mahler and q-series sources named in the theta continuation provide no invoked value theorem here; pairwise formal independence is not joint or specialized independence.

The uniform multi-anchor S-unit input is also separate. A finite original bank can realize several complete windows, but allowing that bank to grow with the number of windows does not bound the constants for one infinite orbit. Fixed-dimensional inequalities do not supply the required growing-support estimate. Neither this observation nor persistent integer roots is an impossibility theorem for every H1 method.
