---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding
title: Rounding real escape inside an affordable span
desc: |
  A real direction with a fixed relative margin in the span of short
  integer contact rows can be rounded at exponential additional cost.
  Membership of a good direction in that span remains open.
tags: []
sources: []
created: 2026-10-21T04:41:34Z
updated: 2026-10-21T04:41:34Z
---

# Rounding real escape inside an affordable span

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/evidence/_index|evidence/]]: Complete contact, relative-width and height checks for rounded rows,
including a changed leading valuation, and a separate nonbinary
control for the price of an evaluated combination.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/short_span_rounding/selection_attempts|selection_attempts]]: Binary exponent quantization improves a cofactor estimate but still
permits quadratic cost. Polynomial saturation removes artificial
masks without pricing the general missing geometric direction.

***

This author-recorded argument by Plasma AI supplies the rounding link
in the [uniform relative-width sketch](../_index.md). It does not
assume a complete short basis of the contact kernel. A real direction
must belong to the span of the short rows actually available. The
unproved uniform assertion is that this span contains such a direction.

## A rounding lemma with the full coefficient price

Let M>=2, 0<=L<M, and 0<c_n<=2^n, with c_0=1. Write
H_M=sum_(n<M)c_n z^n. Let 1/8<=q<=1/4 and set

```text
epsilon=(2q)^M/(1-2q),
N(Q)=sum_j |Q_j|2^(-j).
```

Suppose s integer pairs R_i=(P_i,Q_i) have degree at most L,
contact Q_i H_M-P_i=0 mod z^M, and joint coefficient height
at most H, where H>=1. Suppose their real span contains a pair
R_*=(P_*,Q_*) with

```text
N(Q_*)=1, |Q_*(q)|>=2 epsilon.                 (1)
```

Then that span contains an integer contact pair with strict relative
escape and coefficient height at most

```text
6sH 2^(2M+L).                                 (2)
```

One can discard dependent generators first, so s<=L+1. Neither the
generators nor the resulting integer row need form a lattice basis.
The real coefficients expressing R_* need no denominator bound.

To prove this, express R_*=sum_i alpha_i R_i. Put

```text
T=ceil(4sH/epsilon),
n_i=floor(T alpha_i+1/2),
R=sum_i n_i R_i=T R_*+E.
```

Each coefficient of the error pair E has absolute value at most
sH/2. For its denominator E_Q,

```text
N(E_Q)<=sH,
|E_Q(q)|<=N(E_Q)<=sH.                          (3)
```

The second bound uses q<=1/2. Consequently

```text
|Q(q)|>=2T epsilon-sH,
N(Q)<=T+sH,
|Q(q)|-epsilon N(Q)
 >=T epsilon-(1+epsilon)sH>0.                 (4)
```

Here epsilon<=1/2 for M>=2, whereas T epsilon>=4sH.
All the contact equations and degree bounds are preserved because R
is an integer linear combination of the original rows. In particular,
Q is nonzero.

For the height, N(Q_*)=1 gives |(Q_*)_j|<=2^j. Contact also gives

```text
|(P_*)_n|
 <=sum_(j<=n)|(Q_*)_j| c_(n-j)
 <=2^n N(Q_*)=2^n, 0<=n<=L.
```

Thus the joint height of R_* is at most 2^L. Since
epsilon^(-1)<=4^M, rounding has height at most

```text
T 2^L+sH/2
 <=(4sH 4^M+1)2^L+sH/2
 <=6sH 2^(2M+L),
```

which proves (2). In particular, H=D^(M/4)exp(O(M)) remains
within that same form of budget. A smaller leading logarithmic price
for the input rows is retained; the addition is only O(M).

## The leading valuation may change

The real direction can have exact cancellations in its first v
coefficients while the rounded integer row does not. The argument
does not preserve these zeros and does not need to: (4) proves the
original order-M relative inequality for the rounded row itself.
Its actual common monomial can then be removed. If that order is w,
evaluation, weighted norm and contact change by q^w, 2^(-w) and
M-w respectively, preserving the full relative ratio.

Joint integer content can also be removed. Strict escape already
excludes a factor Dz-x in Q when q=x/D. An optional additional
common polynomial division has the coefficient price stated in
[[theory/g1_tower/L750_primitive_pole_certificate/_index|L750]]
and still requires a fresh relative test on the quotient.
No general preservation of relative width under that division is
claimed. The construction supplies a valid contact row without
requiring this optional division.

This distinction prevents a false extra arithmetic obligation:
rounding a direction with valuation v need not take place in a short
basis of the intersection with the exact valuation subspace. The
exponential scale in (2) pays for the new low coefficients directly.

## The signed cone provides the needed robust margin

Use M>=64 and L=floor(5M/8). Suppose a real
contact direction in the short span, after removing z^v, has
denominator A of degree ell<=L-v and satisfies

```text
A(0)>0, sum_(j>=1)|A_j|7^(-j)<=A(0).           (5)
```

Put K=M-v. On 1/8<q<=251/2000, the weak-cone calculation in
[contracting windows](../signed_selection/contracting_windows.md)
gives

```text
epsilon_K N(A)/|A(q)|
 <= [4000000/(243*749)] theta^K,
theta^8=(251/1000)^8(7/2)^5<1/64.
```

The prefactor is less than 32 and K>=M-L>=24. Hence this
error ratio is less than 32/64^3=1/8192. Restoring z^v leaves
the ratio unchanged. Normalizing by N(Q_*) therefore gives (1),
with a large fixed margin.

The same conclusion holds for the signed renewal direction
P=V-U, Q=(1-2z)V when V satisfies (5) after its monomial
loss. The [renewal estimate](../renewal_selection/_index.md)
multiplies the displayed error bound by at most
4/[7(1-2q)]<=4000/5243<1. These are real linear directions;
integrality is supplied by the rounding lemma, not assumed in (5).

The cofinal evaluation band is the existing one. A uniform
short-span cone theorem on that band would therefore supply the
required integer rows. Cone feasibility in the full real kernel,
or on an unrelated cofinal set, does not establish this premise.

## How much of the contact space is already affordable

At the same actual scales, the dimension estimate can be stated
without a full-basis assumption. Put r=M-L-1, u=L+1, t=u-r,
and let the integer
E>=0 satisfy E<t. For an integer H_0>=1 and binary coefficients use

```text
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
0<=h<r, 0<=j<u,
H_0^(E+1)>(2u)^r 2^[r(r-1)/2].                (6)
```

The span of integer W in ker A with ||W||_infinity<=H_0 has
dimension at least t-E. Indeed, if its dimension were at most
t-E-1, each fiber of A on {0,...,H_0}^u would have at most
(H_0+1)^(t-E-1) points, by an injective coordinate projection.
There are at most (2u)^r(H_0+1)^r 2^[r(r-1)/2] images.
Multiplying these bounds contradicts (6).

Set Q_j=c_(L+1)W_j/c_(L+1-j) and
P=(QH_M)_(<=L). These are integer contact rows with height
at most u c_(L+1)H_0. Taking the least dyadic H_0 satisfying
(6), with E=ceil(M/d) at sufficiently large actual logarithmic
scales, gives

```text
dim S>=t-E,
log_2 height of its generators<=9Md/128+O(M).   (7)
```

The proof uses r<3M/8, c_(L+1)<=2^(L+1), d=O(log M),
and d log M=o(M). The constants are uniform in the word.
The analogous renewal count is
[[theory/g1_tower/L756_renewal_degree_price/_index|L756]].
This estimate constructs a large affordable span, not the entire
contact kernel.

If the span in (7), or any larger span generated at that price,
contains a real direction as in (1) or (5), rounding produces

```text
log_2 height of the selected integer row<=9Md/128+O(M).
```

This is below the allowed leading price (M/4)d log_2 3. Entering
the normalized integer kernel again, if desired, costs at most
another factor c_(L+1)<=2^(L+1), already within O(M).

## The geometric premise is still missing

For a rational subspace S of contact rows define

```text
sigma_q(S)=max { |Q(q)| : (P,Q) in S, N(Q)<=1 }.
```

The maximum exists: Q determines P, and the normalized coefficient
set is compact. The new implication is that sigma_q(S)>=2 epsilon
for a span of height-H integer rows suffices at the price (2).
This is a real convex optimization problem on that particular span.
It is not a dimension-only theorem about arbitrary subspaces.

A canonical sufficient target uses S_H, the real span of all integer
contact pairs of the required degree whose joint height is at most
H=D^(M/4)exp(cM), for one absolute c. Prove
sigma_q(S_H)>=2 epsilon on the stated cofinal band, uniformly in
the binary word. A finite independent subset of its integer rows
then supplies the generators of the lemma. This target does not
require the smaller particular span produced by the counting proof
to be good. It also does not require the count's smaller leading
height constant to suffice. The factor-two margin is a robust
sufficient condition; it is not asserted to be necessary for every
strictly escaping row.

[[theory/g1_tower/L749_relative_slab_subspaces/_index|L749]]'s
masked spans can have large dimension and very small sigma,
including with affordable generators. They do not contain the good
unmasked direction. L756's actual binary family can have a proper
affordable span, while its period direction does satisfy (5).
Thus neither a full short basis nor a free intersection with an
arbitrary good real direction can be inserted into the proof.

## A dual alternative on the real valuation subspaces

For a fixed affordable span S and 0<=v<=L, let T_v consist of its
denominators with Q_0=...=Q_(v-1)=0. These are real intersections;
they need no separate short integer bases. At the actual scales
M>=L+2, no nonzero monomial denominator can occur in a contact row:
the coefficient of QH_M at L+1 would be nonzero. Therefore

```text
B_v(Q)=sum_(j>v)|Q_j|7^(v-j)
```

is a norm on T_v. Put kappa_v=0 if T_v is zero and otherwise

```text
kappa_v=max { |Q_v| : Q in T_v, B_v(Q)<=1 }.
```

The maximum exists. A weak-cone direction of valuation v belongs
to S exactly when kappa_v>=1. If kappa_v<1, there are real
numbers a_(v,j), j>v, such that

```text
Q_v=sum_(j>v)a_(v,j)Q_j for every Q in T_v,
|a_(v,j)|<=kappa_v 7^(v-j).                    (8)
```

Indeed, projection to the tail coordinates is injective on T_v,
and Q_v is a linear functional of norm kappa_v on that image
with its weighted l1 norm. Finite-dimensional norm-preserving
extension gives (8); equivalently, it is the dual of the displayed
finite linear program. Conversely, (8) with kappa_v<1 rules out
the cone by the triangle inequality. Thus failure at every valuation
has explicit dual identities, not merely a failed integer search.

The rounding lemma applies to a successful real direction in any
T_v using generators of S, even if its rounded valuation changes.
The outstanding binary argument may therefore work with the real
filtration T_0,...,T_L. It would have to control these dual identities
through the exact overlapping binary coefficients and the maximal
affordable-span condition. No such transfer or total-delay bound is
asserted here. Dual certificates for failure of this sufficient cone
would still not refute every possible strictly escaping row.

The [cofactor and saturation attempts](selection_attempts.md) test
two ways of providing that missing membership. The first still
pays a quadratic coefficient logarithm. The second encounters an
unpriced evaluated multiplier when combining different functions.
Neither supplies the binary structural separation needed for all
words. The rounding implication is complete at author standing;
the uniform real-width premise, the full supplier and L527 remain
open. Its eventual positive-realizer use retains exactly y=Z_k-1
and the provisional height and membership fragments in the owning
sketch; it gives no signed-rational irrationality assertion.

The [exact evidence](evidence/_index.md) checks a denominator-clearing
control and a rounded direction whose valuation changes. It tests
the construction and its prices, not the missing uniform premise.

The [positive-generator construction](../positive_cones/_index.md)
gives another sufficient real-direction class for the same lemma.
The sum C_7+B_4 contains the weak cone and has a uniform
factor-two margin on the same band. Its failure in S_H is
equivalent to one functional annihilating S_H and strictly positive
on every generator of both cones. This includes all valuations
without requiring a short basis of any T_v. The
[generic transfer calculation](../positive_cones/failed_suppliers.md)
does not price repeated shifts, and the new dual has not been
excluded in the affordable span. The rounding statement itself
requires no change.
