---
name: theory/g2_divergence/L10255_bounded_scalar_quadratic_price/_proof
title: Proof of L10255
desc: |
  A complete price lower bound, explicit growing content and its original-source limitation.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of L10255

***

**Verification.** Complete author argument, with exact symbolic and
original-prefix checks. No independent review or Lean warrant is asserted.

## The constructive upper bound

Use [[theory/g2_divergence/L10253_uniform_paid_four_zero_sections/_index|the base-cylinder identity of L10253]] with
A=63,d=1. Every coefficient is divisible by9. Dividing the entire row
by9 gives

    c0=80+2664ell, c2=-24-1350ell,
    c4=1+307ell, c7=-17ell,
    F0=17(1,-y), F1=51(1,-y),
    F2=51(1,-y), F3=153(1,-y),
    F4=(5+396ell)(63,2).                            (1)

The coefficient signs yield price105+4338ell. Since gcd(63,2)=1,
the entire local content is5+396ell. It is positive odd and F4(y)>0.

## Lower bound over every preimage

For an arbitrary row on the same support with four evaluated zeros,
write F_i=s_i(1,-y) for i<4, and F4=lambda(63,2). All s_i are
integers and have the parity of lambda. The full polynomial stack has
the exact left relation

    alpha=(288,432,0,-252,-158),
    beta=(-1296,-648,0,162,81),
    sum_i [alpha_i*A(F_i)+beta_i*B(F_i)]=0.           (2)

Substitution of each of the nine prefix columns verifies (2), with no
restriction on the coefficient row. Put

    U=8s0+4s1-s3, V=8s0+12s1-7s3.

Equation (2) becomes

    9yU+2V=544lambda.                              (3)

Since lambda is odd, U is odd, so |U|>=1. The largest deposit
coefficients in the i=0,1,3 rows are respectively666,922,8298.
From B(F_i)=-ys_i and the triangle inequality,

    |V| <= (8*666+12*922+7*8298)*B(c)/y
          =74478*B(c)/y.

Combining with (3) gives

    B(c) >= y*(9y-544|lambda|)/148956.              (4)

For bounded |lambda| this is quadratic on the whole unbounded source
cylinder. In (1), by contrast, lambda=(99y-38)/32 grows linearly and
its price is linear. No assertion of a global minimum is needed.

## The full original-prefix comparison

For one ordinary z reaching y at time T, write P_T=(a,E). The selected
row in (1) has original output

    (5+396ell)*(63a,63E+2^(T+1)).

The inner pair is primitive: every prime divisor of63a is3 or7,
and its second coordinate is2^(T+1) modulo either prime. Thus the
full original content is still5+396ell. Since ell=7 modulo32,
63y+2=128(1+63ell) has valuation8. Its primitive quality is exactly

    Q=2^(T+8)/(63(a+E)+2^(T+1)) <=128.              (5)

This selected direction cannot supply unbounded original quality.

Two actual original sources reach the same y=58242, ell=455:

| Original z | T | Primitive pair | Full content | Price | Q |
| --- | --- | --- | --- | --- | --- |
| 61356 | 8 | (15309,28484) | 180185 | 1973895 | 65536/43793 |
| 69026 | 5 | (1701,2710) | 180185 | 1973895 | 8192/4411 |

The differing primitive qualities retain their actual prefixes. Equal
local state and coefficient price do not identify the original consumers.
Varying finite ordinary realizers is a control, not a DIV construction.
