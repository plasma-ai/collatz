---
name: theory/models_computation/L9675_expanding_repeat_literal_residual/_proof
desc: "A repeated actual expanding block has a positive translated-height residual and an explicit four-coordinate integer compiler."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9675_expanding_repeat_literal_residual/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9675_expanding_repeat_literal_residual/_index|L9675]].

## Repeated translated heights

An actual block has C=sum_(j=0)^(h-1)3^(h-1-j)2^E_j, a positive odd
integer. Its affine map F(x)=(Px+C)/Q satisfies

    (P-Q)F(x)+C = (P/Q)((P-Q)x+C).

Iterating over the r repetitions of this very same word gives

    (P-Q)x_(i+rh)+C = (P^r/Q^r)Y.

Because P and Q are coprime, the stated alpha and beta are integers with
alpha P^r+beta Q^r=1. Multiplying the translated endpoint identity by
alpha and adding beta Y proves that the displayed literal vector has
image Y/Q^r. The source indices are cyclic, so the window may cross a
period boundary; coincident coordinates are aggregated.

## Parity, cost and strict positivity

Both P-Q and C are odd. The coefficient sum modulo two is
(P-Q+C)(alpha+beta)=0. The two endpoint coordinates together with the
two coordinates of u give support at most four. The triangle inequality
gives the stated mass; aggregation can only lower it. The largest
coefficient is at most the mass. Centering gives |alpha|<=Q^r/2 and
the explicit formula supplies beta, so every cost is finite and determined.

If P>Q and x_i>0 then Y>0 independently of any denominator or collision
assumption. Therefore Y<2Q^r supplies 0<v.x<2. On an ordinary source the
same v.x is a positive even integer, hence at least two, yielding the
necessary height lower bound. A contracting block can have Y=0 and does
not have this strictness guarantee.

## Literal complete-source examples and limitations

In the 306-letter coupled fixture, the block (1,2) repeats five times at
index 18. The literal compiler gives

    -13654 x_18 +7577 x_28 +91155 x_0 -60770 x_1,

with mass 173156, height 91155 and support four. Its value is about
0.305602755106, with strictness checked against the original D.
On the unchanged 190537-letter source, (1,1,2,2) repeats five times
at index 2. The literal vector is

    76689249431 x_2 +2983615617 x_22 -57585338104 x_3,

of mass 137258203152, height 76689249431 and support three. Its exact
value is in (0,2); approximately it is 1.823898900543. These costs are
not asserted optimal.

The native multiplier version replaces P by p^h and uses the signed
block offset and actual unit. For negative offset, Y may be zero at a
positive expanding fixed point. For 5x+1 the positive Y implication still
holds, but native cycles do not satisfy the strict cylinder. All thirty
native/repeated controls retain the complete zero fibre and even-integer
nonzero images. The complete rational counterexample in
[[theory/models_computation/L9676_record_repeat_coverage_counterexample/_index|L9676 shows the failure of universal record/repetition coverage]],
not a failure of this conditional compiler.
