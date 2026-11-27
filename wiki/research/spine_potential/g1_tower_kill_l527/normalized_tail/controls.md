---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/controls
desc: |
  Exact cyclic controls, the one-integer restriction, and the scope of weighted, projected, and restarted tests.
tags: []
sources: []
created: 2026-10-26T08:39:05Z
updated: 2026-10-26T08:39:05Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/controls

***

## One integer and the dyadic bank

The reset recurrence fixes a single formal dyadic bank rho. Each finite
prefix determines only a residue class of possible integer banks. In
L3162, exact evaluation at rho is used to exclude a polynomial root;
only the additional hypothesis that one positive integer realizes the
entire tape allows the bound 2^V<=M||P||_1. The initial seeds 2^h-1
approach -1 dyadically; no positive integer is produced by that limit.
The real sums used in L3163 only bound real coefficient sizes.

## Cyclic controls

For multiplier a and offset eta, put y=(a-2)x+eta. On odd states
its shortcut evolution is y -> ay/2, and on even states it is
(y+eta)/2. Writing y=2^d m at run starts gives

    2^(g+d')m'=a^d m+eta(2^g-1).

The recurrence and convex-tail valuation calculation therefore survive
at the formal level for both signs and for multiplier 5. The checked
constant-bank cycles are (a,eta,d,g)=(3,1,1,1), (3,-1,2,1), and
(5,1,2,3), all with m=1. The 5x+1 state filter
2^d m congruent to 1 modulo 3 is retained. Quadratic sample indices
make their clocks strictly convex; all primitive forms retain the
integer ceiling and do not exclude these cycles. Without convexity,
the constant reset clock for 3x+1 makes the unsampled 2-by-2 determinant
zero. Thus the unique least-valuation argument has a genuine hypothesis.
The seed-seven identity Delta(s)=9(s-7)/4096 retains its actual root.

The special three-phase norm bounds use the exact multiplier 3,
the phase pattern d_j=1+ceil(j/3), and g=1. Changing the carry sign
negates the u_j and constant coefficient without changing their norms;
this provides no exclusion of a constant-depth 3x-1 cycle. Multiplier
5 changes the numeric constants and retains its separate state filter.

## Repairs tested at their full primitive cost

Adaptive convex sampling changes which resets enter L3162. The exact
valuation theorem remains valid, but no all-H1 primitive-height theorem
follows from choosing a sparse clock. The cofactor projection in L3162
computes the primitive integer kernel and then divides the full gcd of
the two projected coefficients; a short unprojected vector is insufficient.

Weighting each entry back to 3^S_j M+E_j retains degree at most n.
The finite test interpolates that determinant exactly, checks it at
points outside the interpolation nodes, divides its complete coefficient
gcd, and checks its exact evaluation at a compatible dyadic residue.
The 24 examples through n=12 on h=1, h=3, and an irregular increasing
tape do not supply a cofinal margin. No asymptotic failure is inferred.

At moving origins, L3162's full-prefix pullback is already primitive
under the stated g=1 and convex-clock hypotheses. For 24 restarts
at s=1,3,10,30 and n=2,3,4,6,8,10 it agrees with a direct globally
shifted determinant. This rules out a free prefix-content gain in that
family, not every possible benefit of a later sample window.
