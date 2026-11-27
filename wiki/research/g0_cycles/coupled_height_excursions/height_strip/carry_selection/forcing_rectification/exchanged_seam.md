---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam
desc: "Midpoint and returned-sum repairs fail; an exact exchanged valuation seam leaves a tested but open ordinary unit non-reversal statement."
tags: []
sources: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/exchanged_seam

***

Let G_d(R)=3R+d low(R), where low(R)=2^nu_2(R).
Normalize two positive ordinary rows simultaneously by dividing
G_d(P),G_d(Q) by their largest common power of two. At every phase
at least one row is odd; h=nu_2(Q)-nu_2(P). These are ordinary
finite paths, not assumed to be two halves of a closed source.

## Three weaker repairs fail exactly

The unit paired edge (7,24) to (11,40) has common exponent 1.
Its odd cores are 7,3 and 11,5, all greater than 1. The floor
midpoint goes from 15 to 25 and needs forcing 5, not low(15)=1.
The ceiling goes from 16 to 26 and needs forcing 4, not low(16)=16.
Thus neither pointwise midpoint rule commutes with every ordinary
unit edge. This does not refute a rule that uses a complete cycle.

An integer sign bracket does not supply a periodic row either.
For alpha=(2,1,2) the two ordinary paths are
$$13\longmapsto10\longmapsto16\longmapsto16,\qquad
14\longmapsto11\longmapsto17\longmapsto13.$$
The full map sends 13 above 14 and 14 below 13, but the entire
unit cell (t,a)=(3,5) has no integral target. Discrete crossing
does not imply an integer fixed point.

Even a returned sum can reverse order along ordinary unit paths:

    P=(260,392,592,448,176,272),
    Q=(263,395,593,445,167,251),
    alpha=(1,1,2,3,1).

All odd cores exceed 1. The sum returns to 523 and U changes from
-3 to 21. The height changes from -2 to -4, so the valuations
are not exchanged. This is a counterexample to returned-sum
non-reversal without the exchanged valuation hypothesis.

The repaired hypothesis has nonvacuous finite examples:
(124,65) goes to (121,68) in t=5, a=8, with sum 189 and
h=-2 changing to h=2. Its U changes from 59 to 53, retaining
order. The two odd paths are (31,47,71,107,161,121) and
(65,49,37,7,11,17); both avoid 1.

## One binary cylinder and one possible reversing point

Orient the start as (x,2^H y), H>=1, and the end as
(2^H x_t,y_t). For the odd words u,v their totals are a+H,a-H.
Put c=3^t, D=2^a-c, L=2^H. A returned sum forces
$$S=\frac{\rho(u)+L\rho(v)}D,\qquad
g=L\rho(v)-\rho(u),\qquad 2^aU_t=cU_0-g.$$
[[theory/g0_cycles/L7905_exchanged_seam_cylinder/_index|L7905 proves the exact ordinary acceptance test]]:
S must be integral, and
$$x\equiv (2^{a+H}-\rho(u))c^{-1}\pmod {B},\qquad
B=2^{a+H+1},\qquad 0<x<S.$$
The other path's exact valuation congruence then follows from
the same sum identity. Order reverses exactly in the open interval
between S/2 and S/2+g/(2c). Its intersection with (0,S) has
length less than B/2^(t+2), so contains at most one allowed point.

Uniqueness is not exclusion. The ordinary forcing-149 source has
one genuine reversing point x=2413, B=8388608 and S=4619.
Its interval width is 764135325/3188646, less than
256=B/2^(13+2). Thus even this numerical width inequality holds
for a changed-forcing reversal. A unit argument must locate the
residue point, not merely bound the interval's length.

[[theory/g0_cycles/L7906_ordinary_unit_seam_nonreversal/_index|L7906 states the open unit non-reversal assertion]].
It would exclude an in-scope primitive unit source, whose two
halves satisfy U_t=-U_0. This is antecedent exclusion, not a
construction of the smaller target. It is not a certified weaker
keystone and is not substituted for the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|joint finite correction procedure]].

## Complete and bounded first tests

For the following cells, every positive pair of t-words with totals
a+H,a-H and H>=1 is covered. Residues modulo D index the pairs;
every allowed positive binary-cylinder representative is checked.
There is no initial-value cutoff in this table.

| (t,a) | word pairs | integral sums | ordinary finite pairs | reversals |
|---|---:|---:|---:|---:|
| (3,5) | 45 | 14 | 2 | 0 |
| (5,8) | 1890 | 152 | 10 | 0 |
| (5,9) | 9705 | 24 | 0 | 0 |
| (7,12) | 465311 | 267 | 0 | 0 |
| (7,13) | 2173262 | 308 | 0 | 0 |
| (9,15) | 21438963 | 1574 | 0 | 0 |
| (9,16) | 111886650 | 1959 | 0 | 0 |
| (9,17) | 500583105 | 4030 | 0 | 0 |
| (11,18) | 970867348 | 11874 | 0 | 0 |

Eight of the twelve ordinary pairs avoid 1; the other four only
test the stronger positive-path variant. These finite cells do
not imply the universal assertion.

A separate check restricts both odd starting values to at most
1000001 and discards paths that reach 1. It matches the exact
identity x-2^H x_t=y_t-2^H y with the two prescribed exponent
totals. The cells (17,27), (29,46), (41,65), (53,85), (63,100)
have respectively 117, 78, 144, 0, 0 matches and no reversals
in that input range. Another check follows 1500000 paired traces
with odd initial cores below 1000 and initial 1<=H<=6 until
their cores coincide. Termination of those finite input orbits
is checked separately; all odd-length returned-sum exchanged
seams along them are tested, with no reversal. Neither bounded
check excludes inputs beyond its declared range.

## The controls retain both ordinary requirements

Rotate the forcing-59 source to H=2. In unit scale it has
S=21, g=47, B=256, residue r=89, and reversal interval
(21/2,307/27). The integer 11 lies in that interval but not in
the required cylinder. The actual forcing-59 source reverses
(643,596) to (596,643).

For the forcing-2741 control at H=2, unit S=7, B=1048576,
and r=689747 give no positive ordinary cylinder point. The actual
source reverses (13999,5188) to (5188,13999). The unit-scaled
149,49,151 controls also have no reversing ordinary point.
The complementary denominator-125 and denominator-251 sources
have ordinary U but nonintegral S, and fail that input before
a companion ordinary path can be constructed.

The negative unit cycles and the named 3x-1 and 5x+1 cycles are
reconstructed in the evidence. They lack the primitive odd-half,
even-total source antecedent. Their absence is a scope check,
not a distinction proving the unit non-reversal assertion.
The affine identities have versions for those maps; only the
unproved unit residue exclusion could supply that distinction.

The exact remaining question is whether the unique candidate
ordinary residue point can lie in the reversal interval for
unit words and odd t, with both finite paths avoiding 1.
The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|retained checks]]
preserve all stated finite domains without treating their success
as the missing proof.
