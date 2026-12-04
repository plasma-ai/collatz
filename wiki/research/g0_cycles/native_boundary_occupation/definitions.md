---
name: research/g0_cycles/native_boundary_occupation/definitions
title: "Native chart definitions"
desc: "Literal unit charts, numerator content, native transport, and lifted source runs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Native chart definitions

***

Write `T(x)=x/2` for even integers and `T(x)=(3x+1)/2` for odd integers.
An ordinary cycle consists of positive integers with these literal parities.
The terminal cycle is `(1,2)`. For a source cycle `X`, let `N` be its period,
`K` its odd count, `D_X=2^N-3^K`, and `M=max X`.

The fixed negative palette is

    P = {1,5,7,10,17,25,37,55,82,41,61,91,136,68,34}.

It comprises the magnitudes of the native negative cycles through `-1`,
`-5` and `-17`. Write `a^+=-T(-a)`; this permutes `P`.
For a positive integer `n`, `core6(n)` removes every factor 2 and 3.
For a positive reduced rational `rho=p/q`, its content is
`core6(p)/core6(q)`.

A chart is `F(t)=-b+rho(t+a)`, with `a,b in P`, `rho>0` rational.
Input and output anchors may differ. At an actual pair `(x,y)`, its slope
is forced: `rho=(y+b)/(x+a)`. The numerator-content class requires that
content to be a positive integer. The narrower primitive-determinant class
also requires that integer to divide `D_X`.

A boundary state records an actual lifted source time, an actual output row,
and its chart. A transport follows actual source and output words, of
nonnegative lengths, and satisfies the affine identity `T_V F=G T_U` in
both coefficients. A switch changes charts at the same actual pair with
both clocks zero. A closed schedule returns to its starting states modulo
the source and output periods. A productive schedule has positive total
source and output clocks and every output row strictly below `M`.
Intermediate affine charts are not presumed to remain in the palette.

For terminal output `z in {1,2}`, integer content implies
`core6(x+a)` belongs to

    S = {1,5,7,11,13,19,23,31,35,43,83,137},

the divisor closure of all `core6(z+b)` for `b in P`. A state is not forced
to occur merely because this finite set is known.

Set `w=v2+2v3`, and extend the source excess `E(i)=2k(i)-i` to lifted times.
Following `(x_i,a)` while `x_i+a` is even gives

    x_(i+1)+a^+ = (3^p/2)(x_i+a),  p=x_i mod 2.

This ends after exactly `v2(x_i+a)` steps with an odd sum `s*3^g`.
States with the same lifted end and anchor belong to one run.
Its base level is `E(e)-2g`. This definition uses one actual integer orbit;
it does not replace that orbit by an independently chosen residue lift.

Offset controls use `(3x+q)/2` on odd rows and anchors `a*q,b*q` for odd
positive `q`. Their normalized rational orbits are not ordinary unit orbits.
The sign and multiplier controls are separately identified on the
[[research/g0_cycles/native_boundary_occupation/repairs|repair and control page]].
