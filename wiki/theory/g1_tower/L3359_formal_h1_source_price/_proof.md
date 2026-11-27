---
name: theory/g1_tower/L3359_formal_h1_source_price/_proof
desc: "Tending formal H1 with the complete real envelope forces real descent and subexponential full positive source price."
tags: []
sources: []
created: 2026-10-27T15:56:59Z
updated: 2026-10-27T15:56:59Z
---

# theory/g1_tower/L3359_formal_h1_source_price/_proof

Let a be odd and eta in {1,-1}. The shortcut map sends odd x to
(a*x+eta)/2 and even x to x/2. In the chart R=(a-2)x+eta, a
formal parity word acts by aR/2 at a one and (R+eta)/2 at a zero.
Let d_t be its finite remaining run of ones at time t. The full real
envelope is R_t>=2^d_t, including R_t>=1 at even times. A time t is
present-dominated when phi(t)=3d_t-2t is at least every future score.
Tending H1 means the depths at these times tend to infinity.

At odd ordinal m, let e_m be the following even gap (e_0 is the
initial gap), J_m=sum_(i<=m)e_i and J_-1=0. Retain

    f_m=eta*2^J_(m-1)*(2^e_m-1),
    S_m=sum_(i<=m) f_i*(2/a)^i,
    V_m=R_(m+J_m), Y=R_0.

Then Y+S_m=2^(m+J_m)*V_m/a^m. All formulas retain f_0 and
the complete original prefix. Both kinds of step recur in the words
considered below. Their compatible dyadic chart bank is beta=-f(2/a).
An arbitrary real initial Y need not equal beta.

## A bounded real state forces a bounded-depth future maximum

Take a=3, eta=1 and fix a time t with R_t<=B, B>=2. Since R>=1,
both updates are at most 3R/2. The envelope therefore gives

    phi(t+j)<=3*log2(B)-2t-c*j,
    c=2-3*log2(3/2)=5-3*log2(3)>0.

Because phi(t)>=-2t, the last future maximizer exists and occurs
within 3*log2(B)/c steps. It is present-dominated and its depth is
at most 2*log2(B)/c. In particular 3/c<12.24 and 2/c<8.16;
both follow from 3^306<2^485. If bounded states recurred arbitrarily
late, these maximizers would contradict tending H1. Hence R_t tends
to infinity. The same proof works for eta=-1 as long as the full
envelope R>=1 is imposed. At a=5 the corresponding c is negative;
this descent proof gives no five-map conclusion.

## The full source price is subexponential

For a=3, eta=1 put A_m=Y+S_m and A_-1=Y. Direct substitution gives

    (A_m-A_(m-1))/A_m=(1-2^(-e_m))/V_m.

The preceding result gives V_m to infinity. Thus log(A_m/A_(m-1))
tends to zero; when V_m>=2 it is between zero and 2/V_m. Summing
and dividing by m proves log(Y+S_m)=o(m). This holds on the full
formal H1/envelope class at fixed Y>=1. It uses no positive integer
realization, and does not claim the stronger linear source-price bound
available for distinct positive integer states. It supplies a price
estimate, not a primitive-size or root-escape estimate.

## Precisely the convergent positive-integer shadow

Let a positive integer y reach 1 after sigma steps. Along any matching
parity prefix of a formal real orbit,

    R_(t+j)-(T^j(y)+1)=A_j*(R_t-y-1), A_j=3^o_j/2^j.

The positive affine offsets imply A_sigma<=2/(y+1). Each following
1,0 pair multiplies A by 3/4, so after k such pairs

    R_(t+sigma+2k)<=2+(3/4)^k*R_t.

Taking k=ceil(log_(4/3)(R_t)) reaches a state at most three. This
bounded-state conclusion is reached before any later parity disagreement.
The exact inequality 4^241>3^241*2^100 gives
2/log2(4/3)<4.82. No assertion that every positive integer converges
is used. For two distinct integer seeds their agreement length is
v2(x-y), at most log2|x-y|. Bounded rational cycles need not contract:
[[theory/g1_tower/L3363_full_prefix_repetition_certificates/_index|the repetition construction gives expanding negative rational cycles]].


## Verification standing

Author-recorded. The infinite deductions use the written argument; finite checks do not prove the remaining H1 supplier. No external unexamined result is used as a premise.
