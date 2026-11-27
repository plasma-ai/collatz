---
name: research/spine_potential/paid_excursion/overlapping_relations/finite_controls
title: "Finite controls for overlapping relations"
desc: "Literal original, source-image, quadratic, signed and weighted-continuation witnesses."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Finite controls for overlapping relations

***

The [[theory/spine_potential/paid_excursion/L12940_actual_quadratic_transport/_index|actual quadratic transport]] supplies the rows and complete source bounds.
The symbols ZD and ZR denote the differentiation and root estimate in
[[theory/spine_potential/paid_excursion/L12941_finite_pattern_differentiation/_index|the finite-pattern lemma]]. AN is the complete ratio norm of
[[theory/spine_potential/paid_excursion/L12945_bounded_analytic_cost_consumer/_index|the analytic consumer]], and WC is the full inequality of
[[theory/spine_potential/paid_excursion/L12946_weighted_overlap_correction/_index|the weighted correction theorem]].

The evidence entry point builds every row from the literal orbit, computes a saturated
integer kernel, checks every endpoint identity with Fractions, and retains
the full coefficient vector. It also computes the projected-source lower
bound from exact rational Gram matrices. Decimal logarithms below are approximate diagnostics; inequalities and
divisibility use exact arithmetic. All decimal table entries on this page
are approximate.

| m | h,K | kernel dimension | N/16^(2h) | displayed nonzero height bits | source-zero basis rows | log2 complete actual price |
| --- | --- | --- | --- | --- | --- | --- |
| 27 | 5,2 | 1 | 269829980164 | 79 | 0 | 51.0625 |
| 27 | 6,3 | 4 | 1 | 45 | 3 | 11.8534 |
| 27 | 10,4 | 5 | 1 | 78 | 4 | 13.5821 |
| 31 | 5,2 | 1 | 41036864 | 64 | 0 | 38.1298 |
| 63728127 | 10,4 | 5 | 25 | 67 | 0 | 49.1472 |
| 63728127 | 20,6 | 8 | 2 | 141 | 7 | 46.1555 |
| 63728127 | 40,9 | 15 | 1 | 295 | 14 | 45.1332 |

N is the exact positive source-image generator. The height is an LLL-plus-pair
search witness, not the minimum. The third long-source witness has value
16^80 exactly. In the h10 long-source row its value is425*16^20 although the
source image is25*16^20. All seven linear kernels at these same widths have
full column rank and therefore no nonzero vector. Every displayed quadratic
lies outside the formal class of L12939. This answers the finite first test:
the construction is not merely a rewritten product or unrestricted optimum.

The projected-source floor also explains its remaining difficulty. At
m63728127,h40,K9, log2||pi V||=23.8273 and the Euclidean floor is296.1727 bits.
The fourteen source-zero LLL vectors have58--59-bit heights; the nonzero one
has295-bit infinity height. The geometric mean covolume scale is74.9327 bits.
At m27,h10,K4 the basis heights are21,23,23,24,78 bits and the nonzero
Euclidean floor is78.0357 bits, although the geometric mean scale is33.9000.
Thus a volume estimate for some short vector does not select a nonzero-source
vector. This is an exact failure of that proposed inference, with the actual
source retained. The same original-image quotient machinery of L12938
applies to B and V; it gives a lower floor, not the missing upper rate.

These algebraic checks follow ordinary integers, but are not all live-prefix
examples. In particular m27,h10,K5 ends at time 60 beyond sigma(27)=59,
and m31,h5,K9 ends at sigma(31)=56. The
[[research/spine_potential/paid_excursion/overlapping_relations/square_wide|square/wide endpoint discussion]] distinguishes such finite algebra from
an infinite survivor. The long-source h40,K48 continuation ends at 352,
below sigma(63728127)=376.

### Source admission and controls

For each listed certificate the source was changed in a separate control to
m+16^(h+K). This preserves the entire finite parity word and hence all p,b,O.
Every displayed certificate then fails already at row0. The new matrix uses
actual X and actual original admission, not just parity data. The control is
not a permitted source reset in the argument.

At the moving all-odd source2^55-1,h6,K3 a height-one quadratic exists; its
complete price is71.63 bits above the divisibility threshold. The large original
pays for it. At negative source-5,h10,K4 the quadratic source image is zero;
at source-17,h10,K4 a nonzero finite value exists but its price exceeds one.
For native five, m7 at(h10,K4),(h20,K6) has source-image quotients14,1 and
nonzero witness heights81,162 bits; both full prices exceed one. The native
five envelope is (625/16)^(2K). At sublinear K its exponent is also o(h), so
sublinear width alone supplies no distinction between multipliers3 and5.
Any upper-rate proof must use the actual ternary arithmetic, not this dimension
count or the divisibility exponent alone. No five-orbit divergence is assumed.

This construction supplies finite nonzero witnesses, but neither generic
kernel dimension nor a short-vector volume bound pays the original. The
last nonzero-source direction is again the hard object. A credible next attack
must exploit its actual-orbit polynomial rows or compatibility across heights.
It may not extrapolate the basis data or discard the exceptional direction.

## Cross-height quadratic persistence

The question is whether two adjacent-height actual-orbit
quadratic relations can give one polynomial with enough persistent zeros to
activate the finite-pattern zero estimate ZR.

Let c,d be relations of the same width K at heights h,h+1, with original
quadratic source values S,T. Put

    z = primitive((T/gcd(S,T))c - (S/gcd(S,T))d).

Every original source, carry, and endpoint is retained. The result has source
zero and vanishes at starts 0 through h. The four exact tests give:

| m | h,K | primitive height bits | first unpaid nonzero value | largest state bits | log2 ZR root threshold |
| --- | --- | --- | --- | --- | --- |
| 27 | 6,3 | 56 | h+1=7 | 10 | 146.382 |
| 27 | 9,4 | 78 | h+1=10 | 11 | 196.773 |
| 63728127 | 20,6 | 149 | h+1=21 | 39 | 328.613 |
| 63728127 | 40,9 | 302 | h+1=41 | 39 | 568.568 |

All four elimination contents are 1. In each test, the h+1 local words are
distinct. None of the resulting univariate polynomials is identically zero,
and none has derivative zero at its actual state. Thus these are genuine
single roots of different local polynomials, not the persistent identities
needed by ZD. The stated ZR bound is an upper bound on possible roots, not a
sharp height estimate; its failure to activate alone would not refute a sharper
estimate. The directly evaluated nonzero derivatives are the decisive failures
of the proposed differentiation at these finite roots.

**Standing:** the proposed finite elimination-to-identity inference is FALSE
on these witnesses. A source-specific asymptotic persistence theorem is OPEN;
the finite failures do not refute it. The missing input is a height/word
recurrence estimate that provides repeated paid states for one local polynomial
or forces a root beyond its actual root bound.

## Derivative-compatible bank

| m | h,K | kernel dimension | source image /16^(2h) | nonzero witness height bits | log2 complete offset price |
| --- | --- | --- | --- | --- | --- |
| 27 | 6,3 | 0 | 0 | -- | -- |
| 27 | 6,4 | 4 | 1 | 55 | 14.735 |
| 27 | 10,5 | 5 | 1 | 88 | 16.440 |
| 63728127 | 20,7 | 8 | 2 | 173 | 27.668 |
| 63728127 | 40,9 | 5 | 1 | 333 | 27.014 |

Every listed price exceeds 1. This does not refute an asymptotic upper bound,
but it refutes treating the removed m squared as an automatic saving sufficient
for the finite consumer. The long height-40 bank still has four source-zero
short directions and an expensive source-nonzero direction.

## Original-source coherent recurrence

Retain one linear relation
from one height to the next. At width K_h=h+8 on m=63728127, choose

    c_h in ker A(h,K_h),       X dot c_h=16^h.

Each source-image admission is checked by integer HNF. To add the next row,
pad c_h by a zero coordinate and solve

    c_(h+1)=16 c_h+z_h,
    X dot z_h=0,
    A_i z_h=0 (i<h),
    A_h z_h=-16 A_h c_h.                                 (CC)

All A rows here are the full rows at the new width, with their entire gcds
removed. The new last coordinate is charged; the terminal state is
X_(h+1+K_(h+1)). Old-row vanishing is invariant under their changed nonzero
row scalings. No source is reset and no old endpoint is omitted.

The unweighted construction uses ordinary coefficient norm and the worst-case
state envelope (81/16)^j. It does not supply a summable charge on the tested chain:

| old h | next K | correction bits | new relation bits | log2 forced Euclidean correction floor | log2 envelope-weighted normalized charge |
| --- | --- | --- | --- | --- | --- |
| 10 | 19 | 15 | 18 | 14.246 | 9.956 |
| 20 | 29 | 56 | 57 | 55.779 | 36.905 |
| 30 | 39 | 95 | 97 | 95.198 | 60.695 |
| 39 | 48 | 122 | 133 | 122.861 | 70.987 |

The floor is computed from the exact projection of the next row onto the
source-zero, previous-row kernel, not from the chosen LLL basis. This is a
real obstruction for this chosen chain and norm. It does not refute a
different chain or the actual-column weights below.

The small source-zero lattice basis is not enough: its required new-row
value has a separate cost. This recovers the source-direction obstruction
in an overlapping-row recurrence rather than an independent finite optimum.

## Actual-weight continuation and backward boundaries

w_j=3^O_j (17/256)^j
       =lambda_(4j) (17/16)^j.

For finite width K use the common integer scaling
W_j=3^O_j 17^j 256^(K-j); all lattice calculations remain exact. HNF checks
the source image; weighted LLL and nearest-plane rounding only construct
witnesses. No optimum is asserted.

On the same original m=63728127, h0=10 through H=40, K_h=h+8, the source
is exactly 16^h at every height. The initial normalized norm is
2^(-15.38213). The forward results are:

| old h | next width | log2 new normalized norm | log2 normalized correction | log2 last-coordinate correction |
| --- | --- | --- | --- | --- |
| 10 | 19 | -15.75145 | -16.46890 | -21.51063 |
| 20 | 29 | -17.72586 | -20.02573 | -25.6370 |
| 30 | 39 | -18.26836 | -19.28376 | -24.11846 |
| 39 | 48 | -18.95855 | -23.13187 | -28.63717 |

The last coordinate is part of every full norm. Norm monotonicity is FALSE
for this chosen procedure: the normalized norm increases at new heights
25,28,29,36. The proposed repair therefore uses boundedness or summability,
not stepwise contraction.

A backward construction was also tested: choose a small weighted terminal
relation of source 16^H, then at each earlier height choose a relation of
source 16^h nearest to the truncated next vector divided by 16. The dropped
last coordinate is retained in the correction, and the initial boundary is
charged. For H=20,30,40 the exact initial vector is the same:

    (-43740,50787,3807,-24651,5265,-681,-527,1050,399,-440,
     283,-490,93,-640,536,1933,71,333,-158).

The H20 and H30 constructions agree at heights 10,11,12; the H30 and H40
constructions agree at 10,11. This is finite compatibility only. The initial
norm is again 2^(-15.38213). Agreement of these finite prefixes does not
prove bounded costs for an infinite chain or justify exchanging horizons.

## Complete weighted correction bounds

the exact rational squared bounds
and witnesses are stored. The table gives logarithms after normalizing by
16^(h+1):

| old h | log2 ell | log2 R | log2 WC upper bound | log2 actual charge |
| --- | --- | --- | --- | --- |
| 10 | -17.74877 | -18.95785 | -15.46409 | -16.46890 |
| 20 | -21.98774 | -51.39564 | -19.53430 | -20.02573 |
| 30 | -21.63915 | -79.50022 | -18.97819 | -19.28376 |
| 39 | -25.49252 | -103.40049 | -22.68516 | -23.13187 |

The prescribed rounding was performed and the squared inequality checked
exactly.

The forced new-row term dominates the covering term in the later tests.
Moreover its normalized floor increases from h20 to h30. Thus a monotone
floor estimate is also false for this chain. The next arithmetic need is
control of the old relation's new-row residual relative to the projected
new-row functional, not merely cheap vectors in L1.

## Native controls

These tests use the native multiplier a in both the literal
rows and the column weight a^O_j(17/256)^j. Signed 3x+1 sources keep their
actual sign. The complete source image is computed before constructing a
witness. Results include:

| original, multiplier | h,K | N/16^h | log2 AN witness |
| --- | --- | --- | --- |
| 27,3 | 5,8 | 1 | -3.60024 |
| 31,3 | 5,8 | 1 | -3.68365 |
| 63728127,3 | 40,48 | 1 | -22.89123 |
| -5,3 | 10,18 | source image 0 | -- |
| -17,3 | 10,18 | 820843 | 3.84652 |
| -17,3 | 20,28 | source image 0 | -- |
| 7,5 | 10,18 | 1 | -1.51712 |
| 7,5 | 20,28 | 1 | -.64037 |
| 7,5 | 40,48 | 1 | .57118 |

For m=2^255-1, still in its all-odd prefix, N/16^h is respectively

    47498803213254344841619757063279198138817807646720
    39290089137475448177950720

at (h,K)=(10,14),(20,24). Source value 16^h is not admitted, even though
the corresponding AN witnesses are small (log2 about -170.183 and -105.847).
These examples directly forbid dropping the fixed-source-image condition in
CC. AC's ratio uses their actual S=N, so it makes no false source-one claim.

Native five also has small finite analytic costs. The three displayed costs
increase with height, but no asymptotic conclusion about that orbit is made.
The analytic lemma and WC are general tools; a successful upper supplier
must use the positive 3x+1 arithmetic in a way these five-multiplier samples
do not supply. No reflection-invariant phase inference is made. The negative
cycles show why finite nonzero sources cannot be presumed at every height.
