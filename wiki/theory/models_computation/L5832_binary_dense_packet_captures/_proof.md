---
name: theory/models_computation/L5832_binary_dense_packet_captures/_proof
desc: "Literal affine captures, exact ternary guards, and CRT intersections with every compatible binary exponent cylinder."
tags: []
sources: []
created: 2026-10-27T15:57:28Z
updated: 2026-10-27T15:57:28Z
---

# theory/models_computation/L5832_binary_dense_packet_captures/_proof

***

Use the maps and left-to-right word convention in the statement.
Every legal inverse of a nonnegative integer is nonnegative and is a
literal S-preimage. Thus it suffices to establish the guards and the
strict smaller-endpoint inequalities.

## The odd-exponent family

Put n=12*8^r-3 and u=4*8^r, so n+3=3u. The shadow word
G=PVP has one division and binary cost five, and G(-3)=-26.
The only division guard is valid: P(-3)=-10 is 2 modulo 3.
The same guard holds at the actual integer because 3 divides n+3.
Direct composition gives

$$G(n)+1=32u-25=(32n+21)/3.$$

For r=13 mod162,

$$4\,8^r=707\pmod{729},\qquad32\cdot707-25=31\cdot729.$$

The congruence holds at r=13 by modular exponentiation, and persists
because 8^162=1 modulo 729. Hence six further V letters are legal,
using V(y)+1=2(y+1)/3, and their endpoint is

$$m=\frac{2^6(32n+21)}{3^7}-1
=\frac{2048n-843}{2187}.$$

This is a nonnegative integer by the guarded path and is strictly below
n. It gives S^9(m)=n. No packet prefix is needed for this certificate.

## The even-exponent family

For n=60*8^r-3 with r>=3, the six forward letters (ou)^3 are
legal. Indeed each ou sends x to (9x+3)/8 and replaces x+3 by
9(x+3)/8; the factor 8^r supplies all three packets. Their endpoint Z
satisfies

$$Z+3=3^7u,\qquad u=20\,8^{r-3}.$$

The head G=PVPPPVVVVUU has seven divisions, binary cost 17, and
G(-3)=-144. Its complete shadow path is

```text
-3, -10, -7, -26, -102, -406, -271, -181, -121, -81, -108, -144.
```

Every displayed inverse division is integral with its required residue.
Before each of the first seven actual divisions, the actual state and
shadow differ by a multiple of 3. Thus all those actual guards hold.
Keeping the affine discrepancy gives

$$G(Z)+1=2^{17}u-143=(256n+339)/3.$$

For r=33404 mod39366,

$$20\,8^{r-3}=72835\pmod{177147},\qquad
2^{17}\cdot72835-143=0\pmod{177147}.$$

The first congruence is checked at r=33404 and persists because
8^39366=1 modulo 177147. Therefore eleven further V letters are
legal. The resulting endpoint is

$$m=\frac{2^{11}(256n+339)}{3^{12}}-1
=\frac{524288n+162831}{531441}.$$

Here m<n exactly when 7153n>162831, which holds throughout the stated
progression. Nonnegativity follows from the actual inverse path.
The common future is S^22(m)=S^6(n).

The extra V runs use actual ternary digits after the head reserve has
been consumed. Their first extra V is invalid at the integer shadows
-26 and -144 respectively. No guard is transported beyond that reserve.

## Intersections with prescribed binary information

The two exponent moduli have the form 2 times an odd integer. Thus
gcd(2^h,162)=gcd(2^h,39366)=2 for h>=1. The Chinese remainder
theorem gives arbitrarily large simultaneous solutions to r=c mod2^h
and the relevant capture progression exactly when their parities agree.

To pass from exponents to exit cylinders, the elementary valuation identity

$$v_2(9^k-1)=3+v_2(k),\qquad k\ne0,$$

shows, for q=12 or 60 and distinct integer exponents r,s, that

$$v_2(q9^r-q9^s)=5+v_2(r-s).$$

For positive k the first identity follows by successive squaring from
v_2(9-1)=3, and an odd multiplier does not change that valuation;
negative k has the same valuation because 9 is a binary unit. Hence
every finite exit cylinder which contains an exponent of the stated
parity corresponds to a compatible finite exponent congruence. The CRT
solutions are actual positive integers, with the actual smaller endpoints
already proved above. They are unbounded in the ordinary order.

In particular this applies to each finite itinerary with prefix opoooo
for q=12 or opouuu for q=60, followed by any finite string of blocks o
and ou. Those prefixes require respectively r=3 mod4 and r=16 mod32.
Every branch word fixes a binary cylinder, and each additional block
has a nonempty cylinder inside the previous one. This consequence does
not assume that the itinerary has no other useful head.

## Scope and native controls

Binary density does not remove the ternary guard. It proves neither that
an arbitrary exponent is captured nor that a complete mixed cover exists.
It also does not put a formal or rational shadow below the original:
every accepted endpoint is an ordinary nonnegative integer.

The coefficients are those of the plus-map section. At index 6 the
literal plus identity UV(6)=5 equates section values 20 and 17.
Their complete native trajectories instead have distinct cycle minima
5 and 17 under 3x-1, and 13 and 17 under 5x+1. The generic CRT step
does not identify these basins. No unknown native trajectory is assigned
a terminal value.
