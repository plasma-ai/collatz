---
name: theory/g2_divergence/L4698_guarded_reset_original_height/_proof
title: Exact original quotient and reset deposit
desc: Retain the ordinary positive conductor, full ternary cancellation and negative word to separate contact height from the actual source charge.
tags: []
sources: []
created: 2026-10-28T10:24:00Z
updated: 2026-10-28T10:24:00Z
---

# Exact original quotient and reset deposit

The notation and complete guards are those of
[[theory/g2_divergence/L4698_guarded_reset_original_height/_index|the claim]].
All arguments here are author-recorded.

## The two actual endpoints

L4697 supplies the fixed positive paid source and the F relation

    y_F=(43/6912)(x_F+5)-1/27.

The input cylinder gives X=x_F+5=2^(3r)H with an ordinary positive
integer H. Put N=(3r-14)/2, B=N+3 and e=r/2+4. The source's literal
word through the reset is 100101, then N copies of 10, then 010101000.
The first six bits send its constant term -1/27 to 1, giving
1+43X/2^14. The alternating pairs give 1+43*3^N H, and the last nine
bits have affine map z -> (27z+74)/512. Thus

    x=(3^(2r)H-5)/2,
    y=(101+43*3^B H)/512.

No original is changed in deriving these identities. Eliminating H gives

    y=a(x+5)+q,
    a=43/(256*3^e),
    q=(101*3^e-215)/(512*3^e).

The next W_s guard makes a(x+5) zero modulo 2^(3s-8). Since
3s-8>=L+1, the exact depth is

    L=v2(613*3^e-215)-9.

## Primitive original contact

Set v=43 and u=(613*3^e+215)/2. This is an odd positive integer,
and 2u=11*3^e modulo43 is nonzero, so -u/v is primitive. The exact
source comparison gives

    43x+u=256*3^e*(y+1).

It has binary contact K=L+8. Also
512(y+1)=613+43*3^B H is nonzero modulo3, so v3(y+1)=0.
The original input clock and odd count are t=217+3r and o=143+2r;
therefore c=min(o,v3(43x+u))=e. L4680 gives the primitive coordinates

    U=(2^t u+43A_t)/3^e,
    V=43*3^(o-e),
    nV+U=2^(t+K)h,
    h=(y+1)/2^L,
    2^(L+9)h=613+43*3^B H.

The next K input letters are an initial segment of I^s. The center is
less than -5; I multiplies its displacement from -5 by 9/8, and the
two odd interiors stay negative. This proves the whole local negative
word. The monotone affine intercept A_j/3^O_j also makes the original
pullback negative at every earlier input clock.

Since 613*3^e-215 is positive,

    2^(L+9)<=613*3^e-215<613*3^e,
    h/H>(43/613)*3^(B-e)=(43/613)*3^(r-8).

For k>=1 one has r>=262, so h>11. At k=0, r=6, q=431/2187 and
L=1, giving h=(613+10449H)/1024>10; integrality gives h>=11.

For the precise strict-height consequence, put beta_j=A_j/3^O_j,
beta=beta_(t+K), rho=(3^o/2^t)(beta-beta_t),
C=(1+beta)/(n+beta) and M=2^(t+K). The full negative guard is
u>rho v. L4680's exact identity is

    U+V=C M h+(n-1)2^t(u-rho v)/(3^e(n+beta)).

Here n>1, so U+V>C M h>=11 C M. The strict budget U+V<2 C M
is impossible at these centers. This does not exclude a different
center or an actual common future.

## The deposit is a different quantity

The source odd count through W_r is w=(3r-2)/2. For
G=3^w/2^(3r+1), direct substitution of the two endpoints cancels
the H-dependent term:

    A=(y+1)/G-(y_F+1)=613/(512G)-26/27.

Put V_F=a_F^2 X, with a_F=43/6912. Since X=2^(3r)H,

    A/V_F<613/(256a_F^2 3^w H)
           <=156928/16641<10.

The maximum of the displayed upper bound is at r=6,H=1. Put
H_r=3^(2r)/2^(3r+1)>1 and lambda=a/a_F=3^(-r/2-1)<=1/81.
The input endpoint gives x+5=H_r X+5/2, while G=lambda H_r.
Consequently

    V_F-a^2(x+5)/G
      =a_F^2[(1-lambda)X-lambda*5/(2H_r)]>=V_F/2,

using X>=2^18. Combining this with A<10V_F proves
A+20a^2(x+5)/G<=20V_F.

Finally Y_F=y_F+1=a_F X+26/27>=a_F X, and hence

    A/Y_F<(49653/43)*3^(-3r/2)/H
          <=(49653/43)*X^(-3/4).

The last inequality follows from H>=1 and 9>8. Neither this estimate
nor the quadratic budget applies automatically at a later comparison
state with different a,q.

## Integrality and controls

H>=1 and the integer h are consequences of one positive ordinary
original with the full binary guard. The constants 43 and 613 and
the cancellation c=e use the native ternary plus branches. The signed
native coordinate has negative even deposits; the quinary coordinate
is 3x+1 and has different gains. Substituting these ternary constants
into either control map is not justified. The exact evidence replays
their native cycles. No control cycle is excluded by this claim.
