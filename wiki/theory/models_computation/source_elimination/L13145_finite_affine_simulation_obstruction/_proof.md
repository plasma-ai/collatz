---
name: theory/models_computation/source_elimination/L13145_finite_affine_simulation_obstruction/_proof
title: "Finite exact affine simulation obstruction \u2014 proof"
desc: "An infinite right-E path prevents closure of fixed affine modes with nonzero odd-denominator intercept."
tags: []
sources: []
created: "2026-10-30T14:04:58Z"
updated: "2026-10-30T14:04:58Z"
---

# Finite exact affine simulation obstruction — proof

***

**Verification record.** Complete author argument with exact ordinary calculations. No external theorem or independent verification is used. Finite panels are not promoted to unrestricted conclusions.

A mode has fixed rational coefficients x=a*y+b, a>0. Its guarded domain consists of positive ordinary pairs, and response closure means exact affine identities after every right E. Suppose the initial mode has b!=0 whose reduced denominator is odd. No
finite, closed collection of the fixed exact affine modes can answer
all right continuations while staying in that class. This assertion has
no terminal discharge or external payer certificate as an unstated escape.

Follow right E forever, which is always a native positive continuation.
If a left response L has affine form alpha*z+beta, the updated mode is

    a' = alpha*a/2,   b' = L(b).

The rational intercept remains nonzero with odd reduced denominator. For
E this is immediate. For O, write b=m/d in lowest terms with odd d;
O(b)=(2m-d)/(3d), whose numerator is odd and therefore nonzero. The same
argument applies repeatedly to each finite left response.

In a finite mode set, some mode repeats along the infinite right-E path.
Let h>=1 be the number of right E steps between repeats, and let the
concatenated left response have length ell and o odd letters. Its slope
is 2^ell/3^o. Equality of the repeated nonzero coefficient a forces

    2^(ell-h)=3^o.

Unique factorization gives o=0 and ell=h. Hence the concatenated response
is all E, so the repeated intercept must satisfy b=2^h*b, impossible for
b!=0. This proves the restricted obstruction.

This is a statement about fixed symbolic identities. For
one literal pair, inventing a=x/y,b=0 escapes that symbolic hypothesis;
it does not give useful guarded transitions. Inequality modes, infinitely
many parameterized modes, set-valued/nonlinear relations and actual
numerical equalities are not excluded. If a right-E path ends by proving
a left endpoint below n, that endpoint is already a payer and must be
constructed, not assumed for free. The proposition also applies to the
odd-denominator intercepts of inverse (2z+1)/3 and (2z-1)/5, so it does
not purport to separate the Collatz conjecture from its controls.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/native_frontiers/continuation_simulations/attempts|The actual-source first tests and broader repairs are retained with their scopes]].
