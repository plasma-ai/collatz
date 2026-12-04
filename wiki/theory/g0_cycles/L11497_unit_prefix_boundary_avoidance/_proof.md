---
name: theory/g0_cycles/L11497_unit_prefix_boundary_avoidance/_proof
title: "Arbitrarily long unit prefixes without terminal anchors \u2014 argument"
desc: "Author-recorded argument, precise premises, and exact computational reduction."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Arbitrarily long unit prefixes without terminal anchors — argument

***

Choose distinct primes `p_(j,a)>137`, one for each `0<=j<=H` and `a in P`.
By the Chinese remainder theorem solve

    x_0=0 mod 2^H,
    x_0=-2^j*a mod p_(j,a).

Add a sufficiently large positive multiple of the product modulus to make
`x_0/2^H>B` and positive. Then `x_j=x_0/2^j` is the actual all-even unit
prefix. Since each `p_(j,a)` is odd, `p_(j,a) | x_j+a`.
Removing factors 2 and 3 leaves that prime, so `core6(x_j+a)` cannot lie in
`S`, whose elements are at most 137.

The exact helper `supply_probes.py` constructs `H=8` and `H=32`, checks all
primalities, congruences, actual transitions, and excluded cores, and verifies
that every row exceeds 304641. Its starts have respectively 1213 and 5237
bits. These are finite-prefix witnesses. They cannot replace the one
hypothetical source cycle in an all-source supplier.


## Verification record

Author-recorded. The accompanying exact evidence checks the stated finite
obligations; the mathematical reduction and any published input have not
received independent review here.
