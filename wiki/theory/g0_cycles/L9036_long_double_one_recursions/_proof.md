---
name: theory/g0_cycles/L9036_long_double_one_recursions/_proof
desc: "Literal double-one recursions with ordinary descent and exact rational gcd factors."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9036_long_double_one_recursions/_proof

***

Direct homogeneous-run composition gives

    N(S_n)=4*4^n+3^n, D(S_n)=4*4^n-9*3^n.

Define T_2=1113,T_3=11321 and T_n=114 2^(n-4)121 for n>=4.
They have K=n+2,A=2n+2. The first two numerators are 65,395; the
prefix/middle/suffix composition for n>=4 gives
3200*4^(n-4)-1215*3^(n-4). Thus for every n>=2,

    N(T_n)=25*2^(2n-1)-15*3^n,
    16N(T_n)=21N(S_n)+29D(S_n).

The block saving is one at n=2,3 and two thereafter.
For the other language put R_1=211 and R_n=141 2^(n-4)112, n>=4.
The first numerator is 29; for n>=4 composition gives
2944*4^(n-4)-459*3^(n-4). Hence

    N(R_n)=23*2^(2n-1)-17*3^(n-1),
    48N(R_n)=97N(S_n)+41D(S_n).

The short seed is neutral; each long seed saves two blocks. A word made
only of S_1 has multiplier (27/16)^m>1, so D>0 forces a long seed.

The [[research/g0_cycles/recursive_denominator_targets/algebra|concatenation
identity]] extends each fixed coefficient formula to arbitrary concatenations.
For D>0 every target defines a positive rational cycle. The denominators
are units modulo D, so ordinary closure transfers to the target and every
rotation. Primitive reduction gives the strict rank charge. The exact gcd
formula g gcd(p,D/g) gives the stated factors, since D is prime to three.

The two languages cannot be freely mixed: their coefficients differ.
On S_1 the first formula would demand numerator five in cell (3,4),
whose literal numerators are only 19,23,29. These are conditional descents,
not stand-alone exclusions of their languages: targets can leave them.
