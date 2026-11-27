---
name: research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/finite_controls
title: "Finite source-payment controls"
desc: "Complete native finite optima, shifted carries, Schur borders and source-image comparisons."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Finite source-payment controls

***

All data here are exact integer or rational constructions. Decimal
values summarize retained exact witnesses; no claimed inequality uses
floating arithmetic. [[research/spine_potential/paid_excursion/overlapping_relations/compactness/source_payment/evidence/_index|The evidence entry point]]
reconstructs sources, row content, primitive vectors and endpoints.

## Correct tail and full native finite optima

At shortcut time u set c_u=Gamma lambda_u-x_u. The exact recurrence is
c'=c/2 at an even letter and c'=(3c-1)/2 at an odd letter. For a live
aligned endpoint N, let

    Gamma^(N)=(x_N+1)/lambda_N,
    c_u^(N)=Gamma^(N)lambda_u-x_u,  0<=u<=N.

This is the minimal real tail after appending all odds. It retains
c_N^(N)=1, all earlier c_u^(N)>=1, and c_u^(N)>=2 before an even step.
It does not assert that the actual integer follows the appended word.
The exact optimum here is exp Pi_m(H)=max_(u<=H,4|u,u<sigma)
lambda_u/(u+1), under the distinct-live-state finite identity of L7770.
The retained cases, with N the last such aligned endpoint, are:

| m | H | N | maximizing u | maximum c_u^(N), where short |
| --- | ---: | ---: | ---: | --- |
| 27 | 22 | 20 | 0 | 3806/729 |
| 27 | 55 | 52 | 44 | 184/9 |
| 27 | 100 | 56 | 44 | 2344/27 |
| 31 | 22 | 20 | 4 | 324670/59049 |
| 31 | 55 | 52 | 36 | 440/9 |
| 31 | 100 | 52 | 36 | 440/9 |
| 63728127 | 100 | 100 | 40 | retained exact fraction |
| 63728127 | 375 | 372 | 40 | retained exact fraction |
| 63728127 | 800 | 372 | 40 | retained exact fraction |
| 2^22-1 | 21 | 20 | 20 | 1 |
| 2^55-1 | 54 | 52 | 52 | 1 |

These tests preserve the finite maximum, not an asymptotic upper rate.
The original selected incoming-mass corrections and repeated-core
controls remain in their existing evidence owners. No shifted source
or real-tail completion replaces them.

## Both positive carry budgets

At block times set s_n=1/lambda_(4n). Then

    h_n^+=h_n+s_(n+1)-s_n
      =(b_n+16-3^(O_(n+1)-O_n))
        /(3^(O_(n+1)-O_n) lambda_(4n)).

The sixteen literal numerators are nonnegative, with zero only for
1111. On a finite-Gamma survivor with lambda_u tending to infinity,
sum h^+=Gamma-m-1. Thus the full overlap budget made from h^+ is
summable by the same double-sum argument as L12953. Replacing I_h by
I_h+I_h^+ is a valid conditional consumer, but does not give a unit
bound at every bank: at m31,h5,K6 the exact ratio
P_h/(I_h+I_h^+) lies between 18 and 19. Complete widening to K7 gives
zero positive net charge. The endpoint is time 52, including the new row.

For native multiplier a=5 the appropriate shift is 1/(a-2)=1/3,
not 1. The native-five checks use h+(1/3)Delta(1/lambda) and base five
in every literal coefficient.

## Simultaneous border tests

The one-column formula and full Schur increment of L12959 are checked
on (m,h,K,K')=(27,5,7,8), (31,5,6,7),
(63728127,10,18,19), (63728127,16,24,25), and native-five (7,5,7,8).
The fixed-width (31,5,6,6) case is also retained. Every source is cleared
from the rational minimizing beta, without replacing S/16^h by one.
The long-source h16 update has positive net cost, so automatic
nonincrease remains false. The full source-aware comparison is open.

## What the primitive source bound loses

The complete all-minor formulas are compared independently with the
orthogonal projection minimum. Here nu is the saturated source-image
generator, E is the true minimum, R its image-only upper certificate,
and Q the exact lost mean-square quotient from L12959.

| m,h,K | nu/16^h | E | R | Q |
| --- | ---: | ---: | ---: | ---: |
| 31,5,6 | 2 | 0.23433 | 89425.66 | 381616.84 |
| 31,5,7 | 2 | 0.024291 | 638.03 | 26265.57 |
| 31,6,7 | 1 | 0.026181 | 1395290.35 | 53293266.87 |
| 27,5,8 | 1 | 0.032278 | 167214.38 | 5180468.30 |
| 63728127,5,8 | 1 | 6.14e-15 | 1.27e12 | 2.07e26 |
| 63728127,6,10 | 1 | 9.77e-15 | 1.77e20 | 1.81e34 |

The m1,h1 and m=-5,h3 controls have zero source image and are reported
infeasible. The all-odd h2 bank has rank one, so the rank-h minor
formula is explicitly inapplicable. Negative m=-17 and native-five m7
are evaluated in their separate domains.

The genuine finite lifts m+t16^(h+K), t=0,1,2 preserve the whole word
and every endpoint difference delta lambda_(4j). They verify the exact
quadratic dependence of the reserve on the formal source parameter.
For m31,h5,K6, nu/16^h remains 2 and R is unchanged while E falls from
about 0.23433 to 8.28e-25 and 2.07e-25. At m31,h6,K7 the image
quotients are 1,511,1 despite the same smooth quadratic reserve law.
This is a diagnostic family, not a sequence of source resets.

The fully live m41727 sign counterexample and its complete K2-to-K3
repair are proved and checked in
[[theory/spine_potential/paid_excursion/L12962_automatic_negative_fitted_source/_index|L12962's refutation]].
It makes the loss from dropping Q particularly explicit. None of these
finite examples decides an eventual upper bound for a chosen native
width schedule with a source-dependent constant.
