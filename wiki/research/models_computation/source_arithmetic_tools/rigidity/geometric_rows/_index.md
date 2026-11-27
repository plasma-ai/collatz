---
name: research/models_computation/source_arithmetic_tools/rigidity/geometric_rows
title: "Geometric rows and the fixed-source acquisition gap"
desc: "Finite source readings, a paid sparse integral lift, and exact obstructions separating that lift from arbitrary-source acquisition."
tags: []
sources: []
created: 2026-10-29T22:02:00Z
updated: 2026-10-29T22:09:38Z
---

# Geometric rows and the fixed-source acquisition gap

[[research/models_computation/source_arithmetic_tools/rigidity/_index|..]]

[[research/models_computation/source_arithmetic_tools/rigidity/geometric_rows/evidence/_index|evidence/]]: Rerunnable finite consumers, effective readings, circuit and gap checks, occupied binary cones, and full original-price controls.

***

The target is a useful integer contact of affordable height at one unchanged
positive ordinary source, uniformly in the required shifts, horizons and term
counts. A finite source-sensitive geometric guard and an eventual sparse
integral lift are proved below. The acquisition of such a direction from the
actual source remains open. Unrestricted binary words do not supply even
cofinal logarithmic supports, and a real interval relaxation loses essential
binary arithmetic.

All proved statements are author-recorded, tier 0. Neither the target nor a
pillar is solved, and no strictly weaker keystone classification is claimed.

## End-to-end sketch

1. **Held at its stated native domain.** The signed-band dictionary and
   [[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_index|cofinal odd normal orders]]
   keep the same ordinary original. The native classes are not all integer
   scalar states at the two larger ratios.
2. **Held.** A
   [[theory/models_computation/fixed_source_rigidity/L11305_normal_window_nonvanishing/_index|normal window forces a useful direction in every spanning set]].
   A sufficient alternative, requiring no normal order, is
   [[theory/models_computation/fixed_source_rigidity/L11310_finite_geometric_consumer/_index|the finite source-sensitive geometric guard]].
   Both consumers require a paid upper height; neither supplies one.
3. **Held.**
   [[theory/models_computation/fixed_source_rigidity/L11311_cheap_source_reading_precision/_index|The common zeros of selected cheap rows]]
   form an exact effective source residue. Nonunit slopes can lose prefix
   precision. This identifies what a source-reading alternative must retain.
4. **Held conditionally on support acquisition.**
   [[theory/models_computation/fixed_source_rigidity/L11312_sparse_integral_geometric_lift/_index|A supplied sparse nonroot contact has a priced integral lift and eventual geometric guard]].
   Its constants depend on sparsity and height, not on the exponents.
5. **False unrestricted supplier.**
   [[theory/models_computation/fixed_source_rigidity/L11313_word_only_sparse_acquisition_obstruction/_index|Almost every binary word eventually has no rational contacts of support at most k/8]].
   Thus sparsity needs additional actual-source structure. The finite dense
   norm-26 fixture demonstrates that useful directions need not be sparse.
6. **Open [GAP 1].** Construct a source-sensitive useful dense row at the
   [[theory/models_computation/fixed_source_rigidity/L11309_native_normal_useful_rate/_index|paid half-order exponential rate]],
   or prove an actual-source restriction supplying an affordable sparse
   direction. Neither a real separator nor an image index pays the integral
   representative. The source-conditional universal assertion is equivalent
   to exclusion on its own native infinite-path domain.
7. **Open [GAP 2].** Make constants depend only on the original, synchronize
   useful windows with native guards and pay all shifts and true-root RC
   credit. No uniformity in unrestricted term count has been proved.
8. **Open [GAP 3].** Admissible generation, occurrence on every hypothetical
   forbidden orbit, arbitrary H1, mixed phases, reset endpoints, re-entry and
   other orbit classes still need their separate suppliers.
9. **Open alternative [GAP 4].** The ordinary-integer survivor intersection
   needs a coupled small-interval estimate. Exact effective readings and
   zero q-adic measure do not exclude one positive ordinary integer.

## Original price and the native domains

Let r=p/q>1 and c=p-q, with binary digits and integer states satisfying
q y_(j+1)=p y_j+c e_j. At shift m put

    H_(j,i)=e_(m+j+i), L=ker_Z H^t,
    Phi=sum lambda_j y_(m+j), W=sum |lambda_j|y_(m+j),
    Lambda(X)=sum lambda_j X^j, alpha=q^R Lambda(r).

All endpoints through m+R+k are required. The three charts and useful
positive native lower bounds are:

| Ratio | y0=(a n+b)/h | Scalar congruence | Lower bound |
| --- | --- | --- | --- |
| 9/8 | (n+5)/2 | unrestricted integral y | 3 |
| 243/128 | (115n+251)/36 | y=106 modulo115 | 106 |
| 2187/2048 | 139(n+17)/128 | y=0 modulo139 | 139 |

Original entry guards remain. GE_bin keeps true root t, physical n=36t-5,
u=t-1 and y=115t-9. With C_j=q^j y_j-p^j y0, the full original pair is

    A=a p^m alpha,
    B=b p^m alpha+h sum_j lambda_j C_(m+j)q^(R-j).

Its value is h q^(m+R)Phi. For g=gcd(A,B)>0, the guaranteed conductor
is K=(m+R+k)v2(q)+v2(h)-v2(g). The exact price quotient is

    P/2^K=odd(h)W/[odd(g)q^k].

Thus GE retains the physical odd factor 9. A common odd denominator d
instead requires dW>=q^k. The alphabet 0,...,D changes both the geometric
tail and the real upper bound from 1 to D. A slope valuation is not the
full original gcd, and a state price is not automatically the physical price.

For R=N-1,k=floor(N/2), an acquired row of norm at most C(n)2^(5N/4)
would suffice whenever

    delta N > m log2(r)+log2(C(n)(y0+1)odd(h)/odd(g))
              +(1/2)log2(q)-log2(r),
    delta=(1/2)log2(q)-5/4-log2(r)>0.

The three delta values are approximately .080075,1.325187,4.155262.
This is a consumer threshold. The original-uniform C(n), effective credit
and synchronized acquisition remain unproved. A separate C_(y,m) for each
fixed shift does not supply that uniformity.

## Exact real separation and its unpaid integral lift

Let g_j=r^j and ||lambda||_pm=max(sum lambda_j^+,sum lambda_j^-).
The real geometric separation number has the dual description

    D(H,g)=max {lambda.g : H^t lambda=0, ||lambda||_pm<=1}
          =min {A+B : u in R^k, A,B>=0, -B<=g-Hu<=A}.

To derive it, split lambda into nonnegative parts x-z with each total
mass at most1. The k contact constraints have unrestricted dual variable
u, and the two mass constraints have nonnegative dual variables A,B.
The two coordinate inequalities are g-Hu<=A and -g+Hu<=B.
Finite-dimensional linear-programming duality applies to this nonempty
bounded feasible polytope. In particular u is unrestricted in sign.

The data are rational, so an optimum can be chosen rational. A nonzero
integer row satisfying L0|Lambda(r)|>=beta^k||lambda||_pm exists,
without a height restriction, exactly when L0 D(H,g)>=beta^k. Clearing
a rational maximizer may be expensive. This criterion gives no integer
height bound.

For the rational-zero fixture of L11310, an exact dual residual and the
norm-five primal row give

    .0265210277 < D(H,g) < .0761552596,
    beta^9 > .5537714011, beta^9/139 < .0039839670.

The checker uses exact fractions, not these rounded display values. It
certifies failure at L0=1 and success at the actual native lower 139.
This is a whole-kernel obstruction to source-blind GE, not a failed basis
search. The counterexample still has an odd normal extension. It does not
refute a cofinal estimate, the native useful-row rate or source-aware GE.

## The binary constraint in inverse source readings

Consider f=X^d+X^a-X^b-X^c-1 with distinct interior exponents a,b,c,
1<=a,b,c<d and b<c. Require a binary 3d-prefix with every one of its
2d f-convolutions zero. The following exact finite observations are retained:

| Domain | Result | Limitation |
| --- | --- | --- |
| All 9180 such polynomials, 4<=d<=18 | 18 occupied nonzero cones, containing 69 words; every corresponding (2d+1)-by-d matrix has rank d | No arbitrary-degree classification |
| Those 69 words at 9/8 and 243/128 | Every zero reading is negative | No statement about other recurrences |
| Those 69 words at 2187/2048 | Maximum is the L11310 value y*=2.802787...<3<139 | No general native lower-bound theorem |
| 8710 polynomials at 19<=d<=26 selected by negative evaluation at some native ratio | No nonzero binary 3d-prefix | Sign-selected domain only |
| 100 specified near-root polynomials | Only the zero binary 3d-prefix even without a source inequality | These empty cones do not test the native source lower bound |

The last row prevents mistaking a vacuous source-bound test for native
arithmetic progress. Each solver enumeration reaches UNSAT; timeout or a
model cap is failure, never a successful finite exclusion.

The real interval relaxation fails sharply. The five exponent tuples

    (d,a,b,c)=(21,4,3,17),(13,6,2,8),(13,10,3,11),
              (13,3,5,10),(12,5,6,9)

have exact rational [0,1]-digit paths on which every f-state contact is
zero. Their positive source sizes exceed139 at 2187/2048 for the first
three and exceed3 at 9/8 for the last two: approximately 356.758841,
263.692723,154.656147,6.761724,8.611809. Scaling gives initial state
exactly 139 or 3 and keeps all digits in [0,1], but does not make all
endpoints integers. Complete bitset enumeration of their 2^d binary
initial states gives only the zero continuation through 3d. Therefore a
proof using only interval digit bounds and the native initial lower bound
is false. Binary contacts and unchanged integer endpoints are substantive.

The sparse integral theorem avoids extrapolating this finite census. For
support s it proves height C_s and geometric threshold K_s. Its constants
are independent of the exponents but not of term count. At s=5 the
thresholds 4401952,44286,11145486507 are coarse proved bounds. A generic
support k+1 gives log height O(k log k) and an exponential K_s; neither
pays the general useful-row target.

## Other finite attacks and their exact failures

Four coherent word sequences retain each earlier prefix and reach R=120,
k=60. Their retained GE rows have norms 120,121,121,123 for respectively
(2187/2048,L0=1),(2187/2048,139),(9/8,3),(243/128,106). Only the
initial k=9,L0=1 fixture has no GE row, by its separate whole-kernel
proof. These are certificates of found rows, not global norm minima or
one infinite ordinary source.

An exhaustive bounded rational-source test covers all reduced A/d with
0<A/d<=2000000 and odd d<=99. Choose l with q^l>99*2000000,
enumerate all binary l-cylinders, and test their unique possible numerator
A=d s_* modulo q^l in[1,d*2000000]. Every source living at least l
steps occurs; others have exited earlier. Exact continuation gives:

| Ratio | l | Candidates | Maximum lifetime | One longest source; next digit |
| --- | --- | --- | --- | --- |
| 9/8 | 10 | 3811 | 15 | 62957656/69; 6 |
| 243/128 | 4 | 210 | 5 | 69206016/53; 104 |
| 2187/2048 | 3 | 3 | 3 | 23566336/15; 55 |

For fixed d the recurrence gives A_(j+1)=p q^(-1)A_j modulo d.
Finite residue dynamics does not bound the growing integer quotient or
make the binary word periodic. That missing coupling remains open.

A growing-sum reduction retains

    q^n A_n-p^n A=(p-q)d sum_(i<n)e_i p^(n-1-i)q^i.

Its number of summands can grow, and grouping changes it into an
uncontrolled coefficient. At9/8, source 391, physical original 777 and
digits 101 give states 391,440,495,557 and

    9^3*391+145=8^3*557, 145=5*29.

The coefficient is not a {2,3}-unit. A fixed-term estimate does not remove
this growing sum or the actual nonunit endpoint. No literature theorem is
adopted to fill that gap.

## Application boundaries and next construction

| Application row | Exact applicability |
| --- | --- |
| Same-root RC / GE_bin | The finite consumer acts at the true root, with the entire original pair and odd price 9. Height, effective credit and high-degree acquisition remain open. |
| Three native ratios | The source-sensitive consumer, cheap reading and supplied-support lift act. This is the domain taken beyond the first obstruction. |
| Mixed-block phase | A single geometric vector does not encode variable block products and the complete cumulative integral. No transfer is proved. |
| Thue reset | The growing E_i and nonunit M_i in 2^T_i M_i=3^S_i M+E_i remain. A constant-ratio contact omits them. |
| Fixed-u0 stabilization | The 3/2 and 1/2 tape is not one geometric ratio. The entire original prefix still needs payment. |
| Native re-entry | Source and donor continuations require their own transport and price bounds. No implication beyond a constant-ratio segment is available. |
| Common endpoint | Untested at the required deep-fibre and original-uniform moment level. One window bound does not provide it. |

The next construction is an actual-source inverse alternative: either an
integer separating direction has the paid exponential norm, or the cheap
row space forces a source reading incompatible with the actual native
ordinary original. L11311 supplies the exact effective residue, including
lost precision; it does not supply the separating height. A first test
should retain the dense norm-26 word, the signed quartic and interleaved
k431 controls while allowing both original coordinates to change. A small
image ideal or real dual distance alone cannot count as the needed lift.

The [[../library/dubickas_mossinghoff_2009_lower_bounds_z_numbers/_index|approximate-multiplication source setting]]
is background through the [[research/models_computation/source_arithmetic_tools/rigidity/applications|existing application dictionary]],
not a new premise. The exact 3x-1 cycles through 5,17 retain their different
sign/chart; the 5x+1 cycles through 13,17 have complete multiplier 125/128<1.
The positive infinite 3/2 control fails q^3>p^2. Signed 0,-1 survive. Finite
native lifts and q-adic survivors remain calibration, with no source-changing
step used as a same-source conclusion.
