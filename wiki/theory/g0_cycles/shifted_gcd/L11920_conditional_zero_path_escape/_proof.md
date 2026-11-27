---
name: theory/g0_cycles/shifted_gcd/L11920_conditional_zero_path_escape/_proof
title: "Proof: A conditional same-radius escape criterion"
desc: "Exact step and packing constants turn a stated radius-linear escape bound into exclusion in the explicitly qualified period and minimum-height range."
tags: []
sources: []
created: 2026-10-29T15:40:00Z
updated: 2026-10-29T15:40:00Z
---

# Proof: A conditional same-radius escape criterion

***

Use the [claim page](_index.md) notation. Only complete ordinary integer
source congruences from
[[theory/g0_cycles/shifted_gcd/L11906_adjacent_source_coordinates/_index|L11906]]
are used; the period and minimum-height bounds remain explicit hypotheses.

## Whole-cycle packing

Put c=4218/5. The exact integer inequality 3^1330>2^2108 gives

    Q_min(j)=2*(ab)^(j+1)>2^(c*(j+1)+1).

Two distinct ordinary phases with the same full context differ by a nonzero
integer multiple of its modulus. Thus any half-open interval of length at
most Q_min(j) contains at most as many phases as occurring length-(2j+1)
contexts. Take j=floor(h_max/c). The whole cycle is below Q_min(j), so

    m<=2^(2j+1)<=2^(2*h_max/c+1),
    h_max>=(c/2)*(x-1).                            (3)

The primitive period is essential for distinct phases. Dividing the height
axis into bands is not needed for this bound.

## Exact step bounds and a long low excursion

Every A input has Z>=b, and every B input has Z>=2b. Exact comparisons

    a+K<b,  3^1330>2^2108,
    (3a+K)^200<(2b)^200*2^37

show that an A step decreases logarithmic height by less than 2/5 and a
B step increases it by less than 37/200. No approximation of the additive
term by 2^-6000 is used. The sum of the reciprocal speed bounds is

    g=5/2+200/37=585/74,  g*c=6669.                (4)

Let h_min<H<=h_max. From a minimum, follow the two cyclic arcs to their
first threshold crossings at height at least H. In the forward direction
each upward step is at most 37/200; in the reverse direction each upward
step is at most 2/5. The two arcs therefore contain at least
g*(H-h_min)-3 consecutive phases below H, with the harmless subtraction
covering strict endpoints and integer rounding. These phases lie in a proper
arc of the primitive cycle and are pairwise distinct.

Set k=floor((h_max-1)/c) and H=c*k+1. By (1) and (3), k>=1 and H>h_min.
All phases below H are below Q_min(k-1), hence are actual original-K zero
sources at radius j=k-1. The same positive integer supplies their complete
contexts. The run length is at least

    6669*k-g*h_min+g-3.                            (5)

## Comparison with the proposed escape bound

Equation (3) gives k>=x/2-3/2-1/c. Subtract (2) from (5), and apply (1).
The remaining margin is greater than

    669*(x/2-3/2-1/c)-g*(353+15*x)+g-3-600000.

Its slope in x is 7989/37>0. At x=3125 it is exactly
49882508/703>0. Thus the forced run exceeds (2), a contradiction.

## Scope

The constants refer to original Z, not reduced z. A minimum bound on Z
becomes a bound on z shifted by log2(5). The proof is conditional on (1)
and (2), and supplies neither one. If the escape hypothesis also covered
walks that repeat a source, any finite bound would already exclude a cycle
by repeating its all-zero period-radius itinerary. The quantitative argument
here uses only the weaker bound on paths with distinct sources. Generic nested-context identities,
finite zero-edge exclusions and changed-offset controls do not establish
(2). Native 3x-1 and 5x+1 cycles satisfy different step bounds and are
not excluded by this result.
