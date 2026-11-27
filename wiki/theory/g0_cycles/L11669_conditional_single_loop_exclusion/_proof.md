---
name: theory/g0_cycles/L11669_conditional_single_loop_exclusion/_proof
desc: "An exact quotient, an exponential numerator bound and the explicitly conditional ordinary exclusion."
tags: []
sources:
- "G. Rhin, Approximants de Padé et mesures effectives d'irrationalité, Progress in Mathematics 71 (1987), Proposition p. 160, display (7)."
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11669_conditional_single_loop_exclusion/_proof

***

## Exact quotient

Use the word convention and single-loop specialization of
[[theory/g0_cycles/L11668_antiperiod_fold_coalescence/_index|L11668's primitive source construction]].
Put N=C(U)+2^(R+1), so x_0=N/H and q(UV)=H/gcd(H,N).
Composition using

    T_2^r(x)=1+(3/4)^r(x-1),
    T_1^r(x)=(3/2)^r(x+1)-1

and U(x)=x-2 gives

    N=601*2^(2u+v+w+20)
      +7*3^(w+8)*2^(2u+v+13)
      +3^(v+w+11)*2^(2u+9)
      -13*3^(u+v+w+11).

Subtracting 13H from 27N gives

    27N-13H=2^(2u+9)F,
    F=12899*2^(v+w+11)+112*3^(w+11)*2^v+3^(v+w+14).

Since H is coprime to 6, gcd(H,N)=gcd(H,F). Thus the whole source is
ordinary exactly when H|F. At native forcing d=q(UV),

    J=(27X_0-13d)/2^(2u+9)=dF/H

is a positive odd integer. For d=1 the quotient F/H must itself be a
positive integer, so H<=F. This is the use of unit forcing; integrality
at a larger forcing gives only H<=dF.

## Exclusion above the fixed threshold

Suppose H|F. Set Lambda=R log 2-t log 3>0. Since H=3^t(exp(Lambda)-1),

    Lambda < F/3^t
      =3^(-u)[(12899*2^11/3^14)(2/3)^(v+w)
               +(112/27)(2/3)^v+1]
      <=(51040585/3^14)3^(-u)<11*3^(-u).

Also R=t+u+14<=2t, and R/t>log_2(3)>3/2. Hence u>t/2-14 and

    Lambda < 11*3^14*3^(-t/2).

Under the stated logarithmic hypothesis,
Lambda>=R^(-13.3)>(2t)^(-14). Squaring the resulting positive inequality
gives the necessary condition

    3^t < 121*3^28*(2t)^28.

It fails for all integers t>=200. Indeed

    3^200 > 121*3^28*400^28,
    3*200^28 > 201^28,

and (1+1/t)^28 decreases with t, which proves the tail by induction.
Therefore q(UV)>1 in the stated range.

## Inputs for the all-parameter consequence

The exact external specialization is

    |R log 2-t log 3| >= R^(-13.3),  R>=t>=2.

It is the case (u_0,u_1,u_2)=(0,R,-t) of
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published Proposition, display (7) on p. 160]].
The original printed statement has height max(|u_1|,|u_2|)>=2 and no
unspecified threshold for exponent 13.3. The separate exponent 7.616
statement has such a threshold and is not used. The displayed
specialization was checked against the page image. The proof of the
published estimate is not reproduced or independently verified here.

The
[[research/g0_cycles/nonaffine_words/residue_lag_transport/supplier_limits|retained finite ordinary floor]]
checks that all odd starts below B=330750 reach 1. Thus any nontrivial
ordinary cycle satisfies 3^K<2^A<=(3+1/B)^K. Exact integer comparisons
exclude every K<=1635. This supplies K>=1636 independently of a
logarithmic-form theorem.

The present source is primitive and nonconstant with K=2t by L11668.
The logarithmic argument requires K<400, contradicting that finite
floor. This proves the all-parameter consequence under the two named
inputs, without a search over u,v,w.

## Scope, controls and verification

The positive-H and positive-unit hypotheses do not hold on the positive
3x-1 cycles or negative unit 3x+1 cycles. At changed positive forcing,
H<=dF replaces H<=F. The multiplier-three identities, in particular the
fixed point of T_2, are not identities for 5x+1. Thus the argument does
not exclude any of those control cycles unchanged.

For arbitrary ordered loop lists, the analogous numerator depends on
the whole list and the exponential bound above is false. The
[[research/g0_cycles/nonaffine_words/antiperiod_admission/mixed_loops|exact many-loop witnesses]]
retain this limitation. This is an author-recorded conditional proof;
the replay checks finite algebra and constants, not an infinite
enumeration or the published logarithmic theorem.
