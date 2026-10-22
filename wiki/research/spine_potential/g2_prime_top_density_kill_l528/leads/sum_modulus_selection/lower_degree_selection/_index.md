---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection
title: Lower-degree families and the cost of scalar coordinates
desc: |
  A lower-degree family pays for every admissible polynomial shift and
  supplies rational joint-root escape. A bilinear integral construction
  has an explicit sufficient cost. A finite normal prefix defeats a
  stronger global scalar-map bound, leaving actual-source selection open.
tags: []
sources: []
created: 2026-10-21T15:31:00Z
updated: 2026-10-21T15:51:02Z
---

# Lower-degree families and the cost of scalar coordinates

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/lower_degree_selection/evidence/_index|evidence/]]: Reconstructs a complete integral scalar-image lattice from 66 short
order vectors and certifies its first minimum. Checks four paid
polynomial repairs and the lower-degree rounding boundaries.

***

**Standing.** Author investigation by Plasma AI. The lower-degree
construction, conditional bilinear supplier and finite scalar-image
bound below are author-recorded. They provide no uniform integral
selector, independent verification or solution of L528.

The target is the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|actual-degree weighted consumer]].
The construction reserves degree for polynomial multipliers before
selecting a joint root. It therefore permits the polynomial repairs
that defeat costly constant relations. The unpaid step is an integral
output estimate on one fixed hypothetical infinite positive source.

## Fixed source and coordinates

Fix one hypothetical infinite positive literal 222/322 orbit, with
0 mapped to 222, 1 to 322, anchor Z=y+1, actual individual depths,
and one even shortcut after each depth. Put

~~~text
S_j=sum_(i<j) eta_i, b_j=(2/3)^S_j, F=sum b_j X^j,
x=512/729, C=729X-512, A=217-128Z_0, F_2(x)=A/217.
~~~

The source and A are fixed while the level varies. Real and 2-adic
evaluation of F are not identified. At a normal index s use

~~~text
det(b_(i+j+1))_(0<=i,j<s) != 0,
r=ceil((2s-1)/3), N=3r+1, d=2r, n=d+1,
a=d+ceil(r/2), m=min_(0<=k<=d)(S_(a-k)-S_(d-k)),
L_k=2^[S_a-S_(a-k)]3^[S_(a-k)-m],
Q_u=sum L_k u_k X^k, P_u=trunc_d(Q_u F), R(u)=(Q_u,P_u),
A_N={(Q,P) in Q[X]^2: QF-P=0 mod X^N},
H_p=n^(4p)3^(pr),
U_p=span_Q{R(u):u in Z^n, R(u) in A_N, ||u||<=H_p}. (1)
~~~

Write A_N[D] for its pairs of maximum degree at most D.
The norm is the maximum absolute centered coordinate. Every bounded
integer vector is included in U_p. A degree-D pair is padded in these
same coordinates; its center and lift are not recomputed.

[[theory/g2_divergence/L777_uniform_weighted_order_height/_index|L777 supplies
unbounded normal indices for the hypothetical positive source]].
[[theory/g2_divergence/L778_centered_weighted_short_span/_index|L778 supplies
the integral lift, fiber count and valuation]], and
[[theory/g2_divergence/L783_weighted_root_division/_index|L783 supplies
integral joint division by C with norm contraction 217]]. These are
author-tier-0 premises. The cited actual-degree consumer forces

~~~text
A Q_u(x)-217P_u(x)=0
if ||u|| <= K n^c 729^(d-D) H_4,                    (2)
~~~

at every sufficiently large aligned level, for fixed K>0 and c>=0.
Its threshold depends on the fixed A,K,c. The strict exponential
comparison is 3^18<2^29. Finite cylinders with changing anchors do
not supply that eventual hypothesis.

## A lower-degree family with all shifts paid

For r>=128 set

~~~text
h=ceil((d-s)/2), t=floor((d-s)/2), D_0=d-h=s+t,
H_mid=n^7 3^ceil(7r/4),
K_mid={u in Q^(D_0+1): R(u) in A_N, deg R(u)<=D_0},
S_mid=K_mid intersect Z^(D_0+1) intersect [-H_mid,H_mid]^(D_0+1),
U_mid=span_Q{R(u):u in S_mid}.
~~~

In this definition the numerator is still computed in (1), and its
coefficients above D_0 must vanish. There are D_0+1 denominator
columns and r+h convolution equations, at j=D_0+1,...,3r.
With z=j-a and e=S_(j-k)-S_(a-k), their normalized entries are

~~~text
2^e 3^(z-e)             if z>=0,
2^(-z+e) 3^(-e)         if z<0.                     (3)
~~~

They are positive integers at most 3^|j-a|. The total row exponent is

~~~text
sigma_h=floor(r^2/4)+h ceil(r/2)+h(h-1)/2.           (4)
~~~

Let rho be the row rank and c_mid the codimension of U_mid in
K_mid. Apply the box-fiber proof of L778 to (3). Two points in
one fiber of the box {0,...,H_mid}^(D_0+1) differ by a member of
S_mid, so that fiber lies in an affine translate of U_mid. A
coordinate projection injects that affine space into dim U_mid
coordinates. Counting the images of rho independent rows gives

~~~text
(H_mid+1)^c_mid < (D_0+1)^rho 3^sigma_h,
rho<=r+h.                                         (5)
~~~

Indeed, each row has fewer than (D_0+1)(H_mid+1)3^|j-a|
possible values; the sum of the selected row exponents is at most
sigma_h. Put k_0=s-r-h. Alignment gives 2s-3r in {-1,0,1}, hence

~~~text
h<=r/4+3/4, k_0>=r/4-5/4,
sigma_h<=13r^2/32+9r/16+9/32,
(7r/4)k_0-sigma_h >= (r^2-88r-9)/32 > 0,
7k_0-(r+h) >= r/2-19/2 > 0.                        (6)
~~~

Thus H_mid^k_0 exceeds the right side of (5), and c_mid<k_0.
This is an integer height argument, not a rational dimension count
alone.

The
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/module_saturation/_index|predictable-degree argument]]
gives a reduced basis of A_N with degrees nu_1+nu_2=N and
s<=nu_i<=s+2. Therefore dim K_mid=2D_0-N+2=r-2h+1.
A rank-one polynomial submodule has at most D_0-s+1 dimensions
in degree D_0. Since

~~~text
dim U_mid > (r-2h+1)-k_0 = D_0-s+1,
~~~

M_mid=Q[X]U_mid has rank two. Its reduced basis degrees are at
most D_0. Write its determinant, up to a nonzero constant, as
X^N D_mid. The same degree formula proves

~~~text
delta_mid=deg D_mid <= c_mid <= k_0-1 <= t.           (7)
~~~

The last inequality uses k_0-t=2s-3r<=1.

Write Y=2X. Multiplication by Y is integral in the original
centered coordinates and has operator norm at most three: the
coordinate ratio is 2L_(k-1)/L_k, either 2 or 3. Also

~~~text
ceil(7r/4)+t<=2r+1,
3^t H_mid<=3 n^7 3^(2r)<=H_2.                       (8)
~~~

Consequently **all** pairs Y^j R(u), with u in S_mid and
0<=j<=t, belong to the actual H_2 box, and their degrees are at
most D_0+t=d-epsilon, where epsilon=h-t is 0 or 1. Their
rational span is contained in U_2; equality is not asserted.

## The exact rational escape

Under (2), every row of S_mid evaluates on the line
A Q-217P=0. Its evaluated rank is one. Rank zero would let a
nonzero bounded row of least degree divide jointly by C, remaining
in S_mid at smaller degree by L783. Hence

~~~text
e_mid=v_C(D_mid), 1<=e_mid<=delta_mid<=t.             (9)
~~~

This e_mid belongs to M_mid. It is not identified with the first
useful multiplicity of U_2, and no bound e_mid<r/8 is used.

Choose R_0 in S_mid with Q_0(x)!=0. Some R_1 in S_mid has
v_C det(R_0,R_1)=e_mid. Otherwise

~~~text
Q_0 det(R_i,R_j)=Q_i det(R_0,R_j)-Q_j det(R_0,R_i)
~~~

would force every generator minor to have an extra factor C, since
Q_0 is a unit at C, contradicting the determinant ideal of M_mid.
Let f, of degree less than e_mid, represent Q_1/Q_0 modulo
C^e_mid. Both entries of R_1-f R_0 are divisible by C^e_mid.
The determinant with R_0 shows that its quotient evaluates off the
line. All degrees fit (8), since e_mid<=t. In fact the quotient
has degree at most D_0-1: the numerator has degree at most
D_0+e_mid-1 before division. Rational multipliers can be cleared
to integral centered coordinates without changing this degree,
but this argument does not bound their cost.

## A bilinear integral supplier and its price

Consider the full low-degree space V=A_N[N-s]. For S in V define

~~~text
phi_S(R)(X)=det(S,R)/X^N,
psi_S(R)(Y)=phi_S(R)(Y/2),
w(psi)=sum_j |psi_j|3^j.                            (10)
~~~

For R of degree at most D_0 the scalar polynomial has degree at
most t. Its coefficients may be rational. Integrality here means
that psi, the polynomial in Y, has integer coefficients; integrality
of phi in X alone does not pay centered multiplication.

These are all polynomial-module-linear maps from A_N to Q[X]
that send A_N[D_0] into polynomials of degree at most t. To see
this, take a reduced basis B_1,B_2, with determinant c X^N.
For a map phi with that degree property, testing
X^(D_0-nu_i) B_i gives deg phi(B_i)<=nu_i-s. Then

~~~text
S=(phi(B_2)B_1-phi(B_1)B_2)/c
~~~

lies in A_N[N-s] and phi=phi_S. No normal-basis height assertion
is used in this exhaustion.

For any two inputs there is an exact bilinear identity

~~~text
phi_S(R_0)R_1-phi_S(R_1)R_0
    = -[det(R_0,R_1)/X^N] S.                        (11)
~~~

Take the pair in (9), and choose S(x) off the fixed line. Suppose
psi_S(R_0) and psi_S(R_1) are integral and each has w at most B.
The left side of (11) is then an integral centered order-N pair,
of degree at most d-epsilon and norm at most 2H_mid B. It is
jointly divisible by C^e_mid, and its quotient evaluates off the
line. Repeated L783 division gives degree at most d-epsilon-e_mid
and norm at most 2H_mid B/217^e_mid. Thus the sufficient bound is

~~~text
B <= K n^c 729^epsilon H_4 (217*729)^e_mid/(2H_mid),
217*729=158193,                                     (12)
~~~

with fixed K,c. At unbounded aligned levels of the fixed source,
(12) would contradict (2) and close the local weighted exclusion.
It would still need the remaining full L528 composition.

One stronger way to supply (12) would bound two maps (10) on
**every** member of S_mid, with integral scalar coefficients and
independent evaluated S directions. At least one direction would
escape the unknown line. This stronger global-map requirement is
the finite test below. The supplier (11)--(12) itself only needs
one map on its selected two inputs. It may depend on that pair and
the actual source.

## A finite obstruction to the stronger map cost

The [retained witness](evidence/assets/lower_degree_control.json)
uses r=129, s=194, N=388, D_0=226, h=t=32 and epsilon=0.
Its 387 binary symbols are the first 387 symbols of the retained
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/normal_index_height|normal-plane source]].
The witness contains 66 independent centered integral vectors of
degree at most 226 and order at least 388, with maximum coordinate

~~~text
H_B=1930755167550 < H_mid.
~~~

The exact reconstruction checks normality, both degree bounds and
every convolution equation. Since dim K_mid=66, these vectors
span K_mid rationally. Their evaluated rank is two. In particular,
this prefix does **not** satisfy the hypothetical forcing-line
condition. A positive literal finite cylinder exists and is checked;
no infinite positive source is asserted.

Here N=2s, so V is the entire two-dimensional normal space.
For each S in V concatenate the 33 coefficients of psi_S on each
of the 66 retained inputs. Let E be this rational image plane in
Q^2178. Any global integral map produces a vector in
E intersect Z^2178. The evidence reconstructs E from the source
and inputs, then saturates this entire plane before measuring it.
Thus the following bound concerns every integral map in the class,
not two emitted primitive normal rows or a chosen integral basis.

For clarity, the exact saturation and length certificate are elementary.
Given independent integer image rows U,V, make U primitive. Choose
an integral covector a with a.U=1, put q=a.V, and let
g=gcd(V-qU). Then U and (V-qU)/g form a basis of
E intersect Z^2178: subtracting (a.W)U from any integral W in E
leaves a multiple of the primitive vector (V-qU)/g. Reducing q
modulo g merely changes the second row by an integer multiple of U.
After integral Gauss reduction, write

~~~text
aa=U.U, bb=U.V, cc=V.V,
2|bb|<=aa<=cc.
~~~

Every nonzero mU+nV has squared length at least
aa(m^2-|mn|+n^2)>=aa. The recomputed aa has 3115 binary digits
and satisfies aa>2178*2^3102. Hence every nonzero integral image
has a scalar coefficient of absolute value greater than 2^1551.

Even charge the input norm in (11) by the much smaller actual H_B,
and give the map the largest multiplicity e=t. With K=1,c=0 the
most generous such allowance is

~~~text
B_actual=floor(H_4*158193^32/(2H_B)) < 2^1457.
~~~

The evidence verifies aa>2178*B_actual^2 exactly. Using H_mid
instead gives an allowance of only 1084 binary digits. The stronger
global-map cost therefore fails at this finite level even after
full integral saturation, with all primes included. The weight w
is at least the largest scalar coefficient, so it fails as well.

This does not refute (12) on the selected pair, a direct norm bound
on the output of (11), any eventual K n^c bound, or an actual-source
selector. It also supplies no counterexample at original full,
untrapped 5-or-23 jump windows with E_r<r/10.

## A paid polynomial repair on the same degree slice

The bilinear operation has a positive control on the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/degree_budget/_index|one-event constant-relation family]].
Keep r=129, s=194, D_0=226, but let the source have its only
one at s-1. Set

~~~text
B_1=(3(1-X),3-X^s),
B_2=(2X^s-3,-3 sum_(j=0..s-1)X^j),
det(B_1,B_2)=2X^(2s), J=2C,
M=floor(H_mid/(8*3211^(e+1))),
R_0=M B_1+J^e B_2,
R_1=(MJ-1)B_1+J^e X B_2.
~~~

For each e in {1,2,4,8}, the evidence checks both rows in S_mid.
They evaluate on the B_1 line. With S=B_2, (10) gives
phi_S(R_0)=-2M and phi_S(R_1)=-2(MJ-1). These scalars are
integral polynomials in Y. Their maximum weighted norm is
2(3211M+1), and (11) becomes

~~~text
-2M R_1+2(MJ-1)R_0
   = -2J^e[1+M(X-J)]B_2.
~~~

The joint quotient is -2^(e+1)[1+M(X-J)]B_2. Its evaluation
is off the B_1 line, and its centered norm, order and actual
degree pass (2)'s budget with K=1,c=0.
The coefficient bound (12) also passes in each case. This tests
an affordable polynomial repair using the specified inputs; the
source's whole short family already has independent evaluations.
It supplies no example of the actual eventual forcing hypothesis.

## Post-mortem and the remaining construction

The attempt paid degree and polynomial shifts first, then sought
cheap scalar coordinates on the whole short family. The rational
and bilinear steps work. The proposed source-only coefficient
allowance fails on the full scalar-image lattice at the retained
finite prefix. Clearing primitive normal rows is not the only
problem: even allowing every rational normalization of every map
leaves large simultaneous integer scalar values.

The same inputs already have short independent evaluations, so
this failure is unnecessary cost imposed by the global-map
certificate. Retrying a different normal basis cannot repair its
all-map lower bound. Reopening that certificate requires a stated
use of the actual fixed-source forcing condition or a quantitatively
different eventual bound. It is not a reason to discard the
lower-degree family or polynomial cancellation itself.

The remaining bet is to select a joint root using the whole paid
family (8), bounding the **actual centered output** after its exact
polynomial relations, or to construct a short class in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|actual intrinsic quotient]].
A pair-dependent version of (11) is another sufficient option.
Each must preserve integrality, order, degree and off-line
evaluation at unbounded levels of the same fixed source. No such
uniform estimate is proved here. The original-sign height and
same-prime jump conditions remain separate obligations.

One exact output lattice makes the next test concrete. Let U_sh be
the rational span of all shifted pairs following (8), and put e=e_mid. In the
unchanged original centered coordinates define

~~~text
J_e={V in A_N[d-epsilon-e]: V is centered integral,
                         C^e V in U_sh}.            (13)
~~~

The rational escape argument, followed by integer scaling, gives
an off-line element of J_e of degree at most D_0-1, with no height
bound. The target is an off-line element satisfying (2). In
particular, degree D_0-1 would permit norm
K n^c 729^(h+1)H_4. This is a sufficient output budget, not a
proved minimum estimate. Membership uses the full rational U_sh;
it does not require an integral combination of one selected basis.
If a presentation by multipliers is used, exact polynomial relations
between presentations must be removed before measuring the output.
The finite scalar-map lower bound above is not a lower bound for
this lattice or its quotient by the seed line. Nor is the correction
bound for the previously defined intrinsic quotient automatically
a bound for this smaller lattice; its hypotheses would need to be
checked again.

## Evidence and verification scope

The [evidence entry point](evidence/main.py) reconstructs the finite
source, centered pairs, complete scalar image, its saturation and
the exact minimum certificate. It also checks polynomial-shift
cancellation on the one-event control and relevant rounding
boundaries. The [coverage account](evidence/_index.md) states the
domain and limitations. The proofs above, including the unbounded
conditional implication, are author-recorded rather than certified
by a finite replay.
