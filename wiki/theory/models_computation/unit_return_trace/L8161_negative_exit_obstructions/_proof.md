---
name: theory/models_computation/unit_return_trace/L8161_negative_exit_obstructions/_proof
title: "Three exact obstructions to the proposed height-boundary repairs \u2014 proof"
desc: "Exact argument, finite certificates, and scope."
created: "2026-10-28T05:30:00Z"
updated: 2026-10-28T05:34:54Z
---

# Three exact obstructions to the proposed height-boundary repairs — proof

***

[[theory/models_computation/unit_return_trace/L8160_unit_carry_height_complex/_index|The exact lattice lift fixes the meanings of x, G, rho, U and R_a]].
[[theory/models_computation/unit_return_trace/L8148_commuting_radix_height/_index|The retained carry box is B=product_i{1-q_i,...,m-1} and its radix recurrent core is explicit]].
In lattice coordinates, the negative core consists exactly of
z_g=rho(g)-1, g in G. For g!=0 these have all coordinates in (-1,0);
the zero class has z_0=-1. The full lattice also has mixed zero/minus-one
corners, but these lie outside B: a transition 0 to -1 has carry -q_i,
and a transition -1 to 0 has carry m. Thus the stated core has D0 states.

## Negative-exit closure consumes the anchor

If x is nonintegral, y=-frac(x) lies in the negative core: all fractional
coordinates are nonzero and y=z_(-u). Its image is y+x=floor(x)>=0,
an ordinary integer vector. If x is integral, use y=-1, with
y+x=x-1>=0. Repeated ordinary integer radix division takes either image
to zero, with all intermediate heights bounded by max floor(x).
Invariance of the relative boundary first under U and then under radices
therefore includes zero. The upper cutoff cannot remove this path under
the stated height assumption.

For the terminal q=4,m=3,x=1,y=-1,a=2, the exact carry is

    R_2(y+x)=0,
    R_2(y)+R_2(x)=-1,
    b_2(y,x)=1.

Adding the missing edge after killing its negative endpoint makes zero a
degree-zero boundary. Enlarging the relative vertex boundary kills it
directly. Neither preserves the proposed nonzero zero anchor.

The upper-height relative boundary has another exact failure: at terminal
H=1 the discarded vertex y=2 maps by R_2 to retained y=1. Radix
contraction therefore does not descend to that upper quotient. Expansion
preserves upper exits but satisfies M_a U=U^a M_a rather than commutation.

## Incoming correspondence

Keep negative states as a correspondence instead of absorbing their
images. If min x>=1, every z_g+x is nonnegative, so the unsigned
influx is D0 regardless of the order of u. On the five required fixtures:

| Quantity | terminal | 19/5 | 5/7 | production five A | production five B |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original-input phase trace | 1 | 0 | 0 | 3 | 3 |
| Unsigned negative-core influx | 1 | 5 | 5 | 3 | 3 |
| Finite relative trace | 0 | 0 | 0 | 0 | 0 |

The 5/7 flux is obtained by direct enumeration; it is outside min x>=1.
If phases are retained and every state enters, projection back to G
gives precisely e_g -> e_(g+u), the same regular translation as before.
Both wide rational witnesses have full flux D0 and phase trace zero.
There is no new integrality inequality in this saturated unsigned count.

## Centered radices and the return map

Set F_a^x(y)=x+R_a(y-x)=R_a(y+(a-1)x). The equality uses the digit
identity res_a(y-x)=res_a(y+(a-1)x). Conjugacy gives
F_2^x F_m^x=F_m^x F_2^x and U R_a=F_a^x U. Thus translation is a
chain isomorphism between the raw radix complex and its translated
complex, including translated boundary. It is not an endomorphism with
the original boundary fixed.

At terminal x=1 the centered maps on integer vertices are ceil(y/a).
The centered R_2 edge is -1->0. The function 1_(y>=0) is constant on
every raw radix edge for a=2 and a=3, annihilating every raw boundary,
but takes value one on [0]-[-1]. No chain map with the vertex identity
can send this centered edge to raw chains. In the other direction, the
raw edge 1->0 is detected by the centered component function 1_(y>=1).
Higher-dimensional corrections cannot repair either fixed vertex map.

Inverse translation is a legitimate return isomorphism, but its composite
with U is the identity. On the phase quotient this has trace D0 for every
fixture, including 5 and 7 on the rational examples instead of zero.
It has reset the original input. A different signed correspondence or
transport retaining the fixed height boundary is not ruled out by these
examples; none is constructed by the stated repairs.
