---
name: theory/g0_cycles/L2980_short_root_rotation_cover/_refutation
desc: "A closed positive rational source defeats both a bounded minimum residue window and every paid unit-rotation repetition test."
tags: []
sources: []
created: 2026-10-28T15:00:00Z
updated: 2026-10-28T15:00:00Z
---

# theory/g0_cycles/L2980_short_root_rotation_cover/_refutation

***

Take A=485,K=306 and the odd integer local lift n=1279. Its forward
odd-row prefix reaching sixteen shortcut rows is

    p=(1,1,1,1,1,1,1,3,2,1,1,2).

Starting at n, take twelve predecessors backwards, each time using
the least exponent e>=2 for which (2^e y-1)/3 is odd, prime to three,
and larger than y. Reverse the resulting exponents to obtain s;
the exact evidence reconstructs

    s=(2,2,4,2,2,5,2,5,2,3,2,2), sum s=33.

Define

    w = p, then 281 copies of 1, then 155, then s.

This specifies every actual exponent. Direct rational reconstruction
shows positive closure, a minimum at the initial phase, coprime totals,
and primitive period. Every proper prefix is expanding, and (485,306)
is a gap-free record. The depth-mass bounds from
[[theory/g0_cycles/L2976_closed_product_depth_mass_height/_index|L2976]]
are, with decimals only for display,

    LM=1235.2674142682..., HM=2473.0615971757...,
    actual m=1812.1850051153..., q>1.

The forward residue at h=16 is 1279, and
16=min{j:2^j>HM}+4. Even including twelve preceding odd rows leaves
the same least ordinary residue 1279 modulo 2^16*3^12, which is
larger than H0=99831.9667995562.... Thus the actual window [-33,16)
survives both mass endpoints and both local directions.

For every unit p modulo A, put ell=p^(-1) modulo A. The exact
boundary count is d_p=#{i:b_i differs from b_(i+ell)}. Exhausting
all 384 units gives min d_p=18. The stated actual prefix-height
formula gives Lstar=185. Consequently d_p Lstar>=3330>A for every
p. This also defeats the weaker continued-fraction bound of
[[theory/g0_cycles/L2977_rotation_discrepancy_cycle_exclusion/_index|L2977]],
whose discrepancy upper estimate cannot improve the actual one.
The two alternatives in the claim both fail.

This rational source is not an ordinary Collatz countercycle. The
refutation concerns the bounded structural supplier only. A shifted
actual context already repairs it: at shortcut phase 3, the next
sixteen parities have least residue 53471 modulo 65536, while the
phase bound is x_3<8355.1194565791.... Thus

    Theta=x_3+12065*c=(27m+96539*c)/8

is nonzero, strictly below 65536 at c=1, and divisible by 65536
for ordinary labels with those rows. The window now ends at
minimum-rooted row 19. Its extra rows, coefficient 12065, denominator
eight and degree one are all paid. Literal q-clearing also changes
c to q and restores the integer norm floor. Uniform selection of
such a shifted certificate remains open.
