---
name: theory/models_computation/growing_burst_arithmetic/L8190_floor_row_fiber_optimality/_refutation
title: "Floor-row optimality in a congruence fiber \u2014 refutation"
desc: "Exact author argument with its finite hypotheses and remaining source-height gap."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# Floor-row optimality in a congruence fiber — refutation

***

For V=17 and b=5, the floor row (1,15) has evaluation 32 and
l1 height 16. The row (2,-2) has the same evaluation and height 4.
Dividing the second row by its content 2 changes its certificate from
5 to 4 and its height from 4 to 2; its paid gain stays 3 bits.

There is a native odd-good example as well. The word 100111 has
positive original x_0=9470829204571, initial k_0=2 and
V=2367707301143. Its twelve complete conductors and terminal
x=3 modulo 4 are retained. At T=6 the balanced certificate is beta=42,
and det(34+9epsilon_(1+i+j))_(i,j<3)=-3483. Thus
[[theory/models_computation/growing_burst_arithmetic/L8187_native_relative_image_saturation/_index|L8187's odd-saturation clause]]
applies. The floor row (1,2030339209961) has height 2030339209962,
whereas (2,-337368091182) has the same evaluation 2^42 and
height 337368091184. Both rows belong to the odd-saturated image;
their odd integral lift prices remain to be paid. No free lift is asserted.

The exact elementary replacement for one fixed positive evaluation e is

    e=qV+r, 0<=r<V,
    min_(a in Z) (|a|+|e-aV|)=min(q+r,q+1+V-r).

For a<0 the objective decreases toward zero. For 0<=a<=e/V it is
e-(V-1)a, and for a>=e/V it is (V+1)a-e. Hence the floor and
ceiling suffice (including V=1). This does not optimize over all
evaluation multiples, primitive certificates or polynomial lifts.
The floor construction remains a valid example approaching the fixed-source
price from below. Its failure to be optimal does not settle the
source-dependent height estimate.
