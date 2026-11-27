---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry
desc: Complete cross sections, joint coefficient and image metrics, and odd-ray lifts repair finite selection while leaving H1 acquisition open.
tags: []
sources: []
created: 2026-10-29T17:37:42Z
updated: 2026-10-29T19:56:01Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/geometry

***

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/_index|whole
argument]] needs a cheap nonroot contact with increasing complete primitive
price at cofinal cuts of one hypothetical H1 orbit. The constructions here
repair the finite selection problem: retain all cross-polynomial directions,
price coefficients and original images together, and allow odd image
multiples before coefficient reduction. The remaining source-conditioned
estimate is open. All results have author standing.

## Complete cross coordinates

Use grade delta(Q,R)=max(deg Q,deg R+1). Suppose q,r are coprime integral
polynomials, q(0)!=0, and qF-r=z^m J with J(0)!=0. A rational contact V
through order N with q V_R-r V_Q=-z^m gives, with ell=N-m,

    B0=z^ell(q,r), U=-P V+K B0,
    P=(q U_R-r U_Q)/z^m.

[[theory/g1_tower/L12383_complete_cross_section/_index|L12383 proves that
these are unique polynomial coordinates for every rational contact]].
For integral U, P is integral. Below the grade of B0 the leading-component
division section T(P) is unique. Grade equations and coefficient
integrality congruences on P recover the entire integral contact lattice.
Restricting P to constants, separately bounding the two summands' grades,
or clearing all possible P by one denominator can discard valid outputs.

The retained complete growing-boundary fixtures have:

| Depth | Local grade/order | m, ell | Cross variables | Integral rank | Effective congruences | Section denominator bits |
|---:|---|---|---:|---:|---:|---:|
| 10 | 23/43 | 38, 5 | 4 | 4 | 7 | 34 |
| 16 | 35/67 | 60, 7 | 6 | 4 | 6 | 72 |
| 24 | 50/97 | 88, 9 | 7 | 4 | 9 | 116 |

The section and the direct integer contact kernel have identical full
coefficient HNF. All nine retained selections reconstruct exactly. In
the three maximal-prefix ternary selections, (deg P,deg K) equals
(3,2),(5,4),(6,5). Summand grades 26,42,59 cancel to 23,35,50, respectively.
Their complete original norm bit lengths are 36,52,73, with actual/common-floor
bit margins 37/9,39/9,39/7. Rational degree reduction alone gives basis
grades (22,22),(34,34),(49,49), but the respective primitive basis norm
bit lengths are (41,49),(94,97),(155,169). It supplies no cheap integral basis.

## Actual image selection and its coefficient cost

For original image (a,b), value aC+b!=0 and g=gcd(a,b), define

    actual margin = v2(aC+b)-v2(g)-bit_length((|a|+|b|)/g),
    common-floor margin = G-v2(g)-bit_length((|a|+|b|)/g).

G is the stated complete original value floor, not any extra precision
of the selected direction. A norm bit length b means norm strictly below
2^b. Polynomial content, complete image content, and the local image's
common content are separately computed.

Selecting in the actual odd-saturated image, lifting into the full family
and reducing in the zero-image coefficient kernel gives:

| Depth | Actual/common-floor margins | Complete norm bits | Complete image content |
|---:|---|---:|---|
| 10 | 38/31 | 37 | 3^12 |
| 16 | 50/44 | 63 | 3^11 |
| 24 | 70/59 | 95 | 3^17 |

These polynomial pairs are primitive. The three actual odd-saturated image
indices are 2^72,2^100,2^134. Their maximal common value precisions are
also 72,100,134, so inclusion and equality of indices prove equality with
the corresponding residue lattices in these three cases. The model floors
used above remain 68,94,126. This equality is checked, not assumed for other
sources: [[theory/g1_tower/L12377_strict_contact_image/_index|the seed-62
phase counterexample]] still has b+63a=2^20 a modulo 2^21 and omits (1,-63).

Actual-price selection gives margins 42/29 and 53/41 at depths 10 and 16,
with norms of 37 and 62 bits. Further binary filtering at depth24 gives
83/42 with 94 norm bits and 82/42 with 92 norm bits. These finite witnesses
are not optimality claims. Each depth uses its own positive integer source.

On literal seed65534, grade20/order37, the minimal-image construction
attains actual margin15 with 75 norm bits. A filtered-image construction
uses 73 norm bits. Yet [[theory/g1_tower/L12376_literal_filtered_quotient_witness/_index|L12376's
different contact]] has the same margin and norm below 2^50. Optimizing the
image first leaves a substantial coefficient-lift problem.

## Joint coefficient and image reduction

Retain the complete original coefficient rows and image rows of the full
family. Normalize the common local image gcd g0. In
[[theory/g1_tower/L12381_prefix_ternary_strata/_index|L12381's notation]],
impose the exact affine class

    f.t=0 mod 3^(s+r), a.t=3^s mod 3^(s+1),
    nu.t=2^j mod 2^(j+1), 0<=r<=a_prefix.

Both the class and its full-rank difference lattice have complete image
divisible by d_o=odd(g0)3^(s+r). Embed a coefficient row U as
(w_c U,w_i I(U)/d_o), with positive integer weights. If b_i* are the
Gram--Schmidt vectors of any full difference basis, set
R^2=(1/4)sum ||b_i*||_2^2. [[theory/g1_tower/L12384_selected_metric_rounding/_index|L12384's
rounding theorem]] simultaneously gives

    ||U||_1 <= floor sqrt(D R^2/w_c^2),
    ||I(U)||_1/d_o <= B=floor sqrt(2 R^2/w_i^2).

For the exact raw value valuation V fixed by the class, its actual primitive
margin is at least V-bit_length(B); the common-floor counterpart is at
least G-bit_length(B). The coefficient embedding is injective and the affine
target lies in the same real span as the difference lattice. Rank alone
does not bound the measured radius.

Exact reduction, followed by small adjacent translates and separate formal
content reduction, yields these retained contacts:

| Source | Actual/common-floor margins | Complete norm bits | Raw (r,s,j,w) |
|---|---|---:|---|
| Literal65534 | 15/-19 | 50 | (0,1,24,-16) |
| Wide depth24 | 40/32 | 72 | (15,1,0,-32) |
| Wide depth24 | 72/37 | 82 | (15,1,28,-16) |
| Wide depth24 | 80/40 | 88 | (15,1,32,-8) |

Here w_c=2^max(0,-w), w_i=2^max(0,w). The literal norm is
683838869290304, its final formal content is one, and its image content
is 39. Its raw formal content was two; the final contact and common-floor
price are checked again after division. Formal division can leave the raw
integral affine class or transported local subfamily; the resulting pair
is checked as a complete original contact. The wide 72-bit norm is
4435360935904923036452 and its image content is 94788879642. It improves
both prices and the coefficient norm of the retained 73-bit contact.

The radius bound alone certifies literal actual margin15 with norm below
2^57 for (r,s,j,w)=(0,1,24,-8). It certifies wide actual margin81 with norm
below 2^104 for (15,1,32,16), and actual/common-floor margins at least65/57
with norm below 2^104 for (15,1,0,32). These are exact finite certificates;
no asymptotic radius estimate is supplied.

## Odd image rays and exact coefficient obstructions

Fix primitive direction v with v_1 C+v_0!=0. In a declared full family L,
let h be its smallest positive image scale, I(U0)=hv, and K=ker I. Then

    {U in L:I(U) in Qv}=K+Z U0,
    {U in L:I(U)=qhv, q odd}=U0+(K+2Z U0).

[[theory/g1_tower/L12385_odd_image_ray_lifts/_index|L12385 proves these full
ray identities and their price invariances]]. Odd scaling costs no common
binary precision and can add image content without adding polynomial
content. It therefore enlarges the coefficient search at fixed primitive
price.

| Direction | Minimal-image lift bits | Odd-ray lift bits | Actual/common-floor margins | Odd multiplier |
|---|---:|---:|---|---:|
| Literal image selection | 75 | 58 | 15/4 | -17691450475 |
| Literal filtered image | 73 | 61 | 15/-3 | -1134306173 |
| Wide depth24 guaranteed image | 95 | 83 | 70/59 | -235712799 |

The minimal scales are 6,3,129140163. Every displayed odd-ray pair has
formal content one. Exact rank-two closest-vector enumeration proves that
every lift of each minimal image has Euclidean norm greater than
2^73,2^71,2^92, respectively. Thus an untested correction of the minimal
image cannot achieve the corresponding odd-ray norm. The continuous
quadratic lower bound alone is too weak; the integer kernel coset matters.

Exact rank-three enumeration over each entire ray, excluding zero image,
gives l1 lower bounds 2^55,2^57,2^79. These are consequences of Euclidean
minima, not l1 optimality claims. The two literal families are the entire
grade20/order37 contact lattice. The wide family is precisely the complete
transport of the local grade50/order97 lattice, not the entire original
grade65/order112 lattice. In particular, the literal 50-bit joint contact
must change the primitive direction.

The wide 83-bit output pulls back and reconstructs with deg P=6,deg K=5,
m=88,ell=9. Its two grade59 terms cancel to grade50 in all nine excess
layers. Complete prefix transport gives original grade65/order112. Its
normalized ternary/binary class is (s,r,j)=(3,15,3): odd scaling can change
the ternary stratum, so it must be recomputed.

## Complete borders and the unresolved implication

A fixed primitive ray has the fixed actual price
v2(v_1 C+v_0)-bit_length(|v_1|+|v_0|). Neither later contact extension nor
odd rescaling increases it on the same C. The next construction must permit
changing directions, as well as coefficient corrections.

Complete fixed-grade continuation tests keep one integer and its cut fixed:
on literal65534, h changes from 6 at order37 to 3072 at order38, then has
further index 93058569425687780239113373487473179260 at order39. Its binary
index valuation is two. At order40 the selected ray is absent from the
rank-one image. For the wide depth24 source, h=129140163 at orders97 and98;
order99 has odd index 14275467275609144979705158320809250959225120557;
at order100 the ray is absent. Both final images still have nonzero values.
These refute loss-free continuation of the particular fixed rays. Neither
finite trajectory is an H1 source, and changing grade or direction is allowed
by the target problem.

The missing input is a consequence of the full eventual H1 hypothesis that
supplies cofinal changing nonroot image directions and controls their whole
coefficient lifts at those same cuts. The joint certificate needs an estimate
for its actual Gram data; the odd-ray construction needs an estimate for the
actual affine coset and separate improvement of primitive price. Full rank,
local depths, minimal image scales and exact reduction supply neither estimate.
The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/source_controls|complete-prefix
bank controls]] prevent replacing eventual H1 by two local depth conditions.

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/block_phases|Complete
block selection]] combines these border equations with changing-direction
joint classes, grade growth and removal of inherited shifts. The literal
and wide sequences have finite improving lifts, while frozen jets can be
incompatible with their full mixed classes. Entire deep-anchor blocks can
also lose the old correction lattice. Fresh grades repair the tested
failure, and the next obligation is an eventual-H1 estimate for the adaptive
grade window and its full integral phase. The fixed-C integer ceiling is
the final contradiction consumer. The separate calibrated gap stays open.

The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|exact
evidence contract]] retains every coefficient, original source, complete
image and finite minimum needed here. Signed and quinary cycle roots,
Delta(M)=9(M-7)/4096, the inflated-relation cancellation, and the negative
multiplier-five pre-lattice margin remain controls. The polynomial-module
and lattice identities are multiplier-independent; only a source-specific
estimate and the positive integer consumer could settle L527.
