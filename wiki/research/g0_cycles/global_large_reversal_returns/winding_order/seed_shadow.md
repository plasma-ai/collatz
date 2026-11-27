---
name: research/g0_cycles/global_large_reversal_returns/winding_order/seed_shadow
desc: "The seed-exit alternative, the exact end of a minus shadow, and failed size and width replacements."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:12:26Z
---

# research/g0_cycles/global_large_reversal_returns/winding_order/seed_shadow

[[research/g0_cycles/global_large_reversal_returns/winding_order/_index|Return sketch]]

***

For an odd three-free $d>3$, let $S(d)$ be the union of forward
$T_d(P)=\operatorname{oddpart}(3P+d)$ orbits starting from
$\operatorname{oddpart}(d-3v)$ with $v$ positive odd and $3v<d$.
Use an extended supremum, not an assumed finite maximum:

$$\Lambda(d)=\sup\{\nu_2(3P+d):P\in S(d),\ 3T_d(P)>d\},$$

with empty supremum $-1$. The possible value $+\infty$ is allowed.
In the integer difference reduction, $d\mid2^H-1$.
After the last small seed before the first large positive output, the
negative magnitudes follow this $T_d$ orbit. Together with
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|L1084's ordinary-source requirement]],
this supplies the necessary inequality $H<\Lambda(d)$.
The last-seed argument uses all possible reversals, rather than deleting
an unwanted outgoing branch.

The sufficient uniform bound

$$\Lambda(d)\le\operatorname{ord}_d(2) \tag{1}$$

is open. It concerns open seed orbits, which form a larger class than
closed ordinary sources. A violation of (1) would not by itself refute
the ordinary-source target. No claim that (1) is a strictly weaker
keystone is made.

## Shadow and carry tests

Put $o=\operatorname{ord}_d(2)$, $B=2^o$, $r=(B-1)/d$ and $z=rP$.
The map becomes $(3z+B-1)/2^\alpha$ with $z_0<(B-1)/2$.
[[theory/g0_cycles/L2072_height_modulus_shadow_clock/_index|L2072 proves]]
that its independent $3x-1$ shadow disagrees at the first cumulative
clock reaching $o$. For $o\ge6$, every dangerous event is beyond that
common prefix. The exact two-coordinate law remains available, but
an invariant of its reachable high and low parts is unproved.

Two reproducible prefixes locate the obstruction:

| $d$ | $o$ | Seed $v$ | Common letters | Common clock | Actual and shadow next exponents |
|---:|---:|---:|---:|---:|---|
| 2147483647 | 31 | 1926963 | 17 | 30 | 1, 2 |
| 3512030497 | 52 | 74001803 | 37 | 51 | 1, 4 |

The evidence reconstructs these prefixes directly from the seeds.
No claimed common itinerary extends through their later excursions.

The high-part law does not create a smaller closed Collatz orbit:
even when a local formula is $\operatorname{oddpart}(3m+1)$, its
input can be even and there is no recurrence joining consecutive such
events. At $B=32$, the states 33 and 57 have the same high part and
current exponent but different next high parts.

## Local integer lifts and size substitutes

For every odd $H\ge3$, set $B=2^H$, $d=B-1$ and

$$P=\frac{2B^2+9B+1}{3},\quad s=B+5,\quad
X=\frac{10B^2-1}{3},\quad Y=4B+3.$$

Then $X-BY=-P$, $\gcd(P,d)=1$ and $3P+d=2Bs$.
The literal ordinary exponents for forcing one are $2H+1,1$,
giving outputs $5,6B+5$. At $H=3$ this is
$(213,35)\to(5,53)$ and $-67\to13$.
It is a valid local integer reversal, but no closed source is supplied.
Indeed $S(7)=\{1,5,11\}$, which does not contain 67.

An event with $\alpha\ge o+1$ and large output requires
$z>K(B)=(2B-3)(B-1)/9$. A conditional cofactor repair is valid:
if every $P\in S(d)$ satisfies $P\le Cd^2$, then $r\ge5C$, $B\ge8$
implies

$$z\le C(B-1)^2/r\le K(B).$$

The last comparison uses $9(B-1)/(2B-3)\le5$. No such uniform
excursion bound or treatment of the small-cofactor complement is proved.
The simple replacements fail:

- For $d=3949$, seed 7 reaches $6372904817>408d^2$.
- At the actual height modulus $H=13,d=8191$, seed 1051 reaches
  $1477515887>K(8192)$ after 68 signed edges. Its next exponent
  is only 2, so size alone does not identify the dangerous joint event.
- For $d=26777$, seed 695 reaches $922191821$, then exponent 16
  and output 42215. The signed prefix including that event has length
  101 and total 166. But $26777\nmid2^{15}-1$; binary width cannot
  replace multiplicative order.

These finite prefixes are retained in the evidence. The failed substitutes
do not refute (1). Density statements or independent-seed heuristics
likewise supply no uniform bound on every seed: for example, the seeds
1 and 3 at $d=11$ enter the same orbit.

## A necessary prime filter

For a prime $p\mid d$, a conductor congruence
$2^a3^{-t}\equiv-1\pmod p$ projects to the cyclic 2-primary subgroup.
Let

$$e_2=\nu_2(\operatorname{ord}_p2),\quad
e_3=\nu_2(\operatorname{ord}_p3),\quad
u=\max(0,e_2-\nu_2(a)),\quad w=\max(0,e_3-\nu_2(t)).$$

The product can have order two only if
$(u,w)=(0,1),(1,0)$, or $u=w\ge2$.
Unequal orders give their maximum; equal order one gives the identity
because the involution is unique. Passing to odd prime powers does not
change these 2-parts. Every prime must pass for the same pair of clock
valuations.

This is only a necessary filter. At $p=17,a=1,t=2$ it retains
$u=w=3$, although $2+3^2\not\equiv0\pmod{17}$. It neither constructs
a source nor proves the joint seed bound (1).

The multiplier-five analogue of (1) is false even on a seed path.
For $d=7$, the seed $v=1$ gives initial magnitude one. The $5P+7$
word $(2,1,1,1,2,1,5)$ reaches 41, with final exponent
$5>\operatorname{ord}_7(2)=3$ and large output.
This is replayed together with the ordinary $5x+1$ cycles; no
forcing-equivariant exclusion is inferred from the common affine identities.
