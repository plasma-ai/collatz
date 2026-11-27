---
name: theory/models_computation/L11242_lift_index_and_useful_quotient/_proof
title: "Complete indices and two useful integer lifts"
desc: "An exact sequence pays toric elimination; Gauss reduction and nearest-plane lifting price the entire rank-two source quotient."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Complete indices and two useful integer lifts

***

## Setup and standing

This is an author proof of
[[theory/models_computation/L11242_lift_index_and_useful_quotient/_index|L11242]].
Fix J>=1, D=J+1, K=2J, p=243, q=128, R=115 and r=p/q.
Take binary digits e_0,...,e_(D+K-1) with invertible
H_J=(e_(i+j))_(0<=i,j<=J). Put

    Y_0(X)=X, qY_(i+1)(X)=pY_i(X)+R e_i.

The effective generators E in
[[theory/models_computation/L11241_integral_quadratic_source_quotient/_index|L11241]]
represent every leading-cancelled integral quadratic, preserving its
formal contact and source image. There are J toric generators of
monomial norm at most two and 2J+2 adjacent generators of norm 371.
Their contact matrix A has 2J rows and 3J+2 columns, rank 2J, and
an integer kernel Lambda of rank J+2. Its affine source-image rank is two.
We use coefficient Euclidean norm in this fixed effective basis.

## The exact obstruction to integral elimination

Partition the rows after J and the columns after J:

    A=[T U; V W]=[B C], B=[T;V], C=[U;W].

The toric square T is invertible and |det T|=|det H_J|. For an
integer adjacent vector c, the forced toric vector is
t=-T^(-1)Uc. Hence the relaxed and actual adjacent lattices are

    Gamma_0={c in Z^(2J+2): (W-VT^(-1)U)c=0},
    Gamma={c in Gamma_0: T^(-1)Uc is integral}.

Let B_sat=span_Q(B) intersect Z^(2J), and
D_B=[B_sat:BZ^J]. Equivalently D_B is the positive gcd of all
J by J minors of B, or the product of its nonzero Smith factors.
The map

    Gamma_0 -> B_sat/BZ^J, c -> Cc modulo BZ^J

is defined because the Schur equation gives Cc in span_Q(B). Its
kernel is exactly Gamma: the equation Bt=-Cc has a unique rational
solution, whose top coordinates give t=-T^(-1)Uc. Thus

    Gamma_0/Gamma embeds in B_sat/BZ^J,
    [Gamma_0:Gamma] divides D_B divides |det T|.

The second divisibility follows because det T is one maximal minor.
For an individual c, the order of its image is exactly the least
positive k making kT^(-1)Uc integral: the lcm of the reduced
denominators of its entries. This order divides D_B as well.

At J=3, word 0101110010, both D_B and the lift index are two.
At J=5, word 0010110111000101, det T=-3 and both indices are
three. In particular an odd determinant does not permit a free
integer lift. These are complete binary/native finite examples;
the [evidence](evidence/_index.md) recomputes the whole index.

For the latter word one relaxed adjacent vector is

    (282347,-862400,-811472,-230361,1237633,401625,
     -1247538,-521295,726352,1382276,-2499170,-1723920).

Its forced toric part is

    (1724555350/3,-1237904516/3,3543457532/3,
     -736366975,-2830046467/3).

Multiplying the entire graph vector by three restores integrality.
At the unchanged native source

    y_0=15773522729438881367536789215625216,
    n=4937798419650432428098473145760935,

the repaired quadratic has monomial norm 29217773265. Its normalized
original affine content is two and its primitive pair, ordered as
(coefficient of n, constant), is

    (-152303894572908169025435,-341795099043810620917219).

The primitive value is

    -752045929928712029201888240797749485818241090851065298944.

Its guaranteed and actual binary valuation are both 113. It is useful,
but its magnitude is larger than 2^113. Paying the index therefore
repairs the integer construction without producing a contradiction.

### Primitive toric columns

If D_B=1 there is an integer left inverse L with LB=I_J; this follows
by completing the primitive column lattice to an integer basis, or
by an integer Hermite transformation. Then the complete mixed kernel
is parametrized integrally by

    c in ker_Z((I-BL)C), t=-LCc.

There is no omitted congruence. The monomial lift obeys

    ||Q_(t,c)||_1 <= (371+2||LC||_(1 to 1)) ||c||_1.

Here the operator norm is the maximum absolute column sum, not the
maximum row sum. Six retained examples through J=32 verify the
whole lattice equality. At J=32, |det T|=491938936120, yet a full
integer left inverse has maximum row norm 51 and the displayed
coefficient payer is 419159. Neither its existence nor these finite
norms give a uniform useful-vector bound.

## The whole rank-two source quotient

For v in Lambda let L_v be its integral lowering from L11241, and
define its integer source coordinates by

    q^D L_v(Y(X))=A_v X+115 B_v,
    S(v)=(B_v,A_v).

Let Z=ker(S|Lambda), rank J. It is saturated in Lambda: if a nonzero
integer multiple of v has zero image, so does v. In span_R(Lambda)
let pi project orthogonally off span_R(Z). Its image pi(Lambda) is
a rank-two lattice, isomorphic to Lambda/Z. Rationality of the
subspace, or an integer basis of the quotient, proves discreteness.

Choose an integer basis of S(Lambda) and integer preimages x_1,x_2.
Apply rank-two Gauss reduction to their exact projected Gram matrix,
carrying each unimodular change back to the integer preimages. The
resulting projected basis v_1,v_2 satisfies

    ||v_1|| <= ||v_2||, 2|<v_1,v_2>| <= ||v_1||^2,
    ||v_2||=lambda_2(pi(Lambda)).

For completeness, write its Gram entries as a,b,c, where
0<a<=c and |b|<=a/2. Among vectors mv_1+nv_2 with n=+/-1,
the smallest norm is at least sqrt(c). For |n|>=2 the squared
norm is at least 4(c-b^2/a)>=4c-a>=3c. Thus every vector
independent of v_1 has norm at least sqrt(c); the basis realizes
the second successive minimum.

Take any integer basis z_1,...,z_J of the whole Z and its orthogonal
Gram--Schmidt vectors z_i^*. Define

    R_Z^2=(1/4) sum_i ||z_i^*||_2^2.

Nearest-plane subtraction of integer multiples of the z_i reduces
each lifted x_i to an integer w_i with the same projected vector.
The residual coefficient of every z_i^* is between -1/2 and 1/2.
Orthogonality therefore gives

    ||w_i||_2^2 <= ||v_i||_2^2+R_Z^2
                <= lambda_2^2+R_Z^2.

The w_i still generate Lambda/Z. Using the actual effective basis,

    ||Q_(w_i)||_1 <= 371||w_i||_1
                  <= 371 sqrt(3J+2) sqrt(lambda_2^2+R_Z^2).

Their affine images are independent. At any fixed real X, the
functional (B,A) -> AX+115B is nonzero, so at least one of the two
has nonzero evaluation there. In particular the same positive
ordinary source supplies a useful row. All torsion was already paid
by using Lambda; no hypothesis D_B=1 is required here.

## The exact native price and the remaining estimate

The original chart is y_0=(115n+251)/36. Set

    F_v(n)=115 A_v n+251 A_v+36*115 B_v,
    g_F=gcd(115 A_v,251 A_v+36*115 B_v),
    C_D=342 floor(D/2)+1/115.

L11241 gives the full quadratic content (36*115*q^D)g_F, the
primitive pair F_v/g_F and precision at least
7(K+D)+2-v2(g_F). Thus a sufficient strict condition for the useful
lift is

    (y_0+1) C_D r^D 371 sqrt(3J+2) sqrt(lambda_2^2+R_Z^2)
        < q^(2J) odd(g_F)/9.

Replacing odd(g_F) by one is a valid sufficient condition. On one
fixed hypothetical infinite native source, a cofinal estimate

    sqrt(lambda_2^2+R_Z^2) <= C(y_0) 2^(epsilon*2J),
    epsilon < 7-log2(r)/2,

would contradict ordinary integrality for large J. This estimate is
open. A small quotient covolume alone does not bound its second
minimum; a short left inverse alone does not bound the quotient
shape or the source-zero covering cost. These are missing upper
bounds, not lower obstructions to all useful rows.

All fourteen retained lifts are useful on their complete finite
native originals and fail the strict contradiction price. The
originals vary. The algebraic construction also applies to controls;
it does not exclude them without a quantitative native supplier.
The 3x-1 cycles through 5 and 17 have opposite-sign defects -1 and
-139 and zero reflected homogeneous expanding coordinate. The
5x+1 cycles through 13 and 17 have full multiplier 125/128<1.
Neither supplies the positive expanding native acquisition here.
