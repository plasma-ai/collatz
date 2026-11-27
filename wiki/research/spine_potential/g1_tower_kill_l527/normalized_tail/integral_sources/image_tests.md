---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/image_tests
desc: |
  Actual-image and scalar-grid finite comparisons, with source costs and limits of extrapolation.
tags: []
sources: []
created: 2026-10-27T09:00:00Z
updated: 2026-10-27T09:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/image_tests

***

These exact finite tests compare actual evaluated images with source-basis
bounds. All reported logarithms are descriptive, and no finite trend is a
cofinal theorem. The [logical-scope argument](logical_scope.md) gives the
Dirichlet containment and its precise limits. A source can introduce extra
anisotropy; neither a negative source-basis bound nor Dirichlet containment
refutes a stronger construction in the actual image.

## Smaller images and their original coefficient sources

Use L3295's source, full image normalization, exact smaller-source shift
and scalar. The table gives binary logarithms of the one-norm minima,
the odd image index I, and the margins obtained from the actual image
(m_J), its Dirichlet superlattice (m_D), the whole returned source basis
(m_S), or an operator bound (m_T). The latter two are sufficient
source constructions, not upper bounds on the optimum.

| n,r,k | image | V | log2 I | lambda_1, lambda_2 | D_V minima | m_J | m_D | m_S | m_T |
|---|---|---|---|---|---|---|---|---|---|
| 20,10,0 | smaller | 161 | 43 | 101, 104 | 80, 83 | 57.2 | 78.6 | -10.3 | -10.4 |
| 30,15,0 | smaller | 255 | 70 | 163, 163 | 126, 131 | 92.1 | 124.7 | -61.9 | -61.9 |
| 40,20,0 | smaller | 361 | 97 | 229, 230 | 178, 184 | 131.2 | 177.6 | -122.4 | -122.4 |
| 20,10,2 | smaller | 268 | 99 | 184, 184 | 135, 135 | 84.4 | 133.3 | -18.9 | -19.1 |
| 30,15,2 | smaller | 392 | 125 | 259, 259 | 195, 198 | 133.3 | 194.3 | -72.3 | -72.3 |
| 40,20,4 | smaller | 715 | 240 | 478, 478 | 358, 359 | 237.5 | 356.6 | -158.3 | -158.3 |
| 20,10,0 | projection | 111 | 27 | 70, 70 | 56, 56 | 41.6 | 55.2 | -15.9 | -23.1 |
| 40,20,0 | projection | 283 | 85 | 184, 185 | 142, 142 | 98.8 | 141.1 | -125.9 | -141.5 |

The retained helper uses exact two-dimensional reduction and a finite
enumeration justified by its coordinate bounds. At these cuts the image
is balanced, while its whole-source basis certificates are negative.
This separates the finite image improvement from its missing cofinal
construction. A bank approximation alone does not characterize arbitrary
source-image thinness.

## Persistent defects with the full initial weight

Use d_i=2+i, the tape with d_2 replaced by 3, and the persistent tape
d_i=2+i+(popcount(i) mod 2), all with d_0=2. The complete integer kernel
has deg Q<=n, deg P<=n-1 and K order constraints. Evaluation at 1 retains
the initial weight 3^d_0. An irregular tape has no given functional equation
identifying its two shifted approximation sources, so this is the literal
single-point construction, not an assumed adjacent-image transfer.

| tape | n | K | rank | V | log2 I | m_J | m_D | m_S | diagonal (K=n) margin |
|---|---|---|---|---|---|---|---|---|---|
| ramp | 16 | 12 | 5 | 294 | 129 | 82.2 | 144.0 | -63.9 | 37.4 |
| ramp | 24 | 18 | 7 | 603 | 292 | 155.0 | 298.1 | -172.5 | 48.3 |
| ramp | 24 | 23 | 2 | 943 | 400 | 270.9 | 469.1 | 10.2 | 48.3 |
| one defect | 16 | 12 | 5 | 293 | 95 | 98.6 | 144.3 | -109.4 | -316.5 |
| one defect | 24 | 18 | 7 | 602 | 235 | 183.0 | 298.8 | -268.0 | -783.9 |
| persistent | 12 | 9 | 4 | 185 | 18 | 81.3 | 89.6 | -61.4 | -417.2 |
| persistent | 16 | 12 | 5 | 300 | 26 | 136.8 | 148.2 | -127.4 | -1013.6 |
| persistent | 20 | 15 | 6 | 443 | 37 | 202.6 | 219.0 | -212.8 | -2051.1 |
| persistent | 24 | 18 | 7 | 612 | 48 | 281.8 | 302.6 | -322.1 | -3577.2 |
| persistent | 24 | 23 | 2 | 952 | 3611 | -1329.8 | 474.0 | -1573.9 | -3577.2 |

Positive finite image margins here do not imply a source coefficient bound.
The large index at K=n-1 is an actual constraint of that near-diagonal
source. It does not rule out a different defect-adapted source.

## Scalar mixed grids and geometric modifications

For the four-phase uniform grid, after dividing all actual coefficient
content, the exact values are:

| n | V | H (actual primitive) | V-H |
|---|---|---|---|
| 24 | 21200 | 19876 | 1324 |
| 28 | 32928 | 31156 | 1772 |
| 32 | 48320 | 46053 | 2267 |
| 36 | 67872 | 65046 | 2826 |
| 40 | 92080 | 88655 | 3425 |

These five points fit V=(31/24)n^3+6n^2-(14/3)n exactly. A cubic fit to
the primitive height has leading coefficient about 1.3001, and the fitted
margin coefficient is about -0.0084. This is not a negative asymptotic
theorem or a ceiling on further content; it only describes the observed
orders. No change of behavior beyond the tested range is excluded.

At n=16,24,32, steps (row,column)=(1,3),(1,5),(1,8) give respective
margin triples (-668,-2602,-6593), (-2139,-7862,-19312),
(-2519,-9678,-24385); (2,4) gives (96,-463,-1948). At n=32, start
shifts 0,1,2,3,4,16 give 2267,2231,2186,2123,2054,1064. The periodic
column offsets (0,1), (0,0,1,1), (0,2), (0,1,2,3), (0,-1),
(0,0,0,1) are negative at each of 16,24,32; at 32 the margins are
-6808,-7228,-6929,-12680,-6632,-5652. Uniform spacing is preferable
within this tested set, not among every possible determinant.

The three-phase and five-phase comparison grids are also retained as exact
input cases. Their finite fitted height coefficients are approximately
1.05607 and 1.56142. The five-phase margins at n=20,25,30,35,40 are
130,-147,-775,-1782,-3328. No fitted coefficient is used as a premise.

The [evidence entry point](evidence/_index.md) reconstructs the grid
polynomials from their exact case specifications. A new attack would need
a stronger estimate or a different combination, not an extrapolation of
these numbers. The source-character and degree-update attempts on the
[argument page](_index.md) retain such a different open quantitative link.
