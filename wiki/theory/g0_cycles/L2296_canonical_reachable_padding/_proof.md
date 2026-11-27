---
name: theory/g0_cycles/L2296_canonical_reachable_padding/_proof
desc: "The closed-cycle lookahead trap is reachable from a canonical seed by short additions that visit no strict certificate."
tags: []
sources: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2296_canonical_reachable_padding/_proof

***

This proves [[theory/g0_cycles/L2296_canonical_reachable_padding/_index|the stated result]] at author scope.

## The endpoint and its coordinates

Use W1's exact integer annular numerators $U_i=du_i$. Its literal heights
have $l_p=1,l_q=2$ at $p=263,q=261$. For $k\ne p,q$ set

$$
R_k=(2-l_k)e_p+(l_k-1)e_q-e_k.
$$

These form the integral anchor basis of the annular kernel and are
canonical triangles up to sign. The endpoint supplied by
[[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_index|L2294's construction]] is

$$
C=6^{747}(3e_1+e_2-4e_3)+\sum_{j=1}^7 Z_j.
$$

The disjoint zero blocks, in the listed coordinate order, are:

| Coordinates | Coefficients |
| --- | --- |
| 4,5,6,7 | -6,11,7,-12 |
| 8,9,10,11 | 9,-9,-8,8 |
| 13,14,15,16 | 9,-9,-8,8 |
| 19,20,21,22 | -6,11,7,-12 |
| 23,24,25,26 | 9,-27,14,4 |
| 32,33,34,35 | 9,-9,-8,8 |
| 36,37,38,39 | -6,11,7,-12 |

Its value is $-6^{747}2^{127}$ and its norm is one. The anchor coordinates
of $C$ vanish, and its free anchor-basis coordinates are $-C_k$.

Start at $R_0$. Set the free coefficient of $R_8$ to $-9$, then that
of $R_{10}$ to $8$. Set every other nonzero target free coefficient
in increasing index order, then remove the temporary $R_0$ coefficient.
These are 32 integer line segments. In the first two segments the
unchanged actual coordinate $c_0=-1$ forces primitive gcd one. In all
later segments the unchanged actual coordinates $c_8=9,c_{10}=-8$
force the same conclusion.

The evidence checks the two affine anchor coordinates and the value
on each whole segment by solving their integer root equations. There
are no such roots except the two anchor zeros at the final endpoint.
Every move can therefore share the two nonzero anchors of its source.
All changed free coordinates have $l_k>2$, so the increments have
both anchor coordinates nonzero too.

## Skipping every strict certificate

For integers $A,B$, $B\ne0$, let $g=\gcd(A,B)$ and
$s=2^{v_2(g)}3^{v_3(g)}$. Among any three consecutive terms $A+tB$,
at least one nonzero term has two-and-three part at most $2s$.
Divide by $s$. At each prime at least one coefficient is a unit.
If the step is prime to three, two of the three terms are prime to
three; otherwise all three are. If two chosen positions are adjacent,
one is odd when the step is odd. If separated by two and both even,
their difference has two-adic valuation one, so one has valuation
exactly one. An even step makes every term odd. This proves the bound,
including the case that one of the original terms is zero.

Call a position forbidden when $(A+tB)/d$ is zero or has norm below
one. A forbidden triple must meet $|A+tB|<2sd$, by the bound above.
Here $B$ is a canonical increment, whose two-prime-free part is at
least $d$ on W1. Thus $sd\le |B|$, and the danger interval has radius
at most two about $-A/B$. For each of the 32 specified segments the
replay checks the exact endpoints and this bounded set of integers.
Both endpoints are nonzero noncertificates and the danger interval
contains no integer in the segment. Hence there are no three
consecutive forbidden positions.

From a good endpoint, choose the next good position in the direction
of the other endpoint, at distance one, two or three. This defines a
finite path of permitted moves through nonzero noncertificates. The
protected coordinates keep every normalizer equal to one; the root
checks keep the two anchors in the support until the final move.
The final vector is exactly $C$. L2294 then supplies its universal
one/two-step obstruction.

The real-interval qualification cannot be dropped: $(-6+7t)/5$ for
$t=0,1,2$ gives three consecutive strict certificates. The replay
retains this negative control and the exact segment calculations.
The finite valuation samples supplement, and do not replace, the
three-term proof.

This statement concerns an actual closed rational cycle and actual
integer coefficient vectors. It does not refute a more restricted
preserved class, a specified greedy path, or an operation that removes
the formal zero directions before selecting its next move.
