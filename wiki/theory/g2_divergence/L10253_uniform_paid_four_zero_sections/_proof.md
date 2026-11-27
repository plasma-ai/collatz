---
name: theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_proof
title: Proof of L10253
desc: |
  Explicit all-direction rows, growing-level transport and full original content.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10253

***

**Verification.** Complete author argument. The symbolic identities and finite
original-prefix controls are checked by the linked evidence; no independent
review or Lean warrant is asserted.

## Prefix model

Write P_j(X)=a_j X+E_j, with P_0=(1,0). An E letter sends (a,E)
to (3a,3E), and a C letter at position j sends it to (a,E+2^j).
For an ordinary source y, P_j(y)=2^j y_j. For integer coefficients c_j,
put F_i=sum_j c_j P_(j+i) and price B(c)=sum_j |c_j|. All a_j are odd,
so every delayed leading coefficient has parity sum_j c_j. A genuine
row means that parity is odd. Evaluated zeros are F_i(y)=0, not
vanishing of both polynomial coefficients.

## A uniform section on one cylinder

For W=(EC)^3(EEC)^2, its length is12 and its ordinary cylinder is

    y=898 modulo4096 = 2+128ell, ell=7 modulo32, ell>=7.

This follows directly from P_12=(2187,10346): integrality at time12
requires 2187y+10346=0 modulo4096, whose unique solution is898.
The prefix recurrence, or induction on the letters, also proves that
this residue realizes the entire stated word.

For any integers A,d define

    c0 = 20A-540d +(504A-7776d)ell,
    c2 = -5A+99d +(-234A+2592d)ell,
    c4 = 9d +(67A-1458d)ell,
    c7 = (-5A+162d)ell,

and set all other c_j through8 to zero. Direct expansion gives

    s=5A-162d, L=5+396ell,
    F0=s(1,-y), F1=3s(1,-y),
    F2=3s(1,-y), F3=9s(1,-y),
    F4=9L(A,-2A+128d).                              (1)

These are identities in the independent indeterminates A,d,ell.
The evidence expands both coefficients of all five forms exactly.
For odd A and gcd(A,d)=1, s is odd and

    gcd(A,-2A+128d)=1.

Thus9L is the full coefficient content. The primitive evaluation is
128(Aell+d), giving the stated nonvanishing test and precision. In
particular a zero evaluation is explicitly excluded from first failures.

The row for (A,d) is A times the row for (1,0) plus d times the row for
(0,1). Their exact norms for ell>=1 are25+810ell and630+11988ell.
The triangle inequality proves

    B(c) <= |A|(25+810ell)+|d|(630+11988ell).           (2)

## Every growing level

Let r>=3, H=3^(r-3), D=4^(r-3), p=64D and tau=2(r-3).
The first EC blocks give

    P_tau(X)=HX+2D-2H.

Since the state y' at tau has the base word as a suffix, it satisfies

    y'=2+128ell', ell'=7 modulo32.

The identity D*y'=H*y+2D-2H implies
H(y-2)=128D*ell'. Because H is odd, y-2 is divisible by128D.
Consequently y=2+128D*ell with ell'=H*ell. Positivity and the
noncyclic suffix imply ell>=1. This derives the cylinder parameter
using the integrality of the actual source.

Apply the base row with ell'=H*ell and d'=H*d, leaving A unchanged,
and shift its positions by tau. Its support is contained in0,...,2r+2.
A local form (u,v) transports to (Hu,(2D-2H)u+Dv). Hence

    F_i=q_i H(5A-162H*d)(1,-y), q=(1,3,3,9),
    F4=Lambda*(A,-2A+128D*d),
    Lambda=9H(5+396H*ell).                          (3)

No rank assumption on the full polynomial stack is needed. The initial
root is odd when A is odd, and the full local content is exactly Lambda
when gcd(A,d)=1. The primitive evaluation is2p(Aell+d). Substituting
ell',d' in (2) proves the price in the statement. Padding with zeros
preserves all forms and price on every longer actual continuation.

Conversely, if (A,B) is primitive with A odd and2p dividing Ay+B,
then y=2 modulo2p gives B=-2A+2p*d for an integer d. Primitivity
implies gcd(A,d)=1. Thus the construction realizes every such direction
after its displayed odd scalar. It does not identify the least scalar.

## Full original-source pullback

Let one ordinary source z reach y at time T, with P_T(X)=aX+E and
az+E=2^T y. The same coefficient row has original output

    Lambda*(Aa,AE+2^T B), B=-2A+2p*d.

Set gamma=gcd(Aa,AE+2^T B). Since A is odd and gcd(A,B)=1,

    gcd(A,AE+2^T B)=1.

Therefore gamma divides a, a power of3, and is odd. The entire content
is Lambda*gamma, the primitive direction is

    f=(Aa/gamma,(AE+2^T B)/gamma),

and, when Aell+d!=0,

    Q(f)=2^(T+2r+1+v2(Aell+d))*gamma
                         /( |A|a+|AE+2^T B| ).     (4)

The initial root is H(5A-162H*d)a(1,-z); it remains odd. All prices
are unchanged. Neither primitive coordinate nor any three-primary
content is discarded.

To lift an arbitrary primitive original direction (u,v), require u odd,
uz+v!=0 and v2(uz+v)>=T+2r+1. Define

    g=gcd(a,u), theta=a/g,
    A=u/g, B=(av-uE)/(2^T*g), d=(B+2A)/(2p).        (5)

The numerator for B is divisible by g. It is divisible by2^T because
az+E=2^T y and2^T divides uz+v; g is odd. Furthermore

    Ay+B=theta*(uz+v)/2^T,

so d is integral. Since gcd(A,theta)=gcd(A,v)=1 and
2^T B=theta*v-AE, we have gcd(A,B)=1. The pullback of (A,B)
is exactly theta(u,v), so its full content is Lambda*theta. Equations
(2)--(5) give an explicit bound for the original coefficient price.

## Scope and controls

This is a paid representation theorem on actual specified cylinders.
It neither forces their cofinal occurrence under arbitrary H2 nor forces
a favorable value of (4) on one original source. In particular rounding
directions toward the fixed integer ceiling still gives Q tending to z.

The signed fixed-point form at z=0 is a vanishing form and is excluded
by the explicit nonzero test. The constants in (1) use ternary prefix
matrices. The native quinary chart is z=3x+1, z=1 modulo3, with E(z)=5z/2;
its matrices, cylinder arithmetic and content change. No unchanged
quinary construction or real-limit nonvanishing is asserted.
