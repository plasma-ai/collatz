---
name: theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_proof
desc: "Homogeneous shifts preserve scalar jets; full rational spanning gives a covering upper bound with the complete constant-layer cost."
tags: []
sources: []
created: '2026-10-30T00:00:00Z'
updated: '2026-10-30T00:00:00Z'
---

# theory/g1_tower/L10585_proportional_gap_homogeneous_covering/_proof

***

## Covering and the nonzero layer

Write L0=L intersect ker(phi). Its rank is s=rank(L)-1. Let z_1,...,z_s
be independent vectors in L0 of norm at most B, spanning its real space,
and let S be their integer span. For any point y in that space, express
y=sum t_i z_i and round each t_i to an integer. The resulting error
has norm at most (1/2)sum ||z_i||<=sB/2. Therefore

    mu(L0)<=mu(S)<=sB/2.

No bound on the finite index [L0:S] is needed. The vectors remain
original integer inputs; no unpriced division occurs. A proper rational
subspace, however, cannot cover the full homogeneous space.

Let phi(L)=kZ with k>0 and let x be the least-norm real point with
phi(x)=1. It is orthogonal to span(L0). Start with any representative
v of k and reduce v-kx modulo S. The unchanged constant and orthogonal
decomposition give

    min_(phi(v)=k)||v||<=sqrt(k^2||x||^2+(sB/2)^2).

This is the
[[theory/g1_tower/L10584_directional_constant_price/_index|affine layer bound]]
with an explicit sufficient covering radius. A certified attainable
nonzero class C0 may replace k, with |C0|||x|| paid. Identifying the
full image generator k still requires the complete lattice.

The factor k cannot be dropped. The primitive lattice
L={(8z,z,y):z,y in Z}, with phi the first coordinate, has k=8,
||x||=sqrt(65)/8 and mu(L0)=1/2. Its smallest nonzero layer costs
sqrt(65), which exceeds sqrt(65)/8+1/2.

## The correct polynomial module

Let D_h(u) be the five-row descent matrix and f_h(u) the scalar-output
row of [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|the direct sources]].
For fixed g the homogeneous module is

    N0(g)={U in Q[u]^n:D_h U=0, f_h U in u^g Q[u]}.

It is closed under multiplication by u. A nonzero flat output
C+u^g T is not preserved by shifting: its shift has coefficient C
at degree one. Any retained nonzero-constant flat input witnesses this
failure. Separately, the old degree-14 source basis has shift rank 520
in the degree-21 source kernel of dimension 570; its full-kernel index
is infinite, and saturation within its rational span adds no directions.

D_h(0) has rank five, by the independent fixed projection constraints
and P_delta(0)=1. Divisibility by u^g imposes a torsion quotient, so
N0 has polynomial rank n-5. A reduced Q[u]-basis has independent
leading vectors: otherwise a leading term can be cancelled and the
sum of basis degrees lowered. Its minimal indices mu_i consequently
give degree-d dimension sum_i max(0,d-mu_i+1).

## Complete finite profiles

At h=6,a=3,g=36, use
[[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|the full primitive rank-103 flat basis]]
in degree 15. Taking the kernel of its integral constant functional
gives a rank-102 homogeneous lattice. The exact dimensions are:

| Degree | Full homogeneous dimension | Shifts from degree 15 |
| ---: | ---: | ---: |
| 13 | 0 | — |
| 14 | 33 | — |
| 15 | 102 | 102 |
| 16 | 171 | 171 |
| 17 | 240 | 240 |
| 18 | 309 | 309 |
| 19 | 384 | 378 |
| 21 | 534 | 516 |

The complete coefficient matrices have modular rank equal to their
number of nonzero rows, except at degree 13 where they have full
column rank. These matching exact upper bounds certify the rational
dimensions. Shift ranks follow from actual homogeneous integer rows
and modular elimination. The module has rank 75. Successive differences
therefore give minimal indices 14x33,15x36,19x6. Six degree-19
directions remain outside the old homogeneous shift span; their three
shifts account for the degree-21 deficit 18.

At h=12,a=3,g=144 the complete matrices give:

| Degree | Columns | Nonzero rows | Modular rank | Rational nullity |
| ---: | ---: | ---: | ---: | ---: |
| 38 | 4680 | 4773 | 4680 | 0 |
| 39 | 4800 | 4784 | 4784 | 16 |
| 40 | 4920 | 4789 | 4789 | 131 |
| 41 | 5040 | 4794 | 4794 | 246 |

Full column or row rank again matches the exact upper bound. The
polynomial rank is 115. The increment from degree 39 to 40 is already
115, so every minimal index is at most 40; the zero dimension at 38
gives the exact profile 39x16,40x99.

The evidence reconstructs every coefficient row and uses the retained
full basis with its determinant gcd-one certificate. It assumes no
normality from a deficient modular rank. These calculations do not give
an integral basis or height bound at h=12, nor a uniform degree theorem.

The geometry is independent of the offset eta. The finite source
profiles are only for a=3; negating eta changes the numerator and bank,
not these input equations. No a=5 height inference or cycle exclusion
is made. For the conditional tape consumer, a full original integer
span of subquadratic logarithmic norm together with a paid attainable
layer of that size would suffice. Both uniform inputs remain open.
