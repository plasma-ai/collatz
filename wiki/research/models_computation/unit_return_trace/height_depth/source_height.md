---
name: research/models_computation/unit_return_trace/height_depth/source_height
title: "Source-height tails and genuine upper returns"
desc: "A contracting coefficient remainder on a growing ladder, with its open finite-source term and retained controls."
created: "2026-10-28T00:06:08Z"
updated: 2026-10-28T00:12:00Z
---

# Source-height tails and genuine upper returns

***

Use T(n)=oddpart(3n+1) on positive odd integers and set

    s=log_2(3), R=6/3^s, u=3076/3075, rho=R*u^(-s).
    w_k(n)=6^k/3^A=R^k*(3^k/2^A)^s,
    h_k(y)=sum_{T^k(n)=y}w_k(n).

Here A is the sum of the exact dyadic valuations along the complete word.
GAP 1* denotes the light-subsequence claim L8138, and G-L the prescribed
finite-source ladder claim L8144. All closed results have author standing.

## 4. Repair: a finite coefficient with a proved source-height tail

This construction is valid without knowing whether y is periodic.

For odd B>=1 define

    H_(k,B)(y) = sum_{1<=n<=B, n odd, T^k n=y} w_k(n).

The whole forward word of each retained source is literal. Its maximum can
exceed B: this is a SOURCE-height cutoff, not a graph confined below B.

By the affine identity and uniqueness at a fixed depth,

    0 <= h_k(y)-H_(k,B)(y)
       <= R^k y^s sum_{n>B, n odd} n^(-s)
       <= R^k y^s B^(1-s)/(2(s-1)).                 (1)

The last inequality follows by integrating the decreasing function
(B+2x)^(-s) from 0 to infinity. Hence

    h_k(y)/rho^k <= H_(k,B)(y)/rho^k + E_(k,B)(y),
    E_(k,B)(y) = u^(sk) y^s B^(1-s)/(2(s-1)).       (2)

This supplies a certified bound on the FULL coefficient, not an equality
between the symbolic trace and a confined-height trace. It does not require
an infinite Green sum to converge. Finite-source evaluation together with
this tail is a distinct option from the three particular objects listed in
the alternatives of a full Green series, a confined-height graph, and a critical-rate sum; that list was not an exhaustiveness theorem.

### First test and precise limitations

All odd sources up to B=255,1023,4095,16383 were followed with exact integer
edges. The largest actual odd heights are respectively
4373,83501,425645,9038141. These upper excursions were retained, not reduced
to source labels or silently clipped.

For y=19 at B=16383 the last first hit is at depth 77; for y=25 it is at
depth 39. Their finite-source terms vanish at greater depths. Exact rational
power comparisons prove

    h_78(19)/rho^78 < 17/50,
    h_40(25)/rho^40 < 51/100,
    h_2000(19)/rho^2000 < 9/10,
    h_1000(25)/rho^1000 < 83/100.

The deep bounds use 19/12<s<8/5, certified by 2^19<3^12 and 2^8>3^5.
The program raises both rational exponent bounds to integer powers; no
floating-point comparison certifies them. In particular these checks do not
require a table of 3^2000 residues.

At B=16383, using the first empty depth of the corresponding source term,
the diagnostic tail bounds for y=1025,1027,3077 are approximately
178,174,1037. Those are not small enough. No light-depth certificate for the
unresolved target range follows from these cutoffs, and the bounds for 19 and
25 do not discharge the target gap.

## 5. A tested height/depth ladder and its open input

Set

    B_j = 256*2^j-1,
    k_j = 128+512j.

Since B_(j+1)>2B_j and 2^(1-s)=2/3, equation (2) gives

    E_(k_(j+1),B_(j+1))(y) / E_(k_j,B_j)(y)
       < (2/3) u^(512s) < 7/8.                    (3)

The last comparison is exact: s<8/5 and

    16^5 * 3076^4096 < 21^5 * 3075^4096.

Thus the tail decreases geometrically on this ladder at EVERY fixed positive
integer y. More generally an increment d in depth is permitted when
(2/3)u^(ds)<1; 512 is a convenient certified choice, not a special property
of the dynamics.

The remaining proposed input is

    [G-L] For every positive odd y>=1025 prime to 3,
          H_(k_j,B_j)(y)/rho^(k_j) -> 0.            (4)

Then (2)–(3) prove GAP 1* along k_j and hence L526. The stronger sufficient
condition H_(k_j,B_j)(y)=0 eventually is also testable. Neither (4) nor its
zero version is proved. They are at least as strong as L526 through the
displayed argument, not keystones. GAP 1* by itself is not asserted to imply
decay on this prescribed ladder.

The finite test at the four requested heights gives:

| j | B_j | k_j | largest odd stopping time of checked sources |
| --- | ---: | ---: | ---: |
| 0 | 255 | 128 | 46 |
| 2 | 1023 | 1152 | 65 |
| 4 | 4095 | 2176 | 87 |
| 6 | 16383 | 3200 | 101 |

At each row H_(k_j,B_j)(y)=0 for y=19,25,31,1025,1027,3077, checked exactly.
This is finite calibration, not an extrapolation to (4). The source-height
and actual maximum-height figures are recorded separately.

### First attempted refinement: the upper-return term cannot be discarded

Write

    K_(ell,B')(z) = sum_{n<=B', T^ell n=z} w_ell(n).

The exact composition law is

```text
H_(k+ell,B')(y)
  = sum_{z<=B} K_(ell,B')(z) w_k(z) 1_{T^k z=y}
    + sum_{z>B} K_(ell,B')(z) w_k(z) 1_{T^k z=y}.   (5)
```

The second sum is a real upper-return contribution. For B'=2B+1,
ell=2,k=4, the identity is checked for every endpoint at each of the four
heights. At B=255 an exact positive upper-return witness is

    119 -> 179 -> 269 -> 101 -> 19 -> 29 -> 11.

The dyadic valuations are (1,1,3,4,1,3), the intermediate source at the split
is 269>B, and the whole word contributes 64/2187. It starts below B and ends
below B. Discarding the upper term is therefore false even for genuine
positive integer dyadic paths. The other three heights also have retained
positive upper-return witnesses, with their full maximum heights.

The proposed simpler containment T^512({odd n<=2B+1}) subset {odd n<=B}
is false on a genuine dyadic family. For L=512 take

    B=2^L-1,  n=2^(L+1)-1,
    T^j(n)=3^j 2^(L+1-j)-1   (0<=j<=L).

Every valuation in these L steps is exactly 1, and T^L(n)=2*3^L-1>B.
This B is itself B_504 on the ladder. The example refutes the local
containment repair; it does NOT refute (4), which concerns a fixed later
endpoint and allows excursions.

Post-mortem: the tail contraction is constructed, while the arithmetic
finite-source/upper-return estimate is missing. A finite-source term is not
known to be small merely because its domain is finite, because its depth and
source domain both grow. Critical summability, dominated convergence without
a dominating estimate, or the [[research/models_computation/unit_return_trace/height_depth/rates|disjoint-source argument]] do not
justify (4). The polynomial-label model also defeats that reduced inference.

## 6. Controls and corrections to blanket statements

The exact cycle factors are recomputed from the profile equations and the
residue measure, with h_(k+r)>=W h_k checked at the available depths.

| control | density digit law | r,A | W |
| --- | --- | --- | --- |
| terminal, valuation (2) | 2/3^a | 1,2 | 2/3 |
| rational 19/5 | 2/3^a | 3,5 | 8/9 |
| rational 5/7 | 2/3^a | 2,4 | 4/9 |
| minus-three 5,7 | 2/3^a, negated argument | 2,3 | 4/3 |
| minus-three 17 cycle | 2/3^a, negated argument | 7,11 | 128/81 |
| either plus-five cycle | 2/3^a | 3,7 | 1000/2187 |
| either plus-five cycle | 4/5^a | 3,7 | 64/625 |

The rational unit-input denominators remain 5 and 7. Their cycle phases are
not integer sources in H_(k,B). In a denominator-5 or denominator-7 source
lattice, their phase sources persist on the ladder exactly as they should.
One may not identify those lifted sources with the original unit lattice.

A blanket extension of the light-depth assertion to all the controls is invalid. The fixed rho in this account belongs to plus three above
1025. The two small rational cycle factors are below rho^r and do not by
themselves refute that light-depth bound. The plus-five density coefficients
at positive integers are light at this same rho even though plus-five has
cycles: with digit law 2/3^a its critical rate is

    R_5 = 10/5^s < 1.

The source packing bound gives h_k<=C_y R_5^k. For digit law 4/5^a the
critical rate is 20/5^(log_2 5)<1 as well. One must use the corresponding
multiplier-specific cycle rate and an applicable finite-exception cut when
transferring an implication; the production-three rho cannot be transferred.
The direct literal zero-source test fails on both plus-five cycles at all
four ladder rows, as it must.

For minus three the affine constant has the opposite sign. The step
alpha n<=y used in (1) fails; the two retained minus cycles have critical
lap slopes 9/8 and 2187/2048, greater than one. They are not counterexamples
to the plus-sign tail proof, and no extension to that sign is claimed.

For rational input the full residue series need not be a sum of positive
paths. The exact legal branches

    5/7 --a=1--> 1/7 --a=2--> -1/7

cross zero. Thus even a fixed-denominator lattice tail cannot be inserted
into (1) for the unrestricted rational residue measure. The large 306-phase
rational cycle remains wholly above 1025 and nonintegral; its own word has
W>(21/20)^306, and the cycle lower-bound argument gives its all-depth
heaviness at rho as well. Positive real height alone is not the separator.

For the threshold-ten map, 103->31 uses 3*103+1=10*31. Its actual nine-cycle
is retained in the ladder test, with a nonzero finite-source term at each
row. The genuine dyadic operator instead sends 103 to 155. The 3-adic
dyadic convolution does not represent the threshold-ten edge. Also that
control meets the low finite-exception range, so the plus-three exception
certificate would fail if its edge were restored. Neither discrepancy can
be hidden by carrying over the plus-three rho or by dropping the edge.



[[research/models_computation/unit_return_trace/height_depth/evidence/_index|The evidence retains exact witnesses and separates diagnostics from certificates]].
