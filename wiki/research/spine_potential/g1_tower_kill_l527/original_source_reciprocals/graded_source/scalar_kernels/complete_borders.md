---
name: research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/complete_borders
desc: Whole contact borders, mixed Hasse-jet constraints and a constructive exact-value section with its fixed-source price ceiling.
tags: []
sources: []
created: 2026-10-29T15:02:00Z
updated: 2026-10-29T15:02:00Z
---

# research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/complete_borders

The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/adjustable_contact|adjustable triangular module]] leaves a selected-value price gap. This supporting argument derives exact whole-block corrections in that module, retains the complete normalized jet lattice, and prices one nonzero value section. The estimates have author standing. They do not prove the cofinal H1 supplier.

Use the same fixed source F=(1-z)G-1, C=x0+1 and q=2/3. For deg S_i<=s+i let K_(d,s,N) impose ord_z(sum S_i G^i)>=N, and let J_S(X)=sum 3^(s+i)S_i(q)(1-X)^i. At an actual integer C, J_S(C) is divisible by 2^N. The full coefficient image is denoted I_N; its odd saturation is stated explicitly whenever used. These calculations keep all source rows, coefficients and binary content.

## The exact capped correction across a complete block

Keep d,s and the literal source fixed. Write h=3z-2 and let I_N be the
complete integral image of K_(d,s,N). Suppose S lies in K_(d,s,N), and
let ell=N1-N. Define the full new-row vector

    b_j=[z^(N+j)] sum S_i G^i, 0<=j<ell.

Every other lift of the SAME original polynomial is S-hR, with
R in K_(d,s-1,N). This follows from the entire zero-polynomial kernel,
not from a selected list of null vectors. Put

    r_j=[z^(N+j)] sum R_i G^i, r_-1=0.

The new contact conditions are exactly

    -2 r_j+3 r_(j-1)=b_j,
    r_j=-2^(-j-1) sum_(i=0..j) 3^(j-i)2^i b_i.         (11)

All r_j are integers if and only if

    sum_(i=0..ell-1)3^(ell-1-i)2^i b_i=0 mod 2^ell.    (12)

The final congruence implies each earlier one by reducing it modulo the
corresponding power of two; the remaining factor of three is a unit.
The exact inverse matrix also gives

    ||r||_1 <= ((3/2)^ell-1)||b||_1.                   (13)

This factor is attained by b=(2^ell,0,...,0), whose solution is
r_j=-3^j 2^(ell-j-1). Thus the inverse costs at most
(log2(3)-1)ell bits, rather than an unexplained full-clock allowance.

There is still an ESSENTIAL capped-module condition. Let

    B_(d,s-1,N,ell) = image of K_(d,s-1,N)
                     under its complete next ell source rows.

The same-image repair exists exactly when the vector r in (11) belongs
to this integral lattice. Conditions (12)-(13) alone do not establish it
or bound the auxiliary coefficients of an integral lift. This distinction
survives full rational rank and odd saturation. In the finite tests below,
559 old-kernel basis vectors have integral r but fail this capped condition;
only five of the 944 tested basis vectors admit the full same-image repair.
These are specified finite witnesses, not sampling evidence for a universal
obstruction.

Holding J fixed also holds its actual value and exact valuation fixed.
An increased contact order can certify more of an already existing
valuation, but cannot create new primitive gain in that same polynomial.
Multiplication by 2^k raises raw precision and height together. This kills
the frozen-image version of the proposed supplier, not a construction that
changes the original polynomial while retaining a priced nonzero value class.

## A full-precision counterexample, and the mixed-jet repair

Let I be a full-rank, odd-saturated original image with index 2^a in
Z[X]_(<=d). Choose an integer representative rho of the unchanged source
modulo 2^(a+1); for an actual ordinary source one can use C itself. For
each Hasse derivative define

    e_r=min_(J in I) v2(J^[r](rho)), 0<=r<=d.

Every e_r is finite and at most a, since 2^a X^r lies in I. Translation
to Hasse coefficients is an integral unimodular change of basis. Hence

    sum e_r <= a,
    kappa=a-sum e_r,
    eta_r=J^[r](rho)/2^e_r,

and the ENTIRE normalized jet lattice L has index 2^kappa in Z^(d+1).
Membership in I is exactly the collection of individual divisibilities
together with eta in L. This is an exact complete-image description; no
low-index lattice is presumed to have a short ordinary basis. For a formal
source the residue precision above suffices for these congruences, including
the divisions, since e_r+kappa<=a. The infinite source is not replaced by
the chosen finite integer representative.

The first deciding fixture is the same unit-reset source, with d=s=6.
Between complete odd-ordinal boundaries N=44 and N1=54, the new image has

    a=75, (e_0,...,e_6)=(67,4,1,0,0,0,0), kappa=3.

Its exact mixed-jet constraints, beyond individual divisibility, are

    eta_1=eta_0 mod 2,
    eta_3=2 eta_0+eta_1+eta_2 mod 4.                   (14)

The explicit original polynomial, with coefficients in ascending order,

    J=(-40960,221184,602112,-151552,-512000,94208,638976)

lies in the OLD odd-saturated image and has exact source order 67 and
norm 2260992. It meets EVERY separate new Hasse-jet divisibility. Its
orders are (67,20,13,12,14,12,14), so eta_0 is odd and eta_1 is even.
It therefore fails (14), and is outside the NEW complete image even after
every odd index factor has been removed. Its factor 2^12 is retained and
paid; this multiplication did not improve its primitive gain.

Thus even the full common source precision, supplemented by all separate
derivative valuations, does not supply a literal capped lift. The binary
correlation between normalized derivatives matters. At N1=62 the same
source has e=(78,6,3,2,0,0,0), a=90 and kappa=1, with the remaining relation
eta_4=eta_0+eta_1 mod2. The complete half-clock source at N1=62 has
e=(85,2,2,0,0,0,0), a=97 and kappa=8. Its full mixed-jet matrix is retained
in the executable witness, rather than replaced by the separate exponents.

## Change the image and preserve a genuine nonzero value layer

For an actual fixed positive C and a full odd-saturated image I, let

    I(C)=2^nu Z, nu=e_0,
    I0={J in I:J(C)=0}.

The first nonzero value layer consists of J(C)=2^nu times an odd integer.
A basis of I must contain a vector in that layer: otherwise every basis
value would be divisible by 2^(nu+1). This remains true after any unimodular
coefficient reduction. It is an exact existence statement, with no promised
norm. A zero image ideal has NO such layer.

The complete block index splits exactly. For nested full images I' subset I
and their actual-root lattices I0' subset I0,

    [I:I']=[I0:I0'] [I(C):I'(C)].                       (15)

Map I/I' onto I(C)/I'(C). Its kernel is (I0+I')/I', identified with I0/I0'.
This proves (15) without assuming a split or a cheap section. In the tests
the actual-root lattices were computed integrally and divided by X-C,
then their full determinant indices were compared. At x0=62,C=63,
the N=54 to62 image-index increase is18 bits, split into15 value bits and
3 root-lattice bits. At x0=27,C=28 it is22 bits, split13 and9. Neither
part can be silently assigned to a short nonroot vector.

For d>=1 there is a constructive norm bound that uses the COMPLETE mixed lattice.
Put

    b=kappa+max_(1<=r<=d)e_r.

The lattice L contains 2^kappa Z^(d+1), and therefore

    2^b (X-C) Z[X]_(<=d-1) subset I0.                  (16)

Indeed every nonconstant Hasse coefficient of such a polynomial is
divisible by 2^b, so its normalized coefficient is a multiple of 2^kappa;
its constant Hasse coefficient is zero. The normalized value ideal is Z,
so the first HNF row of L has eta_0=1 and gives an explicit J0 in I with
J0(C)=2^nu. Use the corrections in (16), successively at powers X^k for
k=0,...,d-1, to balance each lower ordinary coefficient within
[-C 2^(b-1), C 2^(b-1)]. The top coefficient is then fixed by J(C)=2^nu.
For the least coefficient l1 norm mu among these exact-value polynomials,

    2^nu/C^d <= mu
      <= 2^nu/C^d + 2^(b-1) (d C+C/(C-1)).             (17)

The lower bound is the integer consumer. For the upper bound, the total
contribution of the lower coefficients to the top one is at most
2^(b-1) C/(C-1), by a finite geometric sum. Every correction lies in the
complete image, not merely a relaxed congruence space. A common coefficient
content of the constructed polynomial divides 2^nu and hence is entirely
binary; its division is debited exactly. No auxiliary lift norm or formal-u
lift is asserted by this original-image construction.

This gives a real, fully priced repair of the selected-value existence
step. It also exhibits its exact failure as a supplier for L527. When
nu-b-(d+1)log2 C-log2 d tends to infinity, the two sides of (17) are
asymptotically equal, and the gain using the exact logarithmic norm,
(nu-log2(mu))/d, approaches log2 C. Binary primitive division preserves
this exact logarithmic gain. Replacing log2(norm) by bit_length(norm)
can lower the certified score by up to 1/d. No score exceeds the
fixed-source ceiling. Small mixed-jet index, cheap
root corrections, and rising first-value precision are all compatible
with this behavior. An additional H1-dependent argument is indispensable.

## Complete finite tests and the controls

The exact test program uses d=s=6 and successive contact boundaries
12,20,27,35,44,54,62,65 on each of the fixed unit-reset source, fixed
half-clock source, ordinary seed62, and ordinary seed27. This is28 complete
block tests. The formal boundaries44 and54 are consecutive literal reset
ordinals; every intervening row and complete even deposit is retained.
Some other intervals subdivide a run, without discarding their rows.

The program verifies the saturated whole kernels, the full image, both
directions of the capped-border membership equivalence, full odd saturation,
normalized jet indices, and the exact first-value section and its price.
Representative finite first-layer gains after primitive division are:

| Source | N1 | Full common precision | Tested first-layer gain |
| --- | ---: | ---: | ---: |
| unit resets | 44 | 55 | 15/2 |
| unit resets | 54 | 67 | 55/6 |
| unit resets | 62 | 78 | 32/3 |
| half-clock resets | 44 | 58 | 8 |
| half-clock resets | 54 | 72 | 10 |
| half-clock resets | 62 | 85 | 23/2 |
| actual x0=62,C=63 | 44 | 58 | 35/6 |
| actual x0=62,C=63 | 54 | 71 | 35/6 |
| actual x0=62,C=63 | 62 | 86 | 35/6 |
| actual x0=27,C=28 | 44 | 52 | 14/3 |
| actual x0=27,C=28 | 54 | 68 | 14/3 |
| actual x0=27,C=28 | 62 | 81 | 14/3 |

These are selected vectors from a unimodular reduction of the COMPLETE
image, not shortest-vector assertions. The exact constructive procedure
in (16)-(17), without LLL, independently attains the same displayed gains
on the six late actual-source entries. Its raw value is exactly 2^nu.
The actual gains remain below log2(63) and log2(28). At N1=65 all four
tested fixed-cap images have rank5, so the full-rank construction stops;
the program does not apply its determinant or first-layer formula there.
There is no all-order normality or infinite ordinary H1 realization claim.

Exact source orders and normalized jets use the complete unchanged word
through their declared residue precision, which can exceed the contact
order. In particular the jet witnesses record a+1 residue bits, and source
order computations extend farther when needed. Omitted source terms are
then binary-negligible at that precision. A zero truncated residue is never
reported as an infinite valuation. Actual zero values and the three cycle
roots are instead established by exact integer or rational evaluation.

For the signed and multiplier controls, replace h by az-2. The exact block
inverse has norm factor ((a/2)^ell-1)/(a-2), attained by the corresponding
integral first-coordinate witness. This was checked at a=3,5 and
ell=1,2,4,8,16,32; it does not distinguish the multipliers. Three whole
contact images at d=s=4,N=15 use G=1/(1-2z),
G=(1+z)/(1-2z^2), and G=(1+z)/(1-8z^2). With their proper coordinates
C=2,-4,4, respectively, every original image vanishes at its original
source. The rank is4, the value ideal is zero, and there is no nonzero
value layer to select. For a=5 the full clearing is
sum (a-2)^(d-j) a^(s+j) S_j(2/a)(1-X)^j. The signed ternary cycle and
positive quinary cycle are therefore retained in the complete contact method itself.
The seed-seven bank control Delta(M)=9(M-7)/4096 is unchanged.

This root control has an all-order algebraic reason. For G=A/B in these
three cases, deg B=1+deg A. Multiplication of sum S_j G^j by B^d gives
a polynomial of degree at most s+d deg B. If N exceeds this bound, contact
forces that numerator to vanish identically, hence J(C)=0. The numerical
cycle checks are instances of this identity, not evidence extrapolated
to a general cycle theorem.

## Remaining selected-value problem

A bounded capped border is not equivalent to a scalar source congruence. Separate Hasse valuations omit actual binary coupling; the full mixed lattice repairs that description. Its constructive first-value section can nevertheless cost essentially 2^nu/C^d. Large precision, a small mixed index and the exact block inverse do not force a gain beyond log2 C.

The open tool is a quantitative literal-H1 estimate for a nonzero normalized-value coset in the complete original coefficient metric, using the mixed-jet relations and a changing degree band. The retained full-reset matrices and fixed-source controls are first fixtures for deriving such an update. No unpriced covering radius is assumed. The full supplier on every hypothetical actual H1 integer source remains equivalent to L527 by the integer consumer and converse vacuity; strict weakening has not been established.

**Current verification record.** These supporting calculations are author-recorded. The [[research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/_index|exact runnable evidence]] regenerates all 28 complete blocks, three cycle images, twelve sharp inverse controls and twelve constructed exact-value sections. It also checks the explicit mixed-jet counterexample independently of an LLL basis choice. Finite tests give neither arbitrary-H1 acquisition nor a cofinal gain.
