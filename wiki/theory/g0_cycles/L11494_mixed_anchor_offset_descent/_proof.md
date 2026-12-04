---
name: theory/g0_cycles/L11494_mixed_anchor_offset_descent/_proof
title: "A productive mixed-anchor offset chart return \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# A productive mixed-anchor offset chart return — argument

***

Use the palette and schedule conventions in
[[research/g0_cycles/native_boundary_occupation/definitions|the native chart definitions]].

Let `q=71`. The complete source cycle through 3985 is

    3985,6013,9055,13618,6809,10249,15409,23149,34759,52174,
    26087,39166,19583,29410,14705,22093,33175,49798,24899,
    37384,18692,9346,4673,7045,10603,15940,7970.

It has type `(N,K)=(27,17)`. The output cycle is

    29,79,154,77,151,262,131,232,116,58,

of type `(10,5)`. Every displayed transition, including both closures, is
checked directly. Define

    F(t)=-91q+(5/4)(t+17q),
    G(t)=-q+(5/288)(t+25q).

Both charts send 3985 to 29. If `U` is one full source word and `V` is three
full output words, composition gives `T_V F=G T_U` in both coefficients.
The slope jump is `(3^15/2^30)/(3^17/2^27)=1/72`.
Switching `G` back to `F` at `(3985,29)` closes the schedule. Both contents
are 5 and `5 | 2^27-3^17=5077565`. All output heights are strictly paid.
The output is not `(71,142)`.

At `q=1` these literal charts intersect at `x=3985/71`, `y=29/71`.
Allowing a common slope scale, with `sigma=rho/72`, gives

    x=(6480/rho-1199)/71,  y=(19+8rho)/71.

Positive `x` forces `y<1051/1199<1`. No positive integer output can repair
this family. More generally, any palette coincidence at positive integers
`x,y`, with this jump, obeys

    1/72=(y+d)(x+a)/((y+b)(x+c))
        >= (2/137)*(x+1)/(x+136).

Hence `x<=18488/7<2642`. This is a unit-lattice bound for the specified
jump, not an obstruction to arbitrary jumps or schedules. The exact helper
`mixed_71_certificate.py` checks both affine coefficients, both native
cycles, content, strict maxima, and these rational bounds.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
