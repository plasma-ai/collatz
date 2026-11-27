---
name: theory/g1_tower/L12072_toll_one_finite_persistence/_proof
desc: "Author proof of L12072."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12072_toll_one_finite_persistence/_proof

***

Prescribe any finite list
`r_1,...,r_q>=3` (and impose the local pd inequalities if desired).
There is an even r_0 and an actual finite positive TO chain with M=7
having exactly those depths, for which 7 is the least positive source
residue at every one of its q endpoint prefixes.

To prove this, put

    N_j=sum_(1<=i<=j)(r_i+1), s_j=sum_(1<=i<j)r_i,
    T_1=1,  T_(j+1)=3^r_j T_j+2^N_j.

The endpoint numerator is `7*3^(r_0+s_j)+T_j`. With k=N_q+1,
the requirement that m_q be odd is

    3^r_0 = u mod 2^k,
    u=(2^N_q-T_q)(7*3^s_q)^(-1) mod 2^k.                (3)

Every added power of two in T_q is divisible by eight, so
`T_q=3^s_q mod 8` and `u=-1/7=1 mod 8`. The order of 9 modulo
2^k is 2^(k-3): successively squaring proves
`v2(9^(2^h)-1)=h+3`. Therefore its powers are exactly the units
congruent to one modulo eight. Choose `9^e=u` and r_0=2e, adding
a multiple of 2^(k-2) to r_0 if necessary. This can make r_0 as large
as needed for the initial local pd inequality or any prescribed lower source height.

The final congruence propagates backwards. If
`F_(j+1)=2^N_(j+1) times an odd integer`, then

    3^r_j F_j=F_(j+1)-2^N_j
             =2^N_j(2^(r_(j+1)+1) times odd -1),

so `v2(F_j)=N_j`. The positive recurrences therefore give ordinary
positive odd banks at every step. All later banks are ternary units.
The source 7 is smaller than every modulus 2^(N_j+1) and satisfies
its exact residue condition, so it is the least positive residue at
every prefix. The original integer `X=7*2^r_0-1` is chosen once
for this whole finite chain.
