---
name: theory/models_computation/unit_return_trace/L8134_finite_pole_majorant_barrier/_proof
title: "Finite rational-pole product majorants cannot suffice — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Finite rational-pole product majorants cannot suffice — proof

***

Here P f(y)=6 sum 3^(-a) f((2^a y-1)/3), over integral positive odd predecessors. A cycle word of length r and total exponent A has weight W=6^r/3^A. For Q_i=2^a_i its rational phase values solve Q_i*x_i-3*x_(i-1)=1.

## 6. Repair by negative-cycle singularities: false, with integer witnesses

Consider adding 3-adic singularities at the known
negative cycles. The first tested candidate was

    R(n)=1+sum_{c in {1,5,7,17,25,37,55,41,61,91}} 2^v_3(n+c),

optionally multiplied by any positive nondecreasing function of ordinary
height. This repair is not of fixed modulus or bounded rational degree.
Nevertheless it is false as a global majorant satisfying P R<=beta R.

For beta=1001/1000 an explicit genuine inverse edge is

    y=9109, n=12145, 3n+1=4y.

Here R(y)=20, R(n)=46, and (2/3)R(n)=92/3>beta R(y)=1001/50. The script also
retains the full five-edge inverse word closing its 3-adic phase at the rational
point 319/13. Multiplication by a nondecreasing height factor cannot repair the
full-word obstruction, since its final predecessor is larger than its start.

For beta=21/20 the balanced profile r=306, A=485, with a_j=floor((j+1)A/r)-floor(jA/r) and Q_j=2^a_j supplies an exact integer
inverse-word witness, also retained in full. Its one-edge violation is 40>189/5.
The labels are large ordinary positive integers; none is a rational phase
substituted for an integer input.

The general obstruction is precise. Suppose a candidate has the form
R(n)=M(n)F(n), where M is positive and nondecreasing in ordinary height, and F
extends to a positive finite 3-adic continuous function at all but finitely many
rational points. Choose a positive rational dyadic cycle x with W>beta^r at a
point of continuity. In a sufficiently small 3-adic neighborhood of x, choose
arbitrarily large positive odd integers y. Its r inverse branches are integers;
their final value is

    y'=x+(2^A/3^r)(y-x)>y.

Both y and y' can be made arbitrarily 3-adically close to x. Iterating a putative
P R<=beta R gives R(y)>=beta^(-r)W R(y'), whereas monotonicity of M and
continuity of F make R(y')/R(y) as close to at least one as needed. This is a
contradiction because W/beta^r>1.

There are infinitely many positive rational dyadic cycle points of the needed
kind. For each large r let A be the least integer with 2^A>3^r and use the balanced
word above. Every rotated partial exponent differs from jA/r by less than one.
The affine constant therefore satisfies

    B/3^r=(1/3)sum_{j<r}2^A_j/3^j > r/6,

while (2^A-3^r)/3^r<1. Every rational cycle value is greater than r/6. Also
W^(1/r)=6/3^(A/r) tends to lambda^(-1)>21/20. These points escape every finite
list. Their rational denominators are prime to three, so the integer congruence
construction applies. This argument neither asserts they are all nonintegral
nor needs that assertion; the two displayed finite witnesses are checked to be
nonintegral.

An infinite-precision correction must therefore accommodate singular behavior
at infinitely many rational cycle locations, or couple real height to precision
in a way outside this product ansatz. The result does not refute such a function or the open subcritical Green series.
