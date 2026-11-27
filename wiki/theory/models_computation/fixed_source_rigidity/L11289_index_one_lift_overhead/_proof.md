---
name: theory/models_computation/fixed_source_rigidity/L11289_index_one_lift_overhead/_proof
title: "L11289: proof"
desc: "A single-impulse positive native family has index one and full primitive conductor, but its prescribed balanced polynomial lift costs an unbounded factor more."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# L11289: proof

***

Index one does not make every prescribed projected row cheap.
At p=9,q=8,c=1, set m=2d and prescribe
the word with its only 1 at index d. Its full contact lattice has basis

    (1,X^d), (X^d,0),

so kappa=-1 and the image has index one. Let t be the positive residue
solving p^(d+1)t=-1 mod q^d and let y_0=q^d t. This is an actual
positive m-step native path: after the impulse at step d its integer
state is (p^(d+1)t+1)/q, which supports all the remaining zero steps.
The least positive lift is exactly q^d t.

Consider the primitive affine image

    (alpha,eta)=(p,q^(2d)-p y_0).

It has odd slope, gcd one and value q^(2d), so it loses no conductor.
Its unique degree-d, precision-2d rational contact lift is already the
integral primitive pair

    A=x+z X^d, P=x X^d,
    x=q^d-p t !=0,  z=(1-p^d x)/q^d.

The defining congruence makes z integral and p^d x+q^d z=1. Its
polynomial price is at least p^(d+1)y_0, whereas its affine price is
at most q^(2d)+2p y_0. Therefore

    polynomial price / affine price
      >= p^(d+1)t/(q^d+2p t)
      >= p^(d+1)/(q^d+2p) -> infinity.               (J8)

Its source changes with d.
It refutes only the proposed index-to-lift inference for a prescribed
direction, not a same-source eventual upper bound or the existence of a
different cheaper useful row.
