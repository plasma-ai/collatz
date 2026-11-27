---
name: research/spine_potential/g1_tower_kill_l527/direct_confluence/block_phases
desc: Complete block phases and adaptive grades repair finite selection but leave the cofinal actual-H1 estimate open.
tags: []
sources: []
created: '2026-10-29T19:50:00Z'
updated: 2026-10-29T21:26:42Z
---

# research/spine_potential/g1_tower_kill_l527/direct_confluence/block_phases

***

The target remains [[theory/spine_potential/L527_g1_tower_kill/_index|L527]],
with depth tending to infinity at every sufficiently late present-dominated
time. The construction below selects complete contact pairs across a block,
including fresh leading coefficients and adaptive grades. Its algebra and
finite witnesses are author-recorded. The estimate from an arbitrary actual
H1 source is open.

## Complete source and price

Fix one original positive integer x0, C=x0+1 and w=2/3. At the state x'_k
after k odd steps, before the next even block r_k, let

    c_k=2^E'_k(2^r_k-1), F_N(z)=sum_(k<N)c_k z^k,
    C+F_k(w)=w^k 2^E'_k(x'_k+1).

K(n,N) consists of all integral pairs (Q,R) with deg Q<=n, deg R<n and
QF-R=0 modulo z^N. The full cleared image is I_n(U)=3^n(Q(w),R(w)).
For its nonzero actual value aC+b, write g=gcd(a,b). The bit margin is
v2(aC+b)-v2(g)-bit_length((|a|+|b|)/g). The common-floor margin replaces
the actual valuation with G=N+E'_(N-n); it is a different quantity.

For a complete prefix F_orig=P+2^E z^a F_local, use
H=3^a P(w), S=a+E. The identities

    3^a C_orig+H=2^S C_local,
    (Q,R) -> (Q,QP+2^E z^a R),
    (A,B) -> (3^a A,HA+2^S B)

retain the entire original head. These are the
[[theory/g1_tower/L12381_prefix_ternary_strata/_index|prefix transport identities]].
All wide-family results below concern the complete transport of a stated
local lattice. They do not identify it with the whole original contact lattice.

## Changing directions through complete borders

The [[theory/g1_tower/L12383_complete_cross_section/_index|full cross section]]
and [[theory/g1_tower/L12384_selected_metric_rounding/_index|joint metric]]
permit changing primitive directions while retaining all original coefficients.
The following are found witnesses, selected for a small coefficient norm among
the tested price-qualified outputs. They are not coefficient minima.

| Source | Local n/N | Original n/N | Coefficient norm bits | Actual/floor margin |
|---|---|---|---:|---|
| 65534 | 20/37 | 20/37 | 50 | 15/-19 |
| same integer | 21/38 | 21/38 | 44 | 15/-18 |
| same integer | 22/39 | 22/39 | 42 | 15/-19 |
| same integer | 23/40 | 23/40 | 41 | 15/4 |
| wide depth24 | 50/97 | 65/112 | 82 | 72/37 |
| same integer | 51/98 | 66/113 | 68 | 73/30 |
| same integer | 52/99 | 67/114 | 60 | 75/40 |
| same integer | 53/100 | 68/115 | 54 | 70/62 |

Every displayed denominator has nonzero constant coefficient; none is an
inherited monomial shift. Wide cross degrees (deg P,deg K) are respectively
(6,5),(7,6),(8,7),(9,8), with every excess-degree cancellation retained.
The whole-prefix parameters are a=15,E=5. The original integer and all
coefficients are in the evidence asset.

Slower grade growth gives different finite lifts: literal21/39 and22/40
have norm bits56,49 and margins15/-23,15/-22; wide51/99 and52/100 have
bits85,69 and margins71/35,70/34. At the same wide order99, the displayed
grade51 and grade52 pairs have the same maximal common value precision136,
but norms85 and60 bits. That precision alone does not price their lifts.

The full leading ideal h Z is the image of Q(0). Imposing Q(0)/h odd,
together with the full mixed classes, yields the following additional
witnesses. Literal20/37 through23/40 have h=1 throughout, norm bits
51,44,43,41, and margins15/-20,15/-20,15/-20,15/4. Wide50/97 through53/100
have h=9,1,1,1, bits83,69,60,54, and margins70/34,72/28,73/37,70/62.
This odd class permits changing image directions; it is not an image ray.

## Whole-block phase and incompatible jets

[[theory/g1_tower/L12387_complete_block_phase/_index|The block theorem]]
gives, for 1<=s<=r,

    0 -> z^s K(n,N+r-s) -> K(n+s,N+r) -> J_s -> 0.

The old order must increase to N+r-s. Writing Q=P+z^s q gives the full
integer system Aq=-Bp, where A_(m,i)=c_(m-i), B_(m,j)=c_(m+s-j), and
n<=m<N+r-s. A jet belongs to J_s precisely when this system is integrally
soluble. Rank or a leading ideal gives no price for its solution phase.

Normalize the entire local image by its common gcd g0. For normalized
images (a_i,b_i), put f_i=Ha_i+2^S b_i and
nu_i=(a_i C_local+b_i)/delta, where delta is the gcd of these local values.
The selected raw class is

    f.t=0 mod3^(r+s), a.t=3^s mod3^(s+1),
    nu.t=2^j mod2^(j+1).

Here r,s are image-stratum parameters, separate from the block increments.
The known odd original divisor is odd(g0)3^(r+s). The original image,
formal coefficient content and final image gcd are computed separately.

For literal23/40 and wide53/100, the three-step diagonal block has old
rank4, new rank7, and full jet image Z^3. Each diagonal leading ideal is1.
The tested raw classes are respectively (r,s,j)=(0,1,0) and(15,0,0).

| Family | Leading constraint | Norm bits | Actual/floor margin |
|---|---|---:|---|
| literal | q0=1 | 44 | 15/4 |
| literal | (q0,q1)=(1,0) | 47 | 15/4 |
| literal | (q0,q1,q2)=(1,0,0) | 53 | 5/-6 |
| literal | q0 odd, other jets free | 41 | 15/4 |
| wide | q0=1 | 59 | 62/54 |
| wide | (q0,q1)=(1,0) | 66 | 57/49 |
| wide | (q0,q1,q2)=(1,0,0) | infeasible | exact modular obstruction |
| wide | q0 odd, other jets free | 54 | 70/62 |

The wide full lattice obeys a+q0+q1+q2=0 modulo3, where a is its normalized
first local image. The selected class requires a=1 modulo3, so jet(1,0,0)
is incompatible despite the unrestricted jet image being Z^3. A dual
against the three mixed equations followed by three jet equations is
(0,0,-2/3,-2/3,-2/3,1/3). It is integral on every variable column but
has target value -4/3. The evidence retains this and every rejected class
in the finite box q0 in{1,3}, q1,q2 in[-3,3]. Exactly98/98 literal and
32/98 wide jets are feasible. The counts are feasibility statements.

## Exact raw metric minima

For the whole affine class U0+L, embed both complete coefficient and image
rows as (wc coeff(U),wi I(U)/d0), with d0 the known odd divisor. For a
row basis T of the embedded L and e the embedded U0, set
G=T T^t and alpha=e T^t G^(-1). The exact squared distance is

    ||e-alpha T||^2+min_(z in Z^rank L)(alpha-z)G(alpha-z)^t.

The first summand is a rational perpendicular obstruction. The second is
the integral phase; neither may be omitted. Changing a fixed jet can change
both summands. The complete evidence enumerates the full rational sphere
for eight raw Euclidean problems, refusing an excessive search instead of
truncating it. A retained minimizer in each problem has:

| Family | Metric | Jet constraint | Primitive norm bits | Actual margin |
|---|---|---|---:|---:|
| literal | coefficient only | (1,0,0) | 42 | -8 |
| literal | coefficient only | q0 odd | 35 | 0 |
| literal | joint (wc,wi)=(1,1) | (1,0,0) | 53 | 5 |
| literal | joint (1,1) | q0 odd | 41 | 15 |
| wide | coefficient only | (1,0,-2) | 63 | 14 |
| wide | coefficient only | q0 odd | 47 | 30 |
| wide | joint (2^16,1) | (1,0,-2) | 73 | 48 |
| wide | joint (2^16,1) | q0 odd | 54 | 70 |

The two literal joint squared minima are
20804105506555316385802927472690 and5072498990334505916754376;
their ratio exceeds2^21. The wide joint squared minima are
4631413064521726791539336810494491867075856734123080850 and
101193580845149046567206415203836251633762, with ratio greater than2^45.
For literal jet(1,0,0), the perpendicular squared norm lies between2^48
and2^49, whereas the exact integer minimum exceeds2^104. The integral
phase accounts for the much larger remaining cost in this fixture.

These minima apply to raw Euclidean metrics before formal content division.
The table reports one minimizer's primitive output, not an optimum of its
primitive norm or price. Tied minima need not have the same price. The
coefficient-only minima show why the original image must also enter selection.

## Entire deep-anchor intervals on one integer

Use the single positive integer realizing the first400 symbols of
[[theory/g1_tower/L12389_formal_h1_block_controls/_index|the arbitrary-gap formal H1 control]],
with epsilon_(i,j)=popcount(j+i^2) modulo2, 0<=j<i. Its original integer,
entire word and every source coefficient are retained in the evidence.
Its C has400 bits. It is a finite control, not an actual infinite H1 orbit.

| Deep anchor | Exact depth | n/N | Rank | Leading h | Norm bits | Actual/floor margin |
|---:|---:|---|---:|---:|---:|---|
| 3 | 20 | 17/32 | 3 | 1 | 16 | 22/6 |
| 4 | 24 | 29/55 | 4 | 16 | 38 | 34/15 |
| 5 | 28 | 43/83 | 4 | 1 | 78 | 48/27 |
| 6 | 32 | 59/116 | 3 | 1 | 153 | 13/-10 |

Across these whole blocks, the strengthened old lattices K(17,43),
K(29,69),K(43,100) are all zero. Amortizing the phase in the unchanged
old kernel would therefore use nonexistent correction directions.
The first extra grades restoring a rank-two old image are10,12,15,
giving final grades39,55,74 and old orders33,57,85. Every smaller
extra grade is checked.

At the same final order116, fresh grades60,61,62 give full ranks5,7,9
and found norm bits90,66,51, with actual/floor margins61/46,74/51,70/54.
All have nonzero constant denominator. The selected first-rank-two old
carry at grade74 instead has norm103 bits and margin -26/-38; stripping
its z^31 factor gives the same actual price at grade43/order85. These
are constructive comparisons, not a lower bound on every possible carry
or a theorem that three extra grades always suffice.

## Remaining implication and next construction

The finite repair chooses a fresh leading jet in a grade window at each
boundary and reduces its complete mixed-class phase. Its first tests are
the orders40,100,116 above. The next mathematical obligation is a rule
from the full eventual H1 hypothesis that bounds the needed grade window
and this selected joint phase on the same cofinal cuts. The source's
nonzero affine character must be retained throughout. A generic covering
radius, unrestricted image rank, unit leading index or rational projection
does not supply that rule.

[[theory/g1_tower/L12388_unit_jet_head_cost/_index|The old-head family]]
has unit leading ideal and rank-two image at a fixed grade, while every
nonzero-constant contact costs at least2^(r+1). It defeats an index-only
estimate, including on signed and quinary finite controls. It does not
defeat an estimate using the complete actual H1 integer.

The combined cofinal supplier is target-equivalent through the fixed-C
integer consumer and converse vacuity; no strictly weaker keystone is
asserted. The separate L10760 calibrated quotient estimate remains open.
The signed and quinary cycle roots, Delta(M)=9(M-7)/4096, inflated-relation
cancellation and negative multiplier-five pre-lattice allowance are preserved.
The [[research/spine_potential/g1_tower_kill_l527/direct_confluence/evidence/_index|evidence contract]]
states the finite scope and reproducible inputs.

## Whole value-class selection

[[research/spine_potential/g1_tower_kill_l527/direct_confluence/gap_class_pricing|Whole value classes and the zero-interval wall]] retain every coefficient while freeing the actual value multiplier. At fixed order, a common metric allows inherited classes to improve across grades even with zero new binary width. The complete odd-dual extension formula isolates a quantitative input; its cofinal H1 bound remains open.
