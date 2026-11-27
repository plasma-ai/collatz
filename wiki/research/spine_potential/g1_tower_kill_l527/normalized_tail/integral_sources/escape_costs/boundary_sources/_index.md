---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources
desc: |
  The literal binary boundary gives an exact cumulative-source gauge;
  later tails repeat the same original condition and full costs remain.
tags: []
sources: []
created: 2026-10-27T16:30:00Z
updated: 2026-10-27T16:31:11Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/escape_costs/boundary_sources/evidence/_index|evidence/]]: Exact boundary-source kernels, integral gauges, complete coefficient
prices and same-bank cycle controls at finite degrees.

***

This tests a constraint of the literal binary word, beyond the
abstract evaluation congruence. It does not supply a cofinal
escaping pair or an arbitrary-H1 source bound.

## The exact boundary and its price

Write the reset series as

    Phi(Z)=sum_j 2^(G_j)(2^(g_j)-1) Z^(p_j),
    G_0=0, G_(j+1)=G_j+g_j, g_j>=1.

The binary blocks telescope: the sum of its first J nonzero
coefficients is 2^(G_J)-1. Thus Phi(1)=-1 in the dyadic sense
when there are infinitely many resets. No ordinary-real value at
one is asserted. This identity also holds in the cyclic controls.

For integral A,B of degree at most D, impose

    B Phi-A=O(Z^L),      (1-Z)^K divides A+B.             (1)

Only K=1 uses the universal boundary value. For K>1 the higher
zero jets are additional imposed equations, not identities for
Phi's derivatives. There is an exact integral correspondence

    C=(A+B)/(1-Z)^K,     Psi_K=(Phi+1)/(1-Z)^K,
    B Psi_K-C=O(Z^L),    deg C<=D-K, deg B<=D.            (2)

Its inverse is A=(1-Z)^K C-B. Division by (1-Z)^K is integral
on precisely the stipulated image; it is not an extra saturation.
For the weighted coefficient norm N_d(P)=sum_i |P_i|2^i3^(d-i),

    N_(D-K)(C)<=N_D(A+B)<=5^K N_(D-K)(C).                (3)

For one factor, the upper bound is the triangle inequality and
N_D((1-Z)C)>=3N_(D-1)(C)-2N_(D-1)(C). Iterate to obtain (3).
These bounds do not assert that every row pays the upper factor.
For K=1, (2) is the cumulative-source gauge in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/constructions|integral-source construction]].
It gives no additional dimension for free.

## Later tails do not provide independent boundary conditions

For any complete reset prefix,

    Phi_original=F_pre+2^e Z^k Phi_tail,
    F_pre(1)=2^e-1.

Pulling (A,B) back to the original bank gives
C_original=B F_pre+2^e Z^k A, so

    C_original(1)+B(1)=2^e(A(1)+B(1)).                   (4)

Every later tail's universal boundary constraint is therefore the
same condition on its original polynomial pair. Counting these
as independent original-bank equations is false. Formula (4)
does not make any assertion about higher tail jets.

## Fully paid first tests

The [evidence](evidence/_index.md) computes the full integer kernel
of (1) at L=2D-K and reduces the complete original coefficient
graph. The displayed pair margin is the smaller of precision minus
logarithmic price for two independent returned evaluated
rows, with each full evaluated gcd retained. It is a construction,
not a certified minimum.

| source | D | K=0 | K=1 | K=2 | K=D/4 |
| --- | --- | --- | --- | --- | --- |
| four-phase ramp | 32 | 18.014290 | 22.040041 | 16.274985 | -26.431675 |
| four-phase ramp | 48 | 14.707754 | 17.843356 | 12.758817 | -74.971945 |
| persistent irregular tape | 32 | 17.228498 | 19.692703 | 17.200607 | -12.608961 |
| persistent irregular tape | 48 | 10.212076 | 14.864660 | 9.984733 | -59.025649 |

The persistent tape is d_0=2,
d_j=2+j+(popcount(j) mod 2), g_j=1. Neither infinite tape is
assumed to have a positive integer realizer. Higher K can worsen
these finite constructions; this is not an asymptotic impossibility
theorem. K=1 gives a finite improvement here, but no cofinal bound
is established.

The actual seed-seven, seed-837799 and seed-27-prefix cases retain
their original banks. Positive 3x+1, 3x-1 and 5x+1 cycles retain
their exact roots. In particular high apparent margins from a
rank-one cyclic image are not counted as an escaping pair.
Every tested nonzero value obeys its exact integer height bound.

The remaining input is a uniform bound on the complete source
cost of an escaping row or pair, using a constraint beyond this
boundary identity and its equivalent cumulative gauge. Neither
the finite improvements nor repeated tailing provides that bound.
