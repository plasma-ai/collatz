---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/two_loop_returns
desc: "A one-crossing return family with two free loop counts, and an exact ordinary-S exclusion without a coverage claim."
tags: []
sources: []
created: 2026-10-27T17:47:49Z
updated: 2026-10-27T19:48:21Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/two_loop_returns

***

[[theory/g0_cycles/L2693_two_loop_ordinary_closure/_index|L2693]] constructs
an explicit full-U return language with one sign crossing per half,
max H=3, and unbounded physical circuit count. It also excludes
ordinary closure for every word in that particular two-parameter
family. The result moves the ordinary-S test beyond finite source
examples; it does not cover the whole return language.

The physical halves have a fixed prefix, n copies of a common (1,2)
loop, a fixed middle, m copies of a common (1,3) loop and a fixed
suffix. The U states of the loops are

```text
(-3,-35) -> (-3,-49) -> (-3,-35),
(3,-5)   -> (3,-11)  -> (3,-5).
```

The first loop expands its centered physical coordinate by 9/8; the
second contracts its centered coordinate by 9/16. The fixed connectors
give the antiperiodic endpoints (h,U)=(3,1) and (-3,-1). The complete
signed path and physical words are given in the claim proof.

For t=23+2n+2m and a=40+3n+4m, the positive-conductor closures
are primitive positive rational unit sources, with entire integer U.
Their circuit count is 11+2n+2m. Choosing m large enough makes D
positive for every n, so a bounded sign-crossing count does not bound
that physical complexity. A return alphabet justified only by the
number of U crossings would miss these rational near-sources.

Eight explicit tests use n=0,1,2,4,8,16,32,64, with m chosen minimally
to make D positive. The last has (n,m)=(64,9), (t,a)=(169,268),
157 circuits and normalized physical minimum above nine. Each test
also has a positive odd ordinary paired local lift of its entire
half word. Those lifts fail the S seam. This separates ordinary local
inverse membership from an ordinary closed source.

## Exact gate and complete family exclusion

If the initial pair is (8Y+1,Y), composing the two loops and fixed
connectors gives

```text
D*(3720087*Y+5893447)
  =2^(3n+22)*(1568876376064*16^m-82004003505*9^m).
```

The physical denominator divides D and gcd(D,3720087)=1. Thus Y
is integral exactly when D divides the parenthesized positive integer
E_m. This is the joint S gate for the same full-U source, not a
separate-prime selection.

For n=0, D<E_m<2D excludes divisibility. For n>=1, divisibility
would imply

```text
0<a ln 2-t ln 3<3/8^n,  a<4n+29,  4m<n-11.
```

Rhin's published all-height bound excludes n>=40. The remaining
273-pair rectangle n=1,...,39 and m=0,...,6 has 227 positive
conductors, each with D>E_m. These exact tests, together with the
symbolic affine composition, exclude every nonnegative pair in the
family. The published logarithmic input is identified and qualified
in the claim proof; its source proof is not reverified.

## What this leaves open

There is no coverage theorem for arbitrary one-crossing connectors,
larger crossings or arbitrary interleavings of return loops. Their
elimination coefficients and denominator cancellation can differ.
Applying this fixed E_m to those words would discard precisely the
ordinary-S information the construction must retain.

The continuing question is whether the actual integer return grammar
admits a source-dependent elimination or separating inequality that
survives those changes. The fixed-family first test succeeds; its
generalization needs a controlled parameterization of the connectors
or another invariant of their affine maps. The ordinary-unit half-target
implication remains open. No claim of whole-pillar coverage, a keystone,
or an impossibility theorem for full-U constructions follows here.

The calculation uses the physical 3x+1 affine constants throughout.
Negating the forcing negates its rational closures, so these specific
positive near-sources do not become positive 3x-1 examples. This
observation concerns this family only. The shared sign/multiplier
controls still have absent even-even primitive antecedents and supply
no general sign separation.

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|The evidence owner]] retains all five path blocks, the eight ordinary
local seeds, the symbolic coefficients and the exact finite remainder
checker. It reconstructs these data from mathematical inputs without
discovery scripts or cached successful output.


The [ordered return envelopes](return_envelopes.md) extend this elimination
to arbitrary tails under explicit coefficient bounds, four prefixes and
additional expanding centers. The equations are recomputed for each changed
connector or center. The coverage gap is a uniform source-dependent bound
for arbitrary placements, not the already solved two-loop parameter family.
