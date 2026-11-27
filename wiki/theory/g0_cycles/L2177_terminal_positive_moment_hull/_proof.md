---
name: theory/g0_cycles/L2177_terminal_positive_moment_hull/_proof
desc: >-
  Complete author-recorded proof, with exact hypotheses, controls and limitations.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2177_terminal_positive_moment_hull/_proof

***

## The terminal hull

The four rows give 85->151->125->211->85 under 3x+47.
The source moment polygon is the triangle in the statement. Its
horizontal sections at powers of two are exactly

    f=1: [85,125],
    f=2: [127,461/3],
    f=3: {211}.

No other f>=1 occurs. The sections are disjoint, so each admissible
value has a unique real successor. A trajectory visiting 211 is
forced around 211->85->151->125->211. For a periodic trajectory
avoiding it remove that section and prune by forward support.

| Round | Exponent-one values | Exponent-two values |
| --- | --- | --- |
| 0 | [85,125] | [127,461/3] |
| 1 | [85,781/9] | [127,151] union {461/3} |
| 2 | {85,781/9} | {461/3} |
| 3 | {781/9} | empty |
| 4 | empty | empty |

Each row intersects the preceding domains with the inverse image
of their union under z->(3z+47)/2^f. These exact rational interval
operations certify every real period at once. They are not a
bound on the length of a candidate word.

## Signed repair

In source order (85,151,125,211), use the four weight rows

    ( 5/9,  2/3, 0, -2/9),
    (-2/3,    2, 0, -1/3),
    ( 2/9,  2/3, 0,  1/9),
    ( 8/9, -1/3, 0,  4/9).

They have mass one, value moments (101,175,143,119) and multiplier
moments (2,4,4,4). The target satisfies every literal row. Let F
send u_i to 2^(e_i)u_(i+1), and define
d_t=w_(t+1)-2^(-f_t)F w_t. Its mass and value both vanish, by the
moment and target equations. Multiplication by nine gives signed
integer populations of mass nine. All target means lie in (85,211).

## Scope

Dividing every source and target value and the forcing by 47 gives
the corresponding literal-unit rational example. Its source is
not an ordinary integer cycle. Thus arbitrary nonnegative real
weights, corrections, new periods and new denominators cannot
provide a second trajectory for every positive rational source.
The claim does not refute a supplier using ordinary integers and
literal +1. The signed repair is an actual escape from this hull,
but supplies no uniform recurrent component for integer unit cycles.

## Finite evidence

The local entry point recomputes the exact interval deletion and
checks every signed weight, moment and correction from the retained
rational matrix. The all-period conclusion uses the complete
sections and the preceding inverse-image argument, not a word census.
