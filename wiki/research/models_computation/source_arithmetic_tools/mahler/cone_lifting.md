---
name: research/models_computation/source_arithmetic_tools/mahler/cone_lifting
title: "Odd constant lifting with the whole coefficient price"
desc: "An exact rounding construction separates real cone access from integral lifting; the actual constant ideal and fixed-original valuation controls limit shortcuts."
tags: []
sources: []
created: 2026-10-30T09:56:00Z
updated: 2026-10-30T09:56:00Z
---

# Odd constant lifting with the whole coefficient price

This is an author-derived continuation of the
[[research/models_computation/source_arithmetic_tools/mahler/exponent_pade|triangular-exponent contact construction]].
It gives a conditional construction, an exact obstruction inside the actual
source, and a separate fixed-positive-original control. It does not supply a
uniform useful height or settle a native application.

## Complete source and end-to-end implication

Keep the full source, including both deposits at exponent zero:

```text
q=2^10/3^8, r=2/3, z=2^38/3^27, rho=32/27,
epsilon_l=popcount(l) mod2, E_l=sum_(i<=l)epsilon_i,
C(l)=l(l-1)/2, v_l=38l+E_l, d_l=30l+E_l+15,
M_l=(7*2^(28+5l)-51*3^(15+3l))/5,
h_l=2^v_l M_l/3^d_l,
G(Q)=sum_l h_l Q^C(l), xi=-(35+(2^11/3^7)G(q))/27 in Q_2.
```

For D<R<2D+2 let L be the entire integral module of degree-at-most-D
pairs (A,B) satisfying AG-B=0 mod Q^R. The previous consumer proves
that a contact with A(0) odd and 4|A(0)|>=||A|| has a same-sign
primitive original pair, guaranteed precision 11+10R and complete height
at most 43 H 3^(8D+7), where H=max(||A||,||B||). Thus, under the
hypothesis xi=M>0 at one fixed ordinary integer,

```text
2^(11+10R)<=43(M+1)H3^(8D+7).                 (1)
```

The proposed repair is:

1. Obtain a strict real section of L at constant coefficient one.
2. Obtain an odd integral constant and small integral correction vectors
   spanning the difference between that section and an integral lift.
3. Use the rounding lemma below to obtain the useful contact with its
   whole coefficient price.
4. Bound that price by 2^(eta D+o(D)), eta<15-8log2(3), on cofinal
   R=3D/2+O(1), then apply (1).
5. Supply an unchanged-original encoding and all native prices separately.

**[GAP C1]** A uniform strict real section with controlled full norm is
not proved for this source. **[GAP C2]** A subcritical integral correction
radius and odd constant are not proved. The lemma pays both gaps jointly;
it does not infer them from a homogeneous short vector or from the image
of the constant-coordinate map. **[GAP C3]** All seven native transfers
remain open. These sufficient statements have no established converse or
strict relation to the full arithmetic target, and are not a graded
keystone. The proposed tool is constructive rounding in the complete
zero-constant contact lattice, using the actual numerator recurrence to
control its cost.

## A free odd constant pays the whole rounding error

All norms in this section are coefficient suprema of the indicated entire
polynomial tuple. Suppose v is an integral contact whose first coordinate
is an odd g>0. Let u_1,...,u_k be integral contacts with first coordinate
zero. They need not be an asserted shortest basis. Suppose a real contact
w satisfies

```text
w_A(0)=1, v-gw=sum_i c_i u_i,
alpha=||w_A||<4, beta=||w||,
E=(1/2)sum_i ||u_i||.
```

Choose the smallest positive odd m with mg>=E/(4-alpha), and set

```text
x=m v-sum_i nearest_integer(m c_i) u_i.
```

Every coordinate of x is integral, x is still a contact, and x_A(0)=mg
is odd. The full rounding error satisfies ||x-mgw||<=E. Consequently

```text
||x_A||<=alpha mg+E<=4mg,
||x||<=beta mg+E<beta(E/(4-alpha)+2g)+E.         (2)
```

This proves the useful condition and the entire coefficient bill. The
construction deliberately allows the constant to grow. It does not first
choose the smallest allowed constant and then assume its lift is cheap.
No denominator of the real section is discarded: x is an integral linear
combination of integral contacts, and the displayed rounding error pays
the change. The section may be rational with large denominators.

For example, bounds g+E<=2^(eta D+o(D)), beta=2^o(D), and
1/(4-alpha)=2^o(D) would give the desired rate through (2). A basis
of the full zero-constant lattice is sufficient, but any integral family
spanning the displayed difference works. A short vector alone supplies
no such radius.

A direct full-spanning construction does give a bound, but misses the
required rate. Put L_R=max{l:C(l)<R} and clear the rational contact
matrix by 3^(31L_R+16). Its entries have magnitude at most
C0=29*3^(31L_R+16). Add the zero-constant equation and let its rank
be s<=R+1. Choose a nonsingular s-by-s submatrix. For every remaining
column, the determinant and Cramer numerators give an integral kernel
vector; these vectors span the whole real zero-constant kernel. Hadamard's
bound gives each vector norm at most (sqrt(s)C0)^s, hence

```text
E <= (2D+2-s)(sqrt(s)C0)^s/2.
```

At fixed R/D this only gives log2 E=O(D^(3/2)+D log D), whereas
the paid consumer needs a strict linear rate. This is a failed sufficient
estimate, not a lower bound for the actual radius. Saturation or the exact
numerator recurrence may improve it, but no uniform improvement is proved.

## The actual constant ideal need not be a power of three

The exact numerator arithmetic gives

```text
M_(l+1)-32M_l=17*3^(16+3l),
M_(l+2)=59M_(l+1)-864M_l,
gcd(M_l,M_(l+1))=1.                            (3)
```

Indeed M_l is an odd integer, is prime to 3 and 17, and the first identity
proves the gcd assertion. It also yields the full deposit recurrence

```text
h_(l+2)-(z+rho*z)r^epsilon_(l+2) h_(l+1)
       +z^2 rho r^(epsilon_(l+1)+epsilon_(l+2)) h_l=0.  (4)
```

These identities retain both exponential components. They do not yet bound
the integral lift of a growing Toeplitz system.

In particular the order-two recurrence in the deposit index does not become
a fixed-order constant-coefficient recurrence in the exponent variable.
The shift C(l+1)-C(l)=l grows. More decisively, the coefficient sequence
of G has arbitrarily long zero runs between its positive triangular
deposits. An eventual recurrence of fixed order s would propagate any run
of s zeros forever, contradicting the subsequent positive deposit. Thus
G is not a rational formal power series. This exact failure rules out a
constant-size rational closure in Q; it does not rule out Mahler equations
with changed arguments. Both positive-original controls have the same
formal irrationality, so it supplies no fixed-source nonvanishing theorem.

There is a small exact obstruction to extrapolating a pure-power constant
image. At (D,R)=(2,4), the constant-coordinate image of the entire module is

```text
A(0) in 3^77 M_2 Z,       M_2=278133467051.      (5)
```

To prove necessity, put f_0=h_0+h_1. The four equations are

```text
B_0=f_0 A_0,
B_1=f_0 A_1+h_2 A_0,
B_2=f_0 A_2+h_2 A_1,
0=h_3 A_0+h_2 A_2.
```

The last equation gives A_2=-2^38 M_3 A_0/(3^30 M_2). By (3),
M_2 divides A_0. The exact ternary valuations of f_0,h_2,h_3 are
-46,-77,-107. If a=v3(A_0)<77, integrality of B_0 gives a>=46,
and integrality of B_1 forces v3(A_1)=a-31. Then the two terms of
B_2 have distinct valuations a-76 and a-108, with the latter negative,
contradicting integrality. Hence 3^77 divides A_0.

Conversely, choose

```text
A_0=3^77 M_2, A_1=0, A_2=-2^38 3^47 M_3,
B_0=f_0 A_0, B_1=h_2 A_0, B_2=f_0 A_2.
```

Every B coefficient is integral and all four equations hold, proving (5).
This rules out a pure-power image theorem over all D<R<2D+2. It does
not refute an estimate on a selected cofinal ratio, or a bound paying all
non-3 factors. In particular it does not refute [GAP C2].

## Exact denominators and binary valuations still allow positive originals

A second control keeps the actual exact denominator 3^d_l as well as
v2(h_l)=v_l. Fix M*=692223836235623, T=-(27M*+35)3^7/2^11,
hhat_0=h_0, and T_1=T-h_0. Direct calculation gives T_1<0 and
v2(T_1)=39=v_1. For l>=1 let

```text
k_l=10l+v_(l+1)+1,
a_l^0=[3^d_l T_l-2^(k_l-1)] mod2^k_l,
a_l=a_l^0 if 3 does not divide a_l^0,
    =a_l^0+2^k_l otherwise,
hhat_l=a_l/3^d_l,
T_(l+1)=q^(-l)(T_l-hhat_l).
```

The current tail denominator divides 3^d_l. After a step its denominator
exponent is at most d_l-8l, so this holds inductively at the next step.
The adjustment makes a_l prime to 3 and preserves its residue modulo
2^k_l. Thus every step has

```text
hhat_l>0, den(hhat_l)=3^d_l, v2(hhat_l)=v_l,
T_(l+1)<0, v2(T_(l+1))=v_(l+1),
T-sum_(i=0..l)hhat_i q^C(i)=q^C(l+1)T_(l+1).  (6)
```

The right side tends to zero in Q_2. This is one fixed positive ordinary
original with every rational endpoint retained, not a moving lift.

The numerator is less than 2^(k_l+1), and 3^d_l>2^(3d_l/2), so
0<hhat_l<2^(3l+19). The series remains real convergent. More precisely,
sum_(l>=1)2^(3l-C(l))<256, so Ghat(1/2)<2^28. For any contact
satisfying the same useful cone, its real remainder at q is bounded by

```text
|A(q)Ghat(q)-B(q)|<2^29 ||A|| (2q)^R.
```

For R>=20 this is less than 15delta||A||, where
delta=1/4-q/(1-q). Since Ghat(q)>15, the same-sign proof applies.
The same whole price and conductor therefore force (1) for this control.
It admits no subcritical useful rate at R=3D/2+O(1), even though both
exact valuation profiles and the logarithmic coefficient-height bounds
match the actual source.

The control does **not** preserve the actual rapidly decreasing deposit
sizes or recurrence (4). The earlier decaying control preserves that
decay but changes the denominator profile. These two controls do not
refute the conjunction of actual denominators and actual decay. Such
a joint estimate, or an estimate exploiting (3)--(4), remains a possible
repair. Neither control is asserted to encode a literal orbit.

## Complete first tests and the remaining decision

The rounding construction gives the following full contacts. Both
degree-16 rows have complete retained rounding certificates; every row
is checked against all rational coefficient equations and its original
primitive pair. These are selected witnesses, not shortest vectors.

| Source | D,R | Coefficient bits | Guaranteed K0 | Exact K | Primitive bits | Exact margin |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Actual | 16,24 | 282 | 251 | 483 | 497 | -14 |
| Actual | 32,48 | 384 | 491 | 801 | 803 | -2 |
| Actual | 64,96 | 524 | 971 | 1432 | 1348 | 84 |
| Decaying positive-original control | 16,24 | 424 | 251 | 483 | 640 | -157 |
| Decaying positive-original control | 32,48 | 569 | 491 | 802 | 982 | -180 |
| Exact-denominator positive-original control | 16,24 | 307 | 251 | 482 | 516 | -34 |
| Exact-denominator positive-original control | 32,48 | 422 | 491 | 802 | 835 | -33 |

The two retained rounding certificates have exact real sections with alpha=1.
Their beta values are respectively h_0+h_1 and h_0+hhat_1. This is
a finite computation, not a uniform section theorem. The selected lifts
with constants 3^138,3^198,3^260 in the actual degree-16,32,64 spaces
have full coefficient bit heights 277,379,517 and fail the useful cone;
this does not prove that every lift at those constants fails it.

The results decide against treating a small constant image as a free
lift, or against using only the two valuation profiles. They preserve
the free-constant construction (2). The next substantive input is a
uniform bound for its joint right side, or a different source-paid
construction exploiting the exact recurrence and joint deposit sizes.
Another finite lattice census would not provide that bound. No credible
proof of it is asserted here.

## Scope and evidence

The `cone_lifting` part of
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|the exact evidence]]
checks the complete rounding certificates, selected contacts, (3)--(6),
21 full control endpoints and the degree-2 constant-ideal witness.
The sign and quinary cycles retain their failed same-sign or acquisition
hypotheses; no coefficient-only argument is promoted to all native sources.
GE_bin R_*, the three ratio languages, switched phase sums, the full Thue
reset, fixed-u0 stabilization, native re-entry and common-endpoint tails
all retain their original endpoint, generation and uniform-price gaps.
