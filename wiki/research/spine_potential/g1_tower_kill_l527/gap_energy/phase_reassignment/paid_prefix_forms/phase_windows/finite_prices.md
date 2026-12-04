---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/finite_prices
desc: Exact finite comparisons of coefficient, evaluated, positive-cone, adjacent-phase and full-window objectives.
tags: []
sources: []
created: 2026-10-28T18:35:00Z
updated: 2026-10-28T18:35:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/phase_windows/finite_prices

***

All displayed logarithms are rounded diagnostics of exact rational data.
Each form retains its polynomial lift, coefficient denominators, full gcd,
endpoint and finite residual. LLL outputs are candidates. Only the
positive-cone minimum is an exact optimum, for its specified modulus.
Every path has its own fixed source throughout; sources for distinct
finite paths are not identified.

## Coefficient and evaluated images

The coefficient grids use n in {4,8,12,16,20,24}, distinct
r in {floor(n/2),floor(2n/3),n}, and m in {n,3n/2,2n}: 51 cases.
A second grid refunds each column's compulsory gcd in the reduction metric,
then restores it before pricing. The fourteen-case extension is exactly
n=32 with r in {16,21,32}, m in {32,48,64}; n=48,r=24,m in {48,72,96};
and n=48,r=32,m in {48,72}. No degree-64 grid is claimed.

| n,r,m | Coefficient candidate V | Height bits | Paid gain |
| --- | ---: | ---: | ---: |
| 8,5,8 | 226 | 203 | 23.126160 |
| 12,8,12 | 407 | 379 | 28.239096 |
| 16,10,16 | 559 | 545 | 14.909392 |
| 20,13,20 | 743 | 736 | 7.973325 |
| 24,16,24 | 954 | 945 | 9.033909 |
| 32,21,32 | 1370 | 1410 | -39.771659 |
| 48,32,48 | 2450 | 2616 | -165.930610 |

At n=12,r=8 the compulsory outside factor 13 in columns 5,6,7 is retained.
The column-metric repair changes the n=16 gain to 18.232090 and the n=24
gain to 4.671537. Its different choices can move cost between coordinates.
All 116 selected best candidates in the two grids and the extension have
distinct endpoint and residual valuations in the retained calculation.
The negative-toll n=12 and n=24 cases have the same gains as positive toll;
the corresponding multiplier-five gains are -150.390499 and -430.820200.

Reducing the evaluated image instead gives selected gains 455.8243 at n=24
and 653.0411 at n=32. The normalized rank-two image determinants are:

| n,r,m | v2 of determinant | Odd factor |
| --- | ---: | ---: |
| 8,5,8 | 247 | 5 |
| 12,8,12 | 408 | 247 |
| 16,10,16 | 556 | 52117 |
| 24,16,24 | 952 | 17997098048839 |
| 32,21,32 | 1367 | 20019922827436320513725 |

These finite improvements disprove any inference that the negative
coefficient-LLL values are intrinsic optimal prices.

## Positive coefficients

The exact least-height positive congruence pair, lifted to a polynomial
and replayed on the same source, gives:

| n,r,m | Primitive V | Height bits | Paid gain |
| --- | ---: | ---: | ---: |
| 8,5,8 | 247 | 124 | 123.290594 |
| 12,8,12 | 408 | 206 | 202.993943 |
| 16,10,16 | 559 | 279 | 280.061343 |
| 24,16,24 | 953 | 476 | 477.149503 |
| 32,21,32 | 1373 | 684 | 689.461456 |

Extra residual valuation can improve the paid gain beyond the optimizer's
target modulus. The n=12 negative-toll gain is 205.086207 and the
multiplier-five gain is 204.308133. These are exact finite constructions
with rounded gains, not an asymptotic separation of the control maps.

## Paying the next phase

Simply reusing the positive-cone polynomial at z and tz is costly:

| n,r,m | First-phase gain | Connected second-phase gain |
| --- | ---: | ---: |
| 12,8,12 | 202.993943 | -1660.324977 |
| 24,16,24 | 477.149503 | -2219.928011 |

Joint reduction of the four evaluated coefficients gives a first retained
pair with gains (189.266454,174.566848) at n=12 and
(451.573944,431.254320) at n=24. All four retained candidate pairs in
each case have nonzero determinant. The negative-toll test has the same
heights; the n=12 multiplier-five first pair has gains
(185.580117,143.090537). Every connector and both residuals are paid.
A cheap isolated phase is therefore not the right optimization target.

## A selected pair and the guaranteed window are different prices

For J=n-r+2, the unweighted full-window candidates have best pair gains
23.9026,43.0805,64.8232,49.3630,10.1818 at n=8,12,24,32,48
with r=floor(2n/3),m=n. These are finite chosen pairs, not a uniform theorem.

Valuation weighting using a single common gcd gives stronger selected
phase-zero/phase-one pairs:

| n,r,m | Best retained pair gain | Certified integer lower gain |
| --- | ---: | ---: |
| 12,8,12 | 86.440557 | 86 |
| 24,16,24 | 269.264268 | 269 |
| 32,21,32 | 408.749736 | 408 |
| 48,32,48 | 754.852923 | 754 |

Every pair has nonzero determinant. The integer certificate checks
M_j<2^(V_j-L) for both forms, without trusting rounded logarithms.
The last construction proves u_0+1>2^754 for any ordinary positive source
realizing the h=16 stair prefix of 82 rows: the coefficients use only the
prescribed word and at least one of these two forms is nonzero. A large
chosen fixture source is not a premise of this finite inequality.
The exact [polynomial witness](evidence/assets/stair_pair_754.json) is retained
as input; witness_checks.py replays its 82 rows directly without any lattice
construction or reduction.

The same vectors have negative uniform bounds over all phases. At n=12,
24,32,48 those bounds are respectively approximately -315.274,
-684.080,-1070.688,-1902.311. Root count alone does not select a cheap
pair at all degrees.

The strongest fully normalized test refunds each phase's separate mandatory
full gcd before applying the weighted metric of
[[theory/g1_tower/L3875_stair_phase_window/_index|L3875]]. It gives:

| n,r,m | Best candidate pair | Uniform bound for that candidate | Sufficient volume Gamma |
| --- | ---: | ---: | ---: |
| 12,8,12 | 1.102955 | -17.946198 | -19.934031 |
| 24,16,24 | -12.658545 | -38.350735 | -40.888183 |
| 32,21,32 | -65.801564 | -88.672632 | -90.560959 |
| 48,32,48 | -158.090158 | -174.204190 | -176.705104 |

Refunding a fixed form never worsens its price. These are different reduction
metrics and different selected vectors. Each integral lower certificate for
Gamma is checked by d^d det(B B^T)<2^(2d(nu_max-L)).

The phase-count tradeoff is also tested: at n=24, r in {12,18,20,22},
m in {24,36}, all eight Gamma values are negative. The closest are
-11.309696 at (24,18,24) and -12.416106 at (24,20,24), with sampled pair
gains 10.655979 and 7.844976. At (48,36,48), Gamma=-160.480674 and the
sampled pair gain is -142.601385. The n=12 negative-toll Gamma is unchanged;
the multiplier-five Gamma is -304.959451.

A negative sufficient certificate does not bound the optimum from below.
These tests leave open both a uniform cheap pair with nonzero determinant
and a sharper estimate for the whole window. They locate the price that a
repair must improve; they do not exhaust signed phase reassignment.

## Evidence and scope

The [evidence index](evidence/_index.md) fixes the domains and algorithms.
The executable output includes exact Q and P, source paths, full primitive
forms, connectors, determinant polynomials, image lifts, compulsory gcds,
valuation weights and integer certificates. It is regenerated, not read as
a cached success. No finite census establishes a cofinal H1 supplier.
