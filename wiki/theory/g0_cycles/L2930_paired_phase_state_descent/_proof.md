---
name: theory/g0_cycles/L2930_paired_phase_state_descent/_proof
desc: "Exact affine edge identities, cyclic phase cancellation, ordinary reconstruction and the complete fixed-phase comparison."
tags: []
sources: []
created: 2026-10-27T13:03:44Z
updated: 2026-10-27T13:03:44Z
---

# theory/g0_cycles/L2930_paired_phase_state_descent/_proof

***

## The actual source coordinate

At each R_s boundary the preceding source word ends in two exponents two.
For ordinary odd x this implies x=1 modulo 18: the last two rows give
16x=9y+7, so x=1 modulo nine and x is odd. Put w=(x-1)/18.
A nontrivial positive source has w>=2. Indeed w=0 is the fixed point one,
and w=1 would contain 19, whose odd orbit is
19,29,11,17,13,5,1. Thus neither can lie on a nontrivial cycle.
Direct substitution in the source word gives

    2^(s+4) w' = 3^(s+2) w + d_s,
    d_0=0, d_1=1, d_2=5.                         (1)

The coordinate is from one ordinary source at all boundaries. Clearing a
rational cycle instead changes the forcing in (1); it is not this input.

## Literal state transitions

At state u=(h,j,b) define Z_u(w)=p_u*w+b with p_u=29*2^h*3^j.
For an edge from u to u' the stated k,a give

    3^k*p_u/2^a = p_(u')*3^(s+2)/2^(s+4).

The equation for rho(v) is exactly the equality of constant terms in

    F_v Z_u = Z_(u') F_(R_s)                     (2)

when F_(R_s) is written in coordinate w as (1). Here F_v(z) is the
literal odd-branch composition (3^k*z+rho(v))/2^a. Thus (2) is an
identity of affine functions, not merely a congruence or a chosen endpoint.
Every output exponent is positive by the graph's definition.

On a closed walk the j changes telescope, as do the h changes. The target
therefore has the source's presented totals K and A. Its final boundary
is its first boundary by (2). Since w>=2 and 2p_u+b>0, every target
boundary is positive. Each positive literal branch preserves positivity,
so the intermediate values are positive as well.

Every boundary lies in Z[1/6], by ordinary source integrality and the form
of p_u,b. The closed target at every rotation also has denominator dividing
Delta=2^A-3^K, which is positive and coprime to six. Intersection of these
denominator conditions makes every boundary an integer. Forward dyadic
transport and the same odd rotated denominator make every intermediate
value an integer. The rotated numerator rho and Delta are odd, so these
values are odd. Consequently every prescribed exponent is its exact
valuation in 3z+1. This proves ordinary literal reconstruction.

## The strict rank

If there are n source macros, every source has exactly 2n exponents above
one and A-K=2n. For any positive target word with those totals,

    number of exponents above one
      = 2n - sum_(e in target) max(e-2,0).        (3)

An output exponent at least three makes (3) strictly smaller. The target
is nontrivial: an ordinary cycle through one has only exponent two, which
is incompatible with that output exponent. If the target presentation is
primitive, the second coordinate of (A-K,m) decreases. If it repeats a
primitive target d>=2 times, its first coordinate is (A-K)/d<A-K.
Thus both cases strictly lower the same rank.

## A small explicit part of the graph

The following states have j=0 and are displayed by (h,b):

    A=(0,-2), B=(-1,-1), C=(1,-1),
    D=(1,-3), E=(3,-15), F=(3,-19).

All have positive Z_u(w) for w>=2. Their edges are:

| from | source s | to | output word |
| --- | ---: | --- | --- |
| A | 1 | A | (1,1,3) |
| A | 2 | A | (3,1,1,1) |
| A | 1 | B | (1,1,4) |
| A | 2 | B | (3,1,1,2) |
| B | 0 | C | (1,1) |
| C | 2 | D | (3,1,1,1) |
| D | 1 | E | (1,1,1) |
| E | 1 | F | (2,1,2) |
| F | 1 | A | (5,2,1) |

These are closed generators labeled 1,2,102111,202111. Counting their
outputs gives block losses 1,1,6,5. All six states are mutually reachable,
so belong to C. Arbitrary concatenations of these generators remain
literal by (2); the assertion is uniform in their number and order.
At A the affine map in the original coordinate is

    H(x)=(29x-65)/18.

In particular the first two edges alone give an ordinary choice without a seven-normalizer condition
on every mixture of (1,2,2) and (1,1,2,2). The larger cycles allow
bare (2,2) source blocks by changing the target's phase at intermediate cuts.

## Why one fixed phase does not cover the three source letters

Consider any affine H(x)=lambda*x+mu with coefficients in Z[1/6] which
maps each R_0,R_1,R_2 to a positive exponent word with that macro's own
unchanged length and total. The three possible R_0 targets have fixed
points 5/7,1,11/7. Since H(1) lies in Z[1/6], it must equal one, so
mu=1-lambda. The six R_1 numerators are

    19,23,29,31,37,49.

Its source numerator and conductor are 23 and 5, so its target numerator
is 5+18lambda. The ten R_2 numerators are

    65,73,85,89,101,103,119,125,143,179.

Its target numerator is -17+90lambda. Comparing these complete lists
leaves exactly

    (lambda,mu)=(1,0), (4/3,-1/3), (16/9,-7/9).

They are identity, moving the final exponent two to the front, and moving
the final pair of twos to the front. Each target still has two blocks per
macro. Thus this complete fixed-phase family has no strict block descent.
It does not obstruct the phase-changing identities (2).

## Coverage and controls

The finite graph is constructed by all the stated compositions, followed
by exact reachability in both directions from A. The evidence recomputes
its 182 vertices and 681 edges, and checks every affine identity directly
in the original x coordinate. This finite closure defines a source language;
it is not an enumeration argument covering all cycle words.

The mixed rational (58,92) witness verifies a full-denominator descent
outside the uncancelled-seven fold. The earlier binary-supplier rational
counterexample has no qualifying closed path in this graph, including after the allowed
odd-count phase changes. It supplies an exact limit of this finite dictionary,
not a counterexample on ordinary unit sources.

The signed 3x-1 and multiplier-five control cycles have neither the required
source grammar nor the unit identity (1) as stated. The multiplier-five
substitution fails the displayed H identity directly. Negative 3x+1 cycles
fail positivity. The fixed cycle one fails w>=2. The evidence reconstructs
these controls in their native maps. No known control cycle is excluded.
