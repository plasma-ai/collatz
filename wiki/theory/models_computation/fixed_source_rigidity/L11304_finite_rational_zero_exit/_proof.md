---
name: theory/models_computation/fixed_source_rigidity/L11304_finite_rational_zero_exit/_proof
title: "L11304: proof"
desc: "A finite positive odd-denominator path has a short zero row and substantial binary contact, then exits at the forced digit three."
tags: []
sources: []
created: "2026-10-29T16:00:00Z"
updated: 2026-10-29T16:12:35Z
---

# L11304: proof

***

Set D=50429095204865091494101063253 and use the word and initial state
in the statement. Evaluate the recurrence q y_(j+1)=p y_j+c e_j through
its27 digits using exact fractions. The retained checker independently
verifies positivity and odd denominators of all28 endpoints, every one
of the18 digit convolutions of f, and every one of its19 state values.
Equivalently the zero boundary is the unique root of the affine
functional Phi_f(y0); the checker derives its exact coefficient and
constant term from the word.

The next recurrence digit forced by f is3. The last retained state is

    y_27=915033844213085110337363950849/D,
    y_27=2045 modulo2048 in the odd-denominator localization.

Since p=139 modulo2048 and c=139 is odd, the next numerator p y_27+c e
is divisible by2048 exactly when e=3 modulo2048. Neither0 nor1 works;
the digit3 does. The binary odd-denominator path stops at this endpoint.
It therefore does not contradict an infinite small-integral-mass theorem.

The original physical chart gives

    N_*=-727137940331532038437097733029/D<0.

In particular the example does not refute an ordinary positive original
restriction. A separate positive native ordinary realization of the
same27 digits gives the complete original form

    (-7009644233476247717680047792167,
     -101072173706082953342756584891031),
    gcd=139,
    primitive pair=(-D,-727137940331532038437097733029).

At that different, explicitly computed ordinary original the value is
nonzero, of valuation304, with price above its floor. The identity is
Phi_f(y_int)=f(p/q)(y_int-y_*). Changing to a finite integer lift destroys
the zero and cannot identify the two sources.

The associated finite census enumerates binary length-2h prefixes with
nonsingular leading h-by-h Hankel matrix, fits the unique rational
order-h recurrence and retains binary continuations through3h. Where
f(p/q) is nonzero, it computes the unique affine zero boundary. For
h=1,...,10, at the three native ratios and3/2, it finds no positive
ordinary boundary in that nonzero-slope domain. For h=9 and10 it finds respectively5 and4
positive boundaries at least1, all at2187/2048. These counts concern
normal prefixes only; they prove no statement about all defective
recurrences or arbitrary orders. The full evidence reruns the census;
the reduced check verifies the explicit counterexample alone.
