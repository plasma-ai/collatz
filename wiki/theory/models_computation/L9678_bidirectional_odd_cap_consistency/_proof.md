---
name: theory/models_computation/L9678_bidirectional_odd_cap_consistency/_proof
desc: "Bidirectional odd-cap propagation is an exact finite decision procedure; forward-only caps have positive false fixed points."
tags: []
sources: []
created: 2026-10-29T07:08:00Z
updated: 2026-10-29T07:08:00Z
---

# theory/models_computation/L9678_bidirectional_odd_cap_consistency/_proof

***

This is the author-recorded proof of [[theory/models_computation/L9678_bidirectional_odd_cap_consistency/_index|L9678]].

## The two monotone rules

For a real number t let floor_odd(t) denote the largest odd integer at
most t. On each cyclic edge use both updates

    H_(i+1) <- min(H_(i+1), floor_odd((pH_i+c)/2^e_i)),
    H_i <- min(H_i, floor_odd((2^e_i H_(i+1)-c)/p)).

Perform complete sweeps of all edges in both directions until a sweep
changes nothing, or stop immediately when some cap is nonpositive.
If an actual positive odd solution lies below all current caps, the
source equation and monotonicity in either endpoint show that each update
still lies above its corresponding solution coordinate. Thus solutions
are never removed.

Every strict update lowers an odd cap by at least two. While the caps
remain positive their sum is bounded below by K and above by its finite
initial value. There can be only finitely many strict updates, after
which a complete unchanged sweep establishes stability. A nonpositive
cap leaves no positive solution below it.

At a positive stable vector the two inequalities give

    2^e_i H_(i+1) <= pH_i+c,
    pH_i+c <= 2^e_i H_(i+1).

Hence every edge is an equality and the stable vector is an ordinary
source. Conversely such a source is a fixed vector and survives whenever
it lies below the initial caps. The source is unique for a fixed word:
the full return has multiplier p^K/2^A, which is not one because p^K
is odd and 2^A is even. This also proves that termination at a positive
vector is equivalent to existence under the initial caps.

## A forward-only false fixed point

For (1,1,1,1,4), D=2^8-3^5=13 and the positive rational source minimum
is 211/13. Repeated rounded full returns from 63 settle at the path

    7 -> 11 -> 17 -> 25 -> 37 -> 7.

For this vector, 2^e_i H_(i+1)-3H_i-1 equals (0,0,-2,-2,0).
Every forward-only rounded update is an equality, despite two nonzero
source-equation defects. A positive fixed point of the forward upper-bound
operator therefore does not certify the actual itinerary.

The two-way check removes this word and both calibration words (1,2,2)
and (1,1,3), and retains all thirty native/repeated controls at their
exact source values. On a large word a faster test of a proposed stable
coordinate is simply D H_0=N_0. Iterating huge caps does not replace the
need to exclude that exact ordinary-source branch. This decision procedure
is valid for both control maps and makes no 3x+1 cycle exclusion claim.
