---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/price_tests
desc: |
  Complete original-bank pricing tests affine elimination, centering, local factors and nonconstant denominators.
tags: []
sources: []
created: 2026-10-28T18:20:00Z
updated: 2026-10-28T18:20:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/joint_sources/reflection/price_repairs/automatic_blocks/price_tests

***

Use the complete source and bank defined in the [construction](_index.md).
H is the bit length of the integer coefficient 1-norm after full
primitive normalization; V is the exact residual order at the
compatible bank. Every stated value is reproduced by
[the evidence](evidence/_index.md).

## Direct and compact block grids

Normalize Z_(n,L)(3/2,X) primitively to P(X), then form P(1-128M)
and divide its entire content. The two coordinate prices are distinct:

| n,L | source V,H | extra binary content | bank V,H | bank V-H |
|---|---:|---:|---:|---:|
| 8,8 | 7996,10795 | 56 | 7940,10786 | -2846 |
| 12,8 | 25915,36657 | 84 | 25831,36644 | -10813 |

For n=L=4 the source-coordinate margin is -54; its untwisted control
has +28. At n=L=8 the untwisted source margin is -1587. Thus large
stride costs appear independently of the twist. These source prices
are not original-bank price witnesses.

There is also an exact geometric cost comparison. In a carry-free
n by n rectangle with disjoint row and column bit positions, all
n^2 sums a_i+b_j are distinct. Summing their nonnegative integer
values and then applying Cauchy--Schwarz to any matching gives

    sum_i a_i+sum_j b_j >= n(n^2-1)/2,
    sum_i(a_i+b_(pi(i)))^2 >= n(n^2-1)^2/4.

Since p_j=j^2/2+O(j), the raw homogeneous clearing scale is at least
of order n^5. The displayed L3326 divisor has degree of order n^3.
Other factors may exist. This comparison is not an upper bound on
full specialized content or a lower bound on the optimum primitive norm.

The local-series checks use the prime 4324321 and a root of exact
order m. At n=L=8, the uncapped modular multiplicity upper bounds
for m=1,2,3,4,8 are 9,5,2,4,4. At n=16,L=8 the upper bounds
for m=2,4,8 are all 14, compatible with the theorem's lower bound
eight. For each m in {2,3,4,6,8,12,24}, the order is zero at
each of the eight (n,L,offset) triples

    (9,7,0),(17,7,0),(9,3,1),(17,3,16),
    (8,1,1),(8,3,1),(16,1,16),(16,3,16).

Those zeros certify finite nondivisibility. None proves an all-window
or all-stride content bound. Positive modular orders alone prove no
divisibility.

## Affine normalization

Let S_j be the prefix through index j. The new auxiliary
D(X)=det(X-S_(a+Lb)) is affine; this is an entrywise normalization,
not a row-and-column rescaling of Z. L3327 proves its exact
source order R-C and the additional seven-bit bank loss.

| n,L | R | C | source V,H | bank V,H | bank V-H |
|---|---:|---:|---:|---:|---:|
| 4,4 | 404 | 190 | 214,279 | 207,278 | -71 |
| 8,8 | 7076 | 4800 | 2276,3657 | 2269,3656 | -1387 |
| 8,2 | 1194 | 853 | 341,526 | 334,525 | -191 |

The divided odd content has bit lengths 112,1607,668, respectively.
The price failures therefore remain after substantial true content
has been removed. A cofinal norm bound remains open.

## Local block factors do not pass to the full source

For B_L^t=-K_L^t, the exact two-state recurrence in L3326 yields

    B_4^- =2Q^9(Q-1)z(Q^16z^2-4),
    B_8^- =2Q^13(Q-1)z(Q^20z^2+4)
                     *(Q^40z^4-4(Q^4+1)Q^20z^2+16).

At z=1, the displayed factor Q^16-4 does not divide Z_(4,4);
Q^20+4 does not divide Z_(8,8). At Q=3/2,X=0 the exact witnesses are

| full determinant | odd modulus | residue |
|---|---:|---:|
| Z_(4,4) | 42784577 = 3^16-2^18 | 24542383 |
| Z_(8,8) | 3490978705 = 3^20+2^22 | 1542543940 |

Powers of two are units modulo either modulus. A nonzero residue
therefore refutes the proposed factor after all denominator clearing.
The modulus need not be prime.

B^- compares two local states at a common hypothetical boundary,
whose homogeneous contribution has canceled. Actual columns carry
different full w_(Lb) at the same X. A combination carrying a local
factor into a surviving bank form needs its own proof.

## Centered complete pencils

For j<0 define d_j=6+j+tau(-j-1) solely as an auxiliary extension,
and propagate w_j=Q^(-d_j)(w_(j+1)+2^(j+1)) backwards from the
same w_0=X-1. No negative-time positive orbit is asserted. Clear
all rational coefficients, including every power of two and three,
after substituting X=1-128M into det(w_(a0+a+Lb)).

| n,L,a0 | bank V | bank H | V-H |
|---|---:|---:|---:|
| 4,4,0 | 438 | 515 | -77 |
| 4,4,-8 | 104 | 179 | -75 |
| 4,4,-12 | 44 | 146 | -102 |
| 8,8,-8 | 5627 | 7597 | -1970 |
| 8,8,-32 | 1413 | 2591 | -1178 |

The centered cost is lower in several cases but remains unpaid.
The evidence verifies both recurrence directions, checks an extra
determinant outside the interpolation nodes, and recomputes the
original bank to certified dyadic precision. No asymptotic failure
or nonvanishing formula is inferred for this extension.

## Nonconstant Padé denominators of the whole source

For F(q)=sum_j 2^j q^p_j, choose deg A,deg B<=n so that the
coefficient of q^k in BF is zero for n<k<=2n, and let A be the
degree-n truncation of BF.
Remove the full polynomial gcd, specialize q=2/a, and price the
complete affine form B(2/a)(1-128M)-A(2/a). Every coefficient
denominator and the actual integer gcd are retained before pricing.

| tape,multiplier,n | formal contact | bank V | bank H | V-H |
|---|---:|---:|---:|---:|
| Thue,3,32 | 65 | 66 | 57 | 9 |
| Thue,3,64 | 129 | 133 | 138 | -5 |
| Thue,3,128 | 257 | 266 | 353 | -87 |
| plain,3,64 | 129 | 135 | 123 | 12 |
| Thue,5,32 | 65 | 66 | 80 | -14 |

Each tested formal coefficient kernel is one-dimensional. Every
displayed bank pair has same-sign coordinates. At Thue n=32 the
primitive positive pair is exactly

    (u,v)=(114275593490104989,169659742954853).

Its value at the compatible bank has order 66, and u+v has bit
length 57. This finite saving does not give an unbounded family or
prove irrationality. The claim of a positive margin at every doubled
order is false at n=64; another subsequence or bidegree remains open.
Formal contact alone does not bound the primitive ordinary norm.

Source sign reversal replaces M by -M and u by -u, preserving the
residual and norm. The multiplier-five test loses its margin. Scalar
primitive division preserves every root. Bounded-depth cyclic controls
do not satisfy this increasing-depth tape; no admissible cyclic bank
is excluded by dropping a root or by identifying a formal seed with
an ordinary integer.
