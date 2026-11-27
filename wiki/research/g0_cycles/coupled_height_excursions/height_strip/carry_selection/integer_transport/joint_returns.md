---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/joint_returns
desc: "Ordinary height-three excursions and return cylinders preserve the full U seam while their global ordinary S closure remains open."
tags: []
sources: []
created: 2026-10-27T12:20:09Z
updated: 2026-10-27T12:20:09Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/joint_returns

***

[[theory/g0_cycles/L2683_ordinary_unit_crossing_height/_index|L2683 forces a primitive unit crossing to have H>=3]].
At H=3 it has the oriented form (h,U)=(3,1), with alpha=2 and next U=-1.
The paths between such crossings are not confined to small U.

For a necessary signed state (h,u), set ell=max(-h,0), r=max(h,0) and
z=3u+2^ell-2^r. An edge to (h',u') requires

```text
2^alpha*u'=z,
alpha+ell'-ell>=1, alpha+r'-r>=1,
u' odd if h'!=0, and u' nonzero even if h'=0.
```

At h'!=0, alpha=v_2(z). At h'=0 smaller divisions must remain available.
A bounded exploration of this graph is not a finite closure theorem. The
retained witnesses instead intersect both actual dyadic cylinders and
replay ordinary physical paths from (8Y+1,Y). At Y=1583,54831,12834351
they reach absolute U above 32,128,1024 while max H=3. The final witness
reaches U=-1235. Every prescribed physical valuation is retained.

## Return words beyond two macros

The following ordinary return has length 13:

```text
e=(2,1,2,1,1,1,1,1,2,1,3,2,9),
f=(1,1,1,2,2,1,1,1,2,1,3,2,3),
C(Y)=(3^13*Y+709187)/2^24.
```

It sends Y=9358895 to C(Y)=889367, with joint states

```text
(3,1),(2,-1),(2,-3),(1,-3),(2,-5),(3,-9),(3,-17),
(3,-29),(3,-47),(3,-37),(3,-59),(3,-23),(3,-19),(-3,-1).
```

Both physical paths are positive ordinary unit paths, and the terminal pair
is (C(Y),8C(Y)+1). Thus the U seam reverses with unchanged magnitude. But
S_0=16Y+1 differs from S_13=16C(Y)+1: the paths are not a closed source.
This is not a counterexample to a boundary inequality retaining S closure.

The [reset macros A and B](reset_compensation.md) have lengths 12 and 10,
so this length-13 return cannot be their concatenation. Coverage by that
alphabet is false for ordinary local return paths with the prescribed U
seam. Coverage restricted to a hypothetical closed ordinary source is still
unknown. The distinction is essential.

Two other retained returns have lengths 20 and 22 and reach maximum
absolute U of 543 and 1235. Appending respectively A^2*B^6, A^2*B^6 and
A^2*B^14 to the three returns, with the boundary orientation exchanged at
every macro, gives primitive positive rational closed unit sources:

| Half totals (t,a) | max H | max abs(U) | Physical minimum | S membership |
|---|---:|---:|---|---|
| (97,154) | 3 | 59 | above 9 | nonordinary |
| (104,165) | 3 | 543 | above 9 | nonordinary |
| (186,295) | 3 | 1235 | above 9 | nonordinary |

Every U phase is an integer. Exact source words and ordinary local seeds
are retained in `evidence/assets/joint_selection.json`; the checker
reconstructs the rational closure rather than trusting a stored assertion.
These strengthen U-only controls, not the full ordinary-source premise.

For a return T(Y)=(3^n*Y+c)/2^a, closed ordinary compatibility requires
(2^a-3^n)Y=c at an allowed positive odd integer Y, with all physical
phases in the same cylinder. The displayed controls have noninteger fixed
points. Excluding integral fixed points for all legal return words, or using
their joint structure to select a target, remains open. Larger crossings
are also outside a height-three classification.

## The exceptional center class is ordinary locally

The two macro centers are

```text
W=(6487Y-70025)/288, Z=(400369Y+607537)/288,
6487Z-400369W=K=111031013=103*1077971.
```

Their exact equations are

```text
A: Z'=3^12*Z/2^17, W'=(3^12*W+K)/2^17,
B: W'=3^10*W/2^16, Z'=(3^10*Z+K)/2^16.
```

Modulo 103 the A,B multiplier residues are 60,82 and both have quadratic
character +1. Modulo 1077971 they are 362834,559728 with characters -1,+1.
Consequently a closed word with an odd number of A letters forces both
centers to vanish modulo the latter prime, unless the nonzero-character
argument already contradicts it. Vanishing is not itself a contradiction.

An ordinary positive BA path in that exceptional class is

```text
9895346734758011994143
 -> 8915868062450040439487
 -> 36150038444339843301407.
```

Both centers at all three values are positive integers divisible by 1077971.
The evidence replays all physical steps, as well as a corresponding example
for prime 103. Dividing out a common prime changes K; it does not reproduce
the same character obstruction automatically. No infinite descent is held.

## What the inverse cylinder does establish

[[theory/g0_cycles/L2684_bounded_joint_path_rigidity/_index|L2684 gives the exact simultaneous joint-path lattice]].
Without a size bound a rational reference with ordinary U admits arbitrary
finite forward and inverse ordinary lifts. Their starts grow with the
window and their S seam has an explicit nonzero defect. On a source-sized
window through one half-period in each direction, unit rigidity forces the
original reference instead. Thus ordinary local compatibility cannot be
silently upgraded to one closed orbit, and a bounded correction preserving
both height words cannot produce a new target.

The remaining construction may change target heights and transport the
resulting signed reset carries. The [endpoint construction](endpoint_selection.md)
retains those possibilities. The joint-return representation is a tested
alternative for studying its source input, with global integer closure
and general source coverage both still open.
