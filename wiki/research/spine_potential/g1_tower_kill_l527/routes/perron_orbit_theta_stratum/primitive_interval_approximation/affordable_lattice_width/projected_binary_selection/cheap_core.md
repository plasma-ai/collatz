---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/cheap_core
title: A cheap complete core and a degree-sensitive scalar exit
desc: |
  An integer-cube argument bounds the degree of a common rational model
  by 3M/8+o(M). Primitive reduction keeps a full-contact row inside the
  original price. Small denominator degree then supplies literal escape
  without a pole-location hypothesis.
tags: []
sources: []
created: 2026-10-21T16:57:52Z
updated: 2026-10-21T16:57:52Z
---

# A cheap complete core and a degree-sensitive scalar exit

***

This is an author-recorded argument by Plasma AI. Use the exact scales,
integer contact lattice, height convention and literal interface in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|supplier sketch]].
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/_index|complete-prefix theorem]]
is an author-standing input. The conclusion below is a reduction and a
conditional supplier. It does not bound the scalar for every binary word.

## 1. Construction and inclusion in the original paid span

Let M>=L+2, u_0=L+1, r_0=M-L-1 and let c_0,...,c_(M-1)
be the actual binary-product coefficients. For an integer T>=1 set

```text
h_0=2^(MT), B=u_0 c_(L+1)h_0,
A_(h,j)=c_(L+1+h-j)/c_(L+1-j),
0<=h<r_0, 0<=j<=L.
```

The entries of A are integers in [1,2^h]. If W is integral,
AW=0 and ||W||_infinity<=h_0, set

```text
Q_j=[c_(L+1)/c_(L+1-j)] W_j,
P=(Q H_M)_(<=L).
```

The factors in brackets are integers. The equations AW=0 are
exactly the remaining contact equations after multiplication by
c_(L+1). For n<=L, monotonicity of c gives

```text
|Q_j|<=c_(L+1)h_0,
|P_n|<=sum_(j<=n) c_(L+1)h_0 c_(n-j)/c_(L+1-j)
       <=u_0 c_(L+1)h_0=B.
```

Thus every such cube difference produces an original order-M,
degree-L integer row at joint height B.

Construct the certified last-cutoff prefix U=V_B. Its nonzero
generators have height at most B_0=F_L B, where
F_L=2u_0 2^ceil(t/2) and t<=u_0. It contains S_B, including
all the cube differences just constructed. This use requires the
saturated integer kernel and its integral right inverse, not a
row-wise clearing of a rational kernel basis.

At the logarithmic scales take T=floor(sqrt(d)). Then

```text
log_2 B_0 <=MT+(3/2)(L+1)+O(log M)=o(Md).
```

Consequently B_0<=H=D^floor(M/4) eventually. Every generator
of U then belongs to S_H and hence to the original complete
priced span V_H. This inclusion does not assume that V_H is
the full kernel or that V_H=S_H.

The cube argument also proves nonemptiness eventually. The
image count in the next section is less than (h_0+1)^u_0,
since u_0-r_0=M/4+O(1), whereas its additional logarithmic
cost is O(M^2) and log_2(h_0+1)>=MT.

## 2. A common model has degree at most 3M/8+o(M)

Suppose the integral generators of U have rank one over Q(z).
Choose a coprime integral
pair (P_*,Q_*) for its rational function, and put
p=max(deg P_*,deg Q_*). Let e be the order of
Q_* H_M-P_* at zero, capped at M, and put

```text
v=M-e, ell=p+v, m=M-v=e.
```

All pairs on this rational-function line are polynomial
multiples of (P_*,Q_*). Contact M forces the multiplier to
be divisible by z^v. Conversely every such multiple has the
required contact. Therefore the space of these rows at cap L
has dimension L-ell+1. In particular ell<=L and m>=M-L>0.
The coprime denominator has Q_*(0)!=0, since otherwise
positive contact would force both primitive entries to vanish
at zero.

The image of the integer cube [0,h_0]^u_0 under A has at most

```text
product_(h<r_0)(u_0 h_0 2^h+1)
 <=(2u_0)^r_0 (h_0+1)^r_0 2^[r_0(r_0-1)/2]
```

values. Within any one fiber, every difference is one of the
height-B rows in U. The diagonal map from W to Q is invertible,
so the affine span of that fiber has dimension at most
L-ell+1. Projection onto a suitable set of that many coordinate
axes is injective on the affine span. Each projected coordinate
is an integer in [0,h_0]; hence a fiber has at most
(h_0+1)^(L-ell+1) points. Multiplying the two bounds yields

```text
ell <= r_0 +
 [r_0 log_2(2u_0)+r_0(r_0-1)/2]/log_2(h_0+1).       (1)
```

For T=1 this is ell<=(57/128)M+O(log M). For the stated
T=floor(sqrt(d)) and L=floor(5M/8), it gives

```text
ell<=(3/8)M+o(M),
p=ell-v<=(3/8)m+o(m).                              (2)
```

Here m>=M-L is comparable to M, so the last remainder is
indeed o(m). The term -(5/8)v only improves the last bound.
Equation (2) does not classify the model or its poles.

## 3. Primitive analysis can be returned at full contact and price

Choose any nonzero integer generator (P,Q) of U. Divide out
its primitive polynomial gcd and then its common integer
content to obtain (P_*,Q_*), up to sign. The
[[theory/g1_tower/L750_primitive_pole_certificate/_proof|factor-height argument in L750]]
gives

```text
height(P_*,Q_*)<=C_0=2^L sqrt(L+1) B_0.
```

For clarity, the estimate follows from multiplicativity of
Mahler measure, the integer factor's measure being at least
one, and
height(T)<=2^deg(T) mu(T)<=2^deg(T)||T||_2.
Gauss's lemma supplies integrality of the quotient.

The actual additional row is

```text
R_* = z^v(P_*,Q_*).
```

It has degree ell<=L, full original contact M and joint
height at most C_0. Multiplication by z^v changes no coefficient
height. Since log_2 C_0=o(Md), eventually C_0<=H; therefore
R_* is in S_H and V_H. This is an independently priced
integer row. No division of an arbitrary real combination,
determinant or unpaid relation is used.

The entries of R_* cannot both vanish at the nonzero point q,
because the primitive pair is coprime. Thus either Q_*(q)=0
and P_*(q)!=0, giving direct literal separation, or its exact
comparison is F(q)=P_*(q)/Q_*(q). In the evaluated-collinear
branch of V_H this is the common comparison of every nonzero
evaluated paid row.

The normalized integer weights are, on this same row,
W_j=c_(L+1-j)(R_*)_(Q,j). They satisfy every normalized
kernel equation. Reversing that weight lift multiplies the row
by c_(L+1)<=2^(L+1); this exp(O(M)) cost is absorbed in
the permitted o(Md) enlargement. The literal integer and
v_2 bound therefore use the original contact M, not the
primitive contact m. There is no missing valuation loss.

## 4. A degree-sensitive scalar exit

Let s=deg Q_*. If Q_*(q)!=0, the reduced rational point
q=x/D gives D^s Q_*(q) a nonzero integer. Hence

```text
|Q_*(q)|>=D^(-s),
|F(q)|<=C_0 D^s/(1-q),
|rho|=|H_M(q)-F(q)|<2+C_0 D^s/(1-q).                (3)
```

No absence-of-poles assertion is needed. The numerator has
integer coefficients and height at most C_0, and
0<H_M(q)<1/(1-2q)<2, which proves the other inequalities.

Since Md=16k+O(d), a fixed bound

```text
s<=eta M,  eta<1/[16 log_2(3)]
```

on a cofinal set of these common-model cases implies

```text
|rho|<=2^[ (16 eta log_2(3)+o(1)) k ].              (4)
```

Choose a fixed theta strictly between 16 eta log_2(3) and
one. Together with E_k>=k, (4) supplies the scalar criterion
on that set. In particular s=o(M) suffices. The claim is
conditional on such a cofinal set; no intersection of two
unrelated cofinal sets is inferred.

For the signed literal itself, if Q_*(q)!=0 then

```text
y_k Q_*(q)+(1-u)P_*(q)
 =Q_*(q)[y_k+(1-u)F(q)].
```

The exact normalized growth |y_k|>=c_nu 2^E_k makes the
bracket nonzero eventually on the set in (4). If Q_*(q)=0,
the nonzero P_*(q) already gives a nonzero literal. Thus the
full-contact paid row R_* separates. Since R_* lies in V_H,
at least one original paid generator also separates. Its
degree, height, contact, literal valuation and integer-weight
membership are those of that same generator; width need not
pass from R_* to it.

The remaining degree range is substantial: (2) allows
s close to 3M/8, whereas (4) asks for a coefficient smaller
than 1/[16 log_2(3)]. A rank-two cheap core whose evaluated
image is a line is a separate remaining branch. Neither is
resolved by (1)--(4).
