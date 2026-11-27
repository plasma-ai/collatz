---
name: theory/g1_tower/L10784_repunit_square_lift_height/_proof
desc: |
  Every positive whole-square repunit lift has a cubic coefficient lower bound, excluding the large-depth size window.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L10784_repunit_square_lift_height/_proof

***

**Dependency roles.** [[theory/g1_tower/L10778_repunit_clock_selection/_index|L10778 supplies the eventual coefficient size cap at the new exponent]].

Work on the native side. Let x=2^e, epsilon=(-1)^(e+1),
F=2v*x^2-x+epsilon and v>=1. At the doubled exponent the target is

    F_new=2w*x^4-x^2-1,       w>=1.

Demand F^2 divides F_new and write F_new=G F^2. Positivity forces
the integer G to be positive. Since F is odd, the condition is exactly

    G=-(x^2+1)F^(-2) modulo 2x^4.                         (P0)

In contrast to a direct polynomial norm power, this construction guarantees at least twice the old
three-adic precision, without requiring a Lucas middle coefficient to
be a unit. Its size, however, fails uniformly.

## Coefficient lower bound

For every x=2^e>=64 and every v>=1, every such positive lift satisfies

    w >= x^3/2304.                                        (P1)

Expanding the inverse in (P0) modulo x^4 gives

    G=g modulo x^4,
    g=-1-2epsilon*x-(4-4v*epsilon)x^2
        -(6epsilon-12v)x^3.                               (P2)

In particular G=-1 modulo x, so G>=x-1>=x/2.
If 24v>=x, this gives v^2 G>=x^3/1152.
If 24v<x, then x^3<=g<x^4. To check the latter directly:

* For epsilon=1,
  g=(12v-6)x^3+(4v-4)x^2-2x-1. Its lower bound at v=1 is
  6x^3-2x-1>=x^3; its upper bound is less than x^4/2+x^3/6<x^4.
* For epsilon=-1,
  g=(12v+6)x^3-(4v+4)x^2+2x-1. It increases with v, and its
  value at v=1 is 18x^3-8x^2+2x-1>=x^3. Its upper bound is
  less than x^4/2+6x^3+2x<x^4 for x>=64.

Thus in the second case every positive G in the residue class is at
least x^3, and again v^2G>=x^3/1152. Finally F>=v x^2, so

    w=(G F^2+x^2+1)/(2x^4) >= v^2G/2 >= x^3/2304.

An admitted new repunit candidate at d'>=max(256,2h') would instead
have, by the held size bound at exponent e'=2e,

    w < 1081*x^2*(8e)^14.

For every integer e>=256 this contradicts (P1). The exact anchor is
2^256>2304*1081*(8*256)^14; the tail follows because
2e^14>(e+1)^14 at 256 and the ratio increases thereafter.

**Scope.** No positive whole-square lift
of this form with e>=256 can land in the large-depth native repunit
size window. The argument allows arbitrary old v, not only a finite
support or a fixed complexity. It does not exclude preserving only
the three-primary part of F^2, or changing the exponent by another
rule. The coprime part of F was retained in (P0), and removing it
changes the congruence on G.
