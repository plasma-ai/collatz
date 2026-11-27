---
name: theory/g1_tower/L12571_saturated_update_certificates/_proof
title: Saturated quadratic update certificates — proof
desc: "Exact finite saturated triples, full prefix-factor lower bounds, extra-contact lifts, source-tangent capture and fixed-pool exhaustion."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Saturated quadratic update certificates — proof

***

All arrays are in `evidence/assets/`; `evidence/main.py` checks them with
exact integers and rational arithmetic. The norm is the full weighted
coefficient l1 norm at rho=2/3. Caps are deg P0<=m-1 and
deg P1,P2<=m-2. Normal contact is 2m-2; extra contact is 2m-1.
The source evaluation is I_m(A)=3^(m-1)A(rho,-C), including the original C.

## Exact domain and inputs

The complete half-clock has R_j=j(j+3)/2 and E_j=1+floor(R_j/2),
with E_(-1)=0; its deposits are c_(R_j)=2^E_j-2^E_(j-1), zero elsewhere.
This is a literal formal H1 control, not a positive integer orbit.
The same 327-bit source C is reconstructed from the `unit` record in
`sources.json`, as x0=exit and C=x0+1; no finite replacement of that
integer is used. The numerical input comes from
[[theory/g1_tower/L12557_selected_quadratic_certificates/_index|the complete first-test source certificates]].
The other ordinary source is x0=27, C=28. Neither ordinary source is
asserted H1. The nonliteral C=3 digits start y=-3 and choose c=1 for odd y,
c=2 for even y, then y <- 3(y-c)/2. This is a scope control, not H1.
The native and signed controls are F=1/(1-2z), C=3, and
F=1/(1-2z^2), C=-9, respectively.

`basis.json` contains six sources at m=33,43. `saturation.json` contains
the same sources and orders at caps D=(22,28,32) and (29,37,42),
respectively. `indices.json` contains the four noncycle comparisons at
m=33,D=22. `products.json` contains both complete half-clock orders.
`updates.json` contains five sources (omitting signed) at m=33,43,56.
`pools.json` contains the four noncycle sources at those three starts.
`head_control.json` contains the separate literal m=3 control.

## Monomial determinants and the paid saturation repair

Start with the three coordinate rows over Z[z]. At contact n let d_i be
the residual coefficients at z^n. Choose a nonzero pivot d_p. Replace
other active rows by the complete primitive form of d_p R_i-d_i R_p,
leave zero-discrepancy nonpivot rows alone, and replace R_p by zR_p.
Contact increases by one. The determinant is multiplied by a nonzero
rational scalar and by z, so after N steps it is D z^N with D a nonzero
integer. A pivot always exists: if all discrepancies vanished, multiplying
the residual column by the polynomial adjugate would force D z^n to
have order at least n+1. Complete content division preserves integral
coefficients; it is not an unpriced rational clearing.

For shifted degree delta=max(deg P0,deg P1+1,deg P2+1), a row with
delta<=d=m-1 may be multiplied by z^(d-delta). Three such rows retain
nonzero determinant at rho and thus cannot all vanish at any (rho,-C).
The smallest-degree pivot is only a heuristic; every final cap is checked.
Raw half-clock triples have maximum log2 norms 409.238220 and 671.081631.
These are expensive upper bounds, not lower bounds on selection.

The whole capped coefficient lattice is obtained by eliminating P0 and
taking the integer kernel of rows D+1 through N-1 in the coefficients of
P1 F+P2 F^2. Complete constructed triples, with available shifts paid,
have these largest logarithmic norms:

| m | D | full lattice rank | largest log2 norm |
| --- | --- | --- | --- |
| 33 | 22 | 3 | 72.492571 |
| 33 | 28 | 21 | 8.299807 |
| 33 | 32 | 33 | 5.015673 |
| 43 | 29 | 4 | 82.814128 |
| 43 | 37 | 28 | 7.918325 |
| 43 | 42 | 43 | 4.458138 |

The latter two caps at each order beat (4/3)^(m-1), the bare norm allowance.
All decimals are displays of retained exact rational norms. A constructed
upper bound is not a minimum. The native and signed rows retain their
captured roots; raw independent triples there fail a native cap.

At m=33,D=22, exact integer matrices T give the complete coefficient identity
R_raw=T R_saturated. The verifier reconstructs the whole capped integer
lattice and checks equality with the retained saturated basis. The exact
index and its odd part are retained. Their logarithms and valuations are:

| source | log2 index | v2 index |
| --- | --- | --- |
| half-clock | 610.581496 | 8 |
| fixed unit | 30.586169 | 5 |
| x0=27 | 1050.097041 | 2 |
| nonliteral C=3 | 193.668225 | 5 |

Thus a large primitive implementation cost can be mostly an odd integral
index. The affordable lifts require their full coefficients, not division
of a raw norm by an unproved index estimate.

## Complete prefix-factor lower bounds

Let H_r be the complete prefix ending at its last nonzero index r, and b
the next deposit. A direct product z^t(X-H_r)(X-H_s) has contact
b_r+b_s+t and minimum shifted cap max(r+s,max(r,s)+1,1)+t. Exact
support enumeration gives no such normal product at half-clock m=33 or 43.

For A=(X-H_r)(Q+RX), the caps force deg Q<=d-r and deg R<=d-1-r
when r>=1. Indeed P0=-H_r Q first bounds Q, and then P1=Q-H_r R
bounds R. For r=0 both caps are d-1. Normality is equivalent to
Q+RF=O(z^(2d-b)), since F-H_r has order exactly b. This defines an
entire integral linear kernel. At both orders the r=0 and r=2 fibers
have rank two; every later admissible prefix fiber has rank zero.

Let B0,B1 be a full integral basis of a nonzero fiber and G its weighted
Euclidean Gram matrix. For a nonzero integer coordinate vector v, some
|v_i|>=1. Coordinate-dual Cauchy--Schwarz gives

$$
 \|v_0B_0+v_1B_1\|_w^2\geq v^T Gv
 \geq\frac{\det G}{\max(G_{00},G_{11})}.
$$

Unimodular integer-kernel reconstruction and HNF equality certify the
basis as the whole fiber, including its odd indices. The exact rational
bounds give the following displayed logarithmic norm lower bounds:

| m | r=0 | r=2 | bare log2 allowance |
| --- | --- | --- | --- |
| 33 | 64.624293 | 59.124983 | 13.281200 |
| 43 | 99.417558 | 83.994274 | 17.431575 |

This excludes affordable nonzero members of these entire prefix-factor
families at these orders. It does not exclude polynomially weighted sums.
The complete positive-weight forms from
[[theory/g1_tower/L12563_selected_regeneration_certificates/_index|the earlier selected certificates]]
are retained in `positive_weights.json` and replayed: they cost 5.831854
and 5.749170 bits and have point-image signs (+,-,+), ensuring positivity
at every C>0. Their discovery search is not needed to verify them.

## Entire extra-contact repairs and constant heads

For all fifteen inputs, the complete integral next-order forms in
`head_lifts` have constant heads (1,0),(0,1). This proves that the next
constant-head image is Z^2. It says nothing alone about escape; the native
cycle also has this image and is captured. These heads differ from the
top ternary coefficient guard.

On the half-clock word, the full extra-contact lattice has explicit
point-independent triples with the following maximum log2 norms before
the common shift. The last column instead restricts correction to the
three specified cheap normal input rows.

| m | full extra-contact triple | restricted pair |
| --- | --- | --- |
| 33 | 5.649798 | 13.210382 |
| 43 | 4.943795 | 13.036060 |
| 56 | 4.420749 | 16.285907 |

The restricted pairs have non-tangent point planes and share no finite
source root. Multiplication by z decreases each logarithmic price by
log2(3)-1 and makes the result normal at m+1. The unchanged x0=27 source
has full extra-contact escaping witnesses at costs 23.218336,35.146666,
45.661106 bits; the nonliteral control has 12.588281,16.753784,22.093854;
the fixed large source has -7.406663,-5.673158,-6.972165. All original
source factors remain in the consumer.

At x0=27,m=56 the specified cheap normal triple has source values
(0,0,2^141) and residual jets (0,0,r), where

$$
 r=2936208112357289343837953975123968\ne0.
$$

Its entire rational extra-contact kernel is therefore the span of the
first two captured rows. Its point-plane normal is (1,-28,784), whose
discriminant is zero; its maximum log2 norm is -1.390011. Saturation
within this span cannot recover escape. The full extra-contact witness
above does escape, so it necessarily introduces another direction. This
is a counterexample to general three-row escape preservation, not to H1.

## Fixed pools and the odd head-index control

The verifier reconstructs every residual coefficient matrix of each
original three-row pool. Its kernel dimension certifies the entire rational
contact filtration; full coefficient comparisons certify the stored rows,
not merely their point values. The half-clock data are:

| start | initial largest price | one advance | primitive line after two | first empty order |
| --- | --- | --- | --- | --- |
| 33 | 5.015673 | 12.625419 | 30.837407 | 36 |
| 43 | 4.458138 | 12.451098 | 36.475923 | 46 |
| 56 | 3.879966 | 15.700944 | 47.074973 | 59 |

Prices are logarithms. The last surviving row is primitive. Bezout's
identity for its coefficient gcd implies every integral point on its
rational line is an integer multiple, so its norm is the exact restricted
nonzero minimum. Each is above the corresponding order's bare allowance.
The fixed unit pool at 33 first empties at 41; those at 43,56 empty at 46,59.
The x0=27 pools at 43,56 become entirely captured at 45,57. The nonliteral
pools empty at 36,46,59. None of these is an obstruction to fresh directions
in the full contact lattice.

Finally at m=3, c=(1,0,6,8) has cumulative staircase 2,2,8,16, hence is
literal. Writing P1=a+xz,P2=b+yz leaves the contact equation
8a+16b+6x+12y=0. Thus its constant-head image is
{(a,b):a+2b=0 modulo 3}. The forms

$$
 (-3+4z-18z^2)+(3-4z)X,\qquad
 (-2+4z-18z^2)+(1-4z)X+X^2
$$

have contact four and heads (3,0),(1,1), generating precisely that
index-three subgroup. This refutes universal unit-head extrapolation
from the fifteen finite examples; it does not refute the selected supplier.

**Verification.** Author-recorded exact finite certificates. Run
`uv run --no-sync python wiki/theory/g1_tower/L12571_saturated_update_certificates/evidence/main.py`.
The evidence contract declares its full domain and dependencies. There is
no claim that an optimizer is trusted or that a computed upper price is
minimal, except for the expressly certified one-dimensional lines.
