---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/guarded_height
desc: "Exact finite original-coordinate minima, all odd divisions, and the remaining cofinal gap."
tags: []
sources: []
created: 2026-10-27T21:00:00Z
updated: 2026-10-27T21:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/guarded_height

***

**Standing.** Author-recorded finite results and elementary lattice
arguments. This page does not assert cofinal height, a charged polynomial
norm estimate, or L527.

[[theory/g1_tower/L3224_odd_saturated_primitive_images/_index|L3224 proves the complete-prefix formula, odd saturation and primitive lifts]].
[[theory/g1_tower/L3222_convex_contact_image_places/_index|L3222 supplies the source frontier only for convex moments]],
and [[theory/g1_tower/L3223_paired_quadratic_hankel_divisor/_index|L3223 supplies the P2 index used below]].

## Optimize in the original coordinates

For a local image pair (U,V), at depth D after the complete prefix
x_D=(aM+b)/2^t, the literal original pair is

    A=-3^D a U,
    B=-3^D(b+2^t)U+2^(t+D)V.                            (1)

The same original positive integer M is used throughout. Selecting short
vectors before (1) need not select short vectors afterward. For the full
integer local image L, denote its image under (1) by L_orig.

For convex tapes the exact source precision on L_orig, before division by
a direction's gcd, is P+t+D. For nonconvex tapes the experiments certify
each actual valuation independently from the original shortcut word;
the determinant's valuation is not substituted for that precision.

The ordinary guard used here is

    3 divides A,  3 does not divide B.                    (2)

It excludes a zero at every integer, positive or negative. In the raw
P2 images A is automatically divisible by 3. The exact finite solver
minimizes max(|A|,|B|) on L_orig with B nonzero modulo 3. Each selected
pair is subsequently divided by its entire gcd, retaining (2), and its
literal L1 norm and exact source valuation are recorded.

This minimizes a specified raw maximum norm. It does not claim to
minimize primitive L1 height, divided cost, or precision-minus-height
over all directions.

## Exact finite minimum certificates

Take an integer Gauss basis v,w of the chosen rank-two lattice. A
candidate upper bound H for the maximum norm gives, for any competitor
iv+jw in the box [-H,H]^2,

    |j| <= floor(sqrt(2 H^2 ||v||_2^2 / det(v,w)^2)).      (3)

For each j the objective in i is the maximum of two absolute affine
functions. Its breakpoints occur when a coordinate vanishes or the two
coordinates have equal absolute value. Checking nearby integers in each
allowed residue class modulo 3 gives a minimizing candidate.

The certificate then takes H-1 and uses a separate test: intersect the
two exact integer intervals for i imposed by the coordinate inequalities,
for every j in (3). On each interval inspect the at most three residue
classes modulo 3. No allowed class occurs. This proves the global finite
minimum, rather than assuming that a lattice-reduced row is shortest.
Unimodular basis coordinates and the selected vector are retained.

Original values are verified by reconstructing the shortcut numerator
from the word and solving its dyadic source cell. The local series is
then evaluated only far enough to certify that same exact valuation.
This avoids a much longer fixed-horizon sum through thousands of shallow
terms. Both full gcds and both root checks are preserved.

## A missing raw guard is not a missing primitive guard

Two shallow-burst images have no raw vector with B nonzero modulo 3.
This only obstructs the raw guarded coset. It is repaired by allowing
all odd content division after the complete original prefix.

For any full-rank integer lattice L in Z^2, put

    Q=2^v2(det L),
    OddSat(L)={v in Z^2: some odd m has mv in L}.

Then the exact, factorization-free formula is

    OddSat(L)=L+Q Z^2.                                  (4)

Proof. In the finite group Z^2/L, multiplication by Q kills its
two-primary subgroup and is an automorphism of its odd subgroup. Thus
Q times the group is exactly its odd subgroup, which is precisely the
kernel removed by odd saturation. This proves (4), including cases
where the lattice has a common power of two in its coordinates.

Compute (4) by the HNF of four rows. Its row basis is (a,b),(0,d),
with ad=Q and a,d powers of two. The sublattice satisfying 3|A has
basis (3a,3b),(0,d). The finite solver now imposes 3 not|B there.

Every selected vector v has a concrete lift to the original lattice.
If B_0 is its original two-row image basis, compute the rational row
v B_0^(-1). The lcm m of its two denominators is odd, and the two
integer coordinates of mv are retained. Thus mv belongs to the actual
projected integer kernel after its existing clearing. Dividing its full
gcd gives precisely v/gcd(v), with no odd precision loss. If the latter
gcd has a power of two, its valuation is subtracted from the precision.

This is an exact statement about ordinary primitive affine coefficients.
The lift can have large polynomial coefficients or a large charged norm.
Those costs have not been compared with the quotient norm in L3214 or
the complete charged dual minimum in L3218. No such identification is
used here.

The complete source frontier proves (4) is the full original-source
congruence lattice for the convex examples, after the appropriate fixed
prefix. For the burst examples, only (4) and exact values of the selected
forms are used. In particular their determinant valuations can be much
larger than their divided, actual source precisions.

## Finite results

In the tables below h=bitlength(|A|+|B|) and b=nu-h. The exact surplus
nu-log2(|A|+|B|) belongs to (b,b+1]. All selected forms satisfy (2).

Raw original-image optimization, without the additional odd saturation:

| Source | N=8 | N=16 | N=32 | N=48 |
| --- | ---: | ---: | ---: | ---: |
| P2 D=40 | 198 | 662 | 1923 | 3625 |
| P2 D=80 | 36 | 827 | 2737 | 5074 |

These are two different formal words: D=40 uses initial depth 4,
anchor 24; D=80 uses initial depth 5, anchor 50. The finite forms at
one anchor share its original source. They are not independently
selected integer realizers asserted to make an infinite orbit.

After all odd divisions, with explicit odd lifts back into the image:

| Source | Orders N | Surplus integers b |
| --- | --- | --- |
| P2 D=40 | 8,16,32,48 | 641,1161,2631,4681 |
| P2 D=80 | 8,16,32,48 | 1759,2601,4710,7401 |
| TM anchor 12 | 8,16,24 | 313,697,1211 |
| TM anchor 20 | 8,16,24 | 524,996,1621 |
| TM anchor 40 | 8,16,24 | 1257,1967,2837 |
| Burst block 0 | 24,48 | 71,149 |
| Burst block 4 | 16,32,48 | 25,72,232 |

The raw burst guard is unavailable at block 0, N=24,48. At block 4,
the raw guarded minima give negative surplus at N=16,32 (-200,-154),
and positive surplus 87 at N=48. Formula (4) repairs these finite
limitations. It does not repair rank-one cuts: those need a longer cut.
All 22 retained rank-two cuts have useful finite forms
after this division.

An example of the cutoff distinction is burst block 0, N=48. Its
original image determinant has two-valuation 1592. The selected
primitive form has exact valuation 315 and height bitlength 166.
Reporting precision 1592 after division would be false.

There are 20 raw guarded formal-source forms and 22 forms after odd
saturation. The 42 forms are checked against their original words;
the exact finite minima have the interval certificates described above.
The separate evidence verifier checks 50 minima (including
the eight model minima), 26 odd lifts and both root flags. Twenty-three
formal-source forms have positive rational original roots; all are
retained. None has a positive integer original root or a positive
integer local-bank root. These are author checks, not an independent
examination or tier change.

## Why the index alone still cannot price the guard

For the P2 three-dimensional kernel, the full index theorem gives

    det L=2^P 3^4 R_(N-2).

An elementary pigeonhole argument supplies a nonzero lattice vector of
maximum norm at most sqrt(det L): more than det L integer points in a
square give a collision modulo L. After the fixed prefix and full gcd,
its guaranteed surplus is at least

    (P-4 log2 3-log2 R_(N-2))/2 - C_prefix.               (5)

For fixed D this grows quadratically with N. Formula (5) does not
guarantee nonzero evaluation at the source. A vector with zero
evaluation is entirely allowed in the pigeonhole argument.

Here is an exact positive-pin model with the same index and local
shapes. Fix D=4, g=2, e_g=4, set Q=2^P, R=R_(N-2), and take

    L_model=span_Z{(3^4, R k), (0,RQ)},
    k=3^8 R^(-1) mod Q.

It has determinant Q 3^4 R, dyadic source alpha=-3^4 and three-adic
shape 3^4 Z_3 x Z_3. Under the empty-prefix version of (1), the
positive original source is M=15. Its unrestricted shortest vector
can be an exact zero at 15. Every nonzero primitive form at this
integer satisfies

    nu-log2(|A|+|B|) <= log2 15 < 4.                    (6)

The exact model checks at N=8,16,24,32 capture the zero direction;
the guarded minima have b=3 both before and after odd saturation.
These are synthetic lattices, explicitly not P2 kernel images or
counterexamples to the fixed P2 word. They refute only an inference
from the determinant, local shapes, odd saturation and a short first
vector to an unbounded root-guarded height gain.



## Exact input words

Every block has $d_i$ odd shortcut steps followed by one even step.
For P2, $d_i=d_0+i+\lfloor i/2\rfloor$. The $D=40$ test
has $d_0=4$, anchor 24; the $D=80$ test has $d_0=5$, anchor
50. These are different formal words.
For TM, $d_0=4$ and
$d_{i+1}=d_i+1+\operatorname{popcount}(i)\bmod2$; anchors
12, 20, 40 have depths 22, 34, 64.

The burst word concatenates, for each $i\ge0$, a block of depth
$D_i=16+i$ and then
$\lfloor(3D_i+1-\lceil\sqrt{D_i}\rceil)/4\rfloor$ blocks of
depth one. The designated anchors are the large blocks numbered zero
and four. Its local exponent is exactly

$$
e_k=\sum_{j=1}^k d_{a+j}-k d_a.
$$

No source terms are omitted or restarted. These formal words are
not asserted to be infinite orbits of positive integers.

The evidence reconstructs each complete integer kernel and its full
two-row image basis. It then checks 50 exact maximum-norm minima,
26 odd lifts and 42 formal-source primitive forms. Of the 42 original
rational roots, 23 are positive; all are retained, and none is a
positive integer. No local-bank root is a positive integer either.
The two missing raw guards are verified as missing, then repaired in
the odd-saturated images. An exact minimum in the stated raw lattice
is not a minimum of primitive L1 height or a maximum of divided surplus.

## Remaining source-height link

The source pin in the synthetic lattice proves only that determinant
and local shapes do not price the guard. It is not a P2 image.
The [grouped and analytic controls](controls.md) test two proposed
additional inputs and identify their exact missing source conditions.

The cofinal guarded primitive-height estimate is open on the actual
P2 word, and its extension to one arbitrary H1 orbit is also open.
The same fixed original integer, complete shallow tolls, full gcd and
independently warranted cutoff must be present in that extension.
