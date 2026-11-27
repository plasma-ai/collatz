---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/checkpoint_pins
desc: Exact adjacent cofactor pins consume new binary digits; their joint real, binary and ternary derivative has no strict surplus.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/checkpoint_pins

***

## Checkpoint geometry and the full bridge

[[theory/g1_tower/L3921_pd_geometry_completed_mass/_index|L3921]]
proves the exact consecutive-pd law and completed-run mass.
For a selected maximal odd run, let c0 be its anchor, D its full
depth, r the index of its last pd point and E=D-r.
Let the complete word from its exit to the next selected anchor
have length g, q odds, p=g-q>=1 evens, and native carry c.
Let D' be the next anchor depth and m,m' the odd anchor cofactors.
Then

```text
2^A*m' = 3^B*m+c,      A=g+D',       B=D+q.          (1)
3D' = 5E+2g-eta,       eta in{0,1,2,3,4}.           (2)
```

The gap starts with an even letter, so c is positive odd.
If starting instead at the last pd point, its cofactor is 3^r*m
and its remaining odd exponent is E+q. Using D+q on that
already multiplied cofactor would count the r odds twice.

With alpha=log_2(3), (1) and (2) give

```text
log_2(m')-log_2(m)
 = alpha*r -(5/3-alpha)*(E+g)-alpha*p+eta/3
   +log_2(1+c/(3^B*m)).                             (3)
```

The final term is positive. It cannot be dropped, and any uniform
bound on a sum of these terms requires its own argument. These
identities do not supply a bound on original-source price.

## Forward pin propagation is false

The exact next depth requires m' odd. Thus

```text
m = a0 modulo 2^(A+1),
a0 = (2^A-c)*3^(-B) modulo 2^(A+1).
```

Writing m=a0+2^(A+1)k yields

```text
m' = b0+2*3^B*k,       b0=(3^B*a0+c)/2^A.            (4)
```

For every h>=1, as k ranges modulo 2^h, the image ranges over
every odd class modulo 2^(h+1). A fixed finite incoming pin
therefore determines no additional low binary digits of the next
core. Equivalently v2(Delta m')=v2(Delta m)-A.
The forward map expands the binary metric; its inverse contracts.
An inverse nested pin construction selects a 2-adic value, not
automatically one ordinary positive source.

The first ramp bridge has D=3,gap=0,D'=4:
A=5,B=3,c=1, a0=13 modulo 64 and m'=11+54k.
Both m=13 and m=77 have the same incoming pin.
They give m'=11 and 65, differing modulo 4.
The literal sources 103 and 615 both have word 111011110.

Requiring the next ramp depth 5 demands m'=15 modulo 128.
It chooses k=38 modulo 64, giving source 19559 and consecutive
cores 2445,2063,2611. This is a different original source from 103.
It tests the new pin guard and does not extend the old source.

For shallow-burst gaps 010, use depths 4,5,6. The first bridge has
A=8,B=5,c=7, a0=355 modulo 512 and m'=337+486k.
The next pin chooses k=248 modulo 512, giving source 2037295
and cores 127331,120865,172091. The same forward-pin failure holds.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|exact evidence]] verifies the
literal words and the full next-residue surjections for h=1,...,8.
Equation (4) proves them for arbitrary h.

## Keeping the ternary conductor repairs the state, not the supplier

Equation (1) also requires

```text
m' = c*2^(-A) modulo 3^B.
```

For the ramp this is 11 modulo 27; for the shallow-burst bridge
it is 94 modulo 243. These congruences can be combined with the
next binary pin by CRT, and the displayed finite cores satisfy both.
The coefficient c must not be replaced by zero. Compatibility still
does not identify a small representative at the occupied original.

For F(m)=(3^B*m+c)/2^A, its derivative has absolute values

```text
|F'|_infinity = 3^B/2^A,
|F'|_2 = 2^A,          |F'|_3 = 3^(-B),
|F'|_infinity*|F'|_2*|F'|_3 = 1.
```

Thus a proposed strict contraction from these three sizes alone is
false. Positivity or the inhomogeneous carry could conceivably
supply another estimate; the product identity excludes only the
claimed automatic surplus.

Common content gives no automatic repair either.
Since m is odd, (1) implies gcd(m,m')=gcd(m,c).
The one-zero ramp c=1 has coprime adjacent cofactors; in the
010 example their common factor can only divide 7.

**Open link.** A pointwise occupied-height bound or a fully guarded
paid inverse head is still needed. Finite simultaneous pins, their
2-adic inverse limit and a joint derivative identity do not provide
it. The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/cofactor_height|logarithmic comparison]] states
the additional small-height hypothesis under which a contradiction
is actually available.

## Formal schedules and the scope of other repairs

For the ramp D_j=j+3 with one-zero gaps, comparing the within-run
score to the next anchor gives last pd index
r_j=floor((2D_j-1)/5). For gap010 it gives
r_j=floor((2D_j+3)/5). In each case the residual depth is
asymptotic to3D_j/5 and the anchor depth/clock ratio tends to zero.
These are positional guard tests, not infinite ordinary realizers.

The fast pattern with one pd point per run, one-zero gaps and
3D_(j+1)=5D_j+2-eta_j has pd-count density tending to zero as
the depths grow geometrically. The positive pd-density bound in
L3921 already rules out an ordinary positive integer realizing
that pattern. It does not exclude the oscillatory pattern of L3922.

A radius-only power-series repair remains unproved: root tests must
use the nonzero even-letter coefficients, and missing coefficients
alone do not supply an analytic-continuation or strict capacity
input. No such theorem has been provided for this source series.
This is a missing input to that attempted repair, not a prohibition
on every analytic approach. The full source guard remains necessary.
