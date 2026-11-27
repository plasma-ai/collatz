---
name: research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/stopping
desc: First-hit boundary pressure keeps every source, conductor and price but requires an H1-specific positive lower input.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/stopping

***

Fix an integer n>1. Stop an inverse path the first time it reaches
a positive u<n. Its last reverse step is O(x)=(2x-1)/3, since
E(x)=2x increases x. Therefore its terminal source belongs to

```text
I_n = {u odd : (2n-1)/3 <= u < n}.
```

Conversely, every smaller ancestor of an endpoint x>=n has a last
exit from below n; that exit belongs to I_n. This restricts the
terminal source only, not the path length, odd count or maximum height.

For a noncyclic endpoint x>=n, let B_n(x) be the u in I_n whose forward
excursion after u stays at least n until reaching x, before its next
return below n. Such a u reaches x at most once. Let L(u,x) be that
time, S(u,x) its odd count and P(u,x)=2^L/3^S. Define

```text
Z_n(x) = sum_(u in B_n(x)) (n-u)/P(u,x),   x>=n;
Z_n(x) = n-x,                            1<=x<n.
```

There are at most |I_n| summands, and Z_n(x)>0 exactly when x has a
positive ancestor below n. Partitioning by the immediate predecessor
gives the exact equation

```text
Z_n(x) = (1/2)Z_n(2x)
       + (3/2) 1_(x=2 mod3) Z_n((2x-1)/3),       x>=n.       (1)
```

The weights are reciprocals of inverse coefficients, not probabilities.
On the whole graph, including cyclic endpoints, summing all finite
first-hit paths defines the least nonnegative extended-valued solution
of (1) with that boundary. Iterating from zero in the interior proves
minimality. For noncyclic endpoints it reduces to the finite sum above.

The exact odd-input product gives P(u,x)>=u/x, hence

```text
Z_n(x) <= x*sum_(u in I_n) (n-u)/u.
```

This upper bound gives no existence statement. Along a nonrepeating
original path y_b=T^b(n) staying at least n, put A_b=3^s_b/2^b and
H_b=Z_n(y_b)/A_b. At an odd original step the fresh side predecessor
is z_b=2y_(b+1), with w_b=1/2. At an even step an odd side predecessor
exists exactly when y_(b+1)=2 mod3; then z_b=(2y_(b+1)-1)/3 and
w_b=3/2. Equation (1) gives

```text
H_(b+1)-H_b = w_b*Z_n(z_b)/A_(b+1),
```

with zero increment when there is no side predecessor. The first-hit
source sets are nested; a side tree contributes exactly new members.
No source can reach two different predecessors of a noncyclic endpoint.
On a divergent component, the completion phase law of
[[theory/g1_tower/L3907_proper_completion_clock_spectrum/_index|L3907]] gives

```text
H_b = Phi(n)*sum_(u in B_n(y_b)) (n-u)/Phi(u).
```

Thus there can be only finitely many new boundary sources and H_b is
bounded. Under least-H1-source minimality all these pressures are zero.
The equations are consistent with zero on every side tree. The missing
mathematics is an H1-specific positive boundary connection.

## Complete finite controls

The evidence follows every boundary excursion until it returns below
the same fixed threshold. Termination is verified for these two
thresholds; it is not assumed for general n.

| n | Boundary sources | Forest vertices | Maximum | Longest excursion |
|---|---:|---:|---:|---:|
| 159 | 26 | 97 | 4616 | 40 |
| 871 | 145 | 544 | 125252 | 81 |

At 159 the first admission along the original orbit is at clock 7,
endpoint 911, with first-hit sources 111 and 155. Until the first
forward descent at clock 21 to 122, H_b=9489393/131072. At bank 319,

```text
111 --11110110--> 319,          P=256/729;
155 --110111101001110110--> 319, P=262144/531441.
```

The bank has original price two, so the full prices are 512/729 and
524288/531441. Source 111 is already a valid descent despite being
divisible by three; retaining 155 permits further descent to 27.
At 871 all original pressures vanish before the first descent at
clock 35 to 797. In particular Z_871(8383)=Z_871(1161)=0.

## Two false stopping shortcuts

If 3 divides a state x>=n, all its ancestors are even multiples of x;
its pressure is zero. This does not justify deleting a multiple of
three already inside the absorbing boundary. At n=159, x=230 the
only first-hit source is 153, since T(153)=230, and Z_159(230)=9.
A terminal unit-only filter erases the only donor.

The legal inverse u=(4*871-1)/3=1161 has full coefficient 4/3 and
unshifted reference u-(4/3)*871=-1/3; its native shifted reference
is -2/3. Nevertheless u>871. Moreover
T^13(1161)=T^11(871)=8383, whose smaller-source fiber is empty,
and 1161 is divisible by three. A negative rational reference is
therefore insufficient for payment, even after retaining all guards.
The correct terminal condition remains (n-u)/lambda>0.

## Native controls and scope

For the odd branch (a*x+c)/2 the weights in (1) are 1/2 and a/2,
the odd guard is a dividing 2x-c, and the first-hit boundary is
a*u+c>=2n. The native shifted coordinate is (a-2)x+c. At n=5,
the 3x-1 boundary is empty and pressure vanishes on cycle 5,7,10.
For 5x+1 the only boundary excursion visits 8, while pressure is zero
on 5 and its eventual cycle through 13. The quinary coordinate also
retains its lattice 3x+1=1 mod3. The seed-seven admissible zero
remains zero. No control cycle is excluded by the stopped equation.

All statements concern ordinary integral paths; a rational inverse
shadow does not enter B_n(x). The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/evidence/_index|finite evidence]] preserves the full coefficients.
