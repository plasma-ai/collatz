---
name: theory/g0_cycles/shifted_gcd/L10113_zero_offset_tail/_proof
title: "A conditional zero-offset tail with unbounded reference prefixes \u2014 proof"
desc: "Exact scope and argument for the author-recorded claim."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# A conditional zero-offset tail with unbounded reference prefixes — proof

***

Remove the finite common exponent
one run from S(l,0), l>=1, leaving an odd positive low coordinate U.
Write its first permitted exponent as e=1+3k, k>=1. Then

    v2(U-5/21)=3k.

The high reference coordinate is 8^l*5/21; its physical numerator is
(10*8^l-15)/3. Its first 3l rows have exponent one. At that time it is

    5*X_l, where X_l=2*3^(3l-1)-1.

Thus its subsequent physical exponents are exactly the literal 3x+1
exponents of the positive ordinary integer X_l. Suppose that reference
orbit first has a forbidden exponent after total exponent sum s_l,
including that forbidden exponent. The difference between the actual and
reference initial high numerators has valuation 1+3l+3k. If 3k>=s_l,
that difference has valuation strictly greater than the total reference
exponent sum 3l+s_l through rejection. Every row through that rejection
therefore agrees exactly. This contradicts an infinite permitted high
path. Consequently all k>=ceil(s_l/3) are excluded.

This statement retains the complete physical high prefix, and requires
an actually proved finite reference rejection. It does not assert that
every X_l eventually rejects. At fixed l with a known reference
rejection it reduces the unbounded first-valuation parameter to finitely
many k; all subsequent ordinary exits still require their own argument.

The exact first tests, checked under Python optimization, are:

| l | reference exponents through first rejection | s_l | all k at least excluded |
| --- | --- | ---: | ---: |
| 1 | 2 | 2 | 1 |
| 2 | 4,1,2 | 7 | 3 |
| 4 | 5 | 5 | 2 |
| 6 | 4,2 | 6 | 2 |
| 8 | 6 | 6 | 2 |
| 16 | 7,1,1,4,1,2 | 16 | 6 |

In particular l=4,6,8 leave only k=1 at the first odd low exit. These
are exact infinite-tail exclusions, not the claim that the remaining
k=1 paths are closed. For odd l the first reference exponent is two,
recovering the held odd-zero obstruction. For even l the first exponent
is 3+v2(l), by factoring 3^(3l)-1; it is already forbidden unless
v2(l)=1 modulo three.

## No uniform finite reference prefix

The conditional tail theorem invites a uniform bound on how long the
reference X_l can stay allowed. That bound is false even with the exact
special form X_l=2*3^(3l-1)-1 and l positive even.

Use the rational literal-unit cycle at x=1121/13, whose exponent word
is (4,1,1,1,1) and whose total exponent sum is eight. For N laps set
E=8N. With l=2j, the congruence X_l=1121/13 modulo 2^(E+1) is exactly

    729^j=1701/13 modulo 2^E.

The right side is one modulo eight. Since v2(729-1)=3 and
v2(729^(2^h)-1)=h+3, the powers of 729 generate every unit which is one
modulo eight, modulo 2^E. There is a solution j modulo 2^(E-3); choose
a positive representative. The actual positive ordinary X_(2j) therefore
has the same first 5N exact exponents as those N rational-cycle laps.
These prefixes are all permitted. This proves the unbounded prefix
length within the reference family without any assumption about eventual
Collatz behavior.

Exact modular lifting and physical exponent replay in the retained evidence
tested N=1,2,8,32. The corresponding levels are 58, 13178,
2182103999971079034, and
10832632383612320108580695678757948484645765025224564169030948725106927219578.
The last has 160 verified allowed rows, total exponent sum 256. Modular
exponentiation avoids constructing an integer of size exponential in
that level. The inputs are nevertheless specified positive ordinary
integers, not asserted infinite 2-adic orbits. The denominator-13 cycle
is preserved as an actual closed control; its finite residues supply
reference prefixes, not ordinary closing cycles.
