---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/binary_matrix_lift
title: A binary matrix lift tests the local root-price supplier
desc: |
  Parity excludes the integral conductor lift, and the full prefix
  forces every determinant-one rational lift beyond its paid budget.
  A polynomial determinant replaces its inverse by a linear scalar
  equation. The simultaneous binary and literal construction is open.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A binary matrix lift tests the local root-price supplier

This author-recorded construction by Plasma AI is the successor test
to the [arithmetic-only failure](arithmetic_control.md). It seeks a
counterexample to the uniform LOCAL relation-price assertion, within
the actual binary contact lattice. It does not seek or assert a
rational infinite Collatz realizer. Conversely, ruling out this
particular construction would not prove the uniform selector.

The integral construction below is ruled out by
[binary parity and the finite-tail estimate](matrix_normalization/_index.md).
The parity argument also rules out its larger critical-degree repair
when the normalized matrix coefficients have odd denominators. The
paid determinant-one rational construction also fails: the full prefix
forces order Md denominator bits, beyond its O(M) budget. A
[polynomial determinant](matrix_normalization/paid_pole_exclusion/nonconstant_determinant.md)
avoids that inverse identity but supplies no binary matrix or realizer.
These are tests of one specified conductor, not a representation of
all binary modules.

## The failed integral construction and its conditional price

Use the whole-plateau M,d,r,L,D,x,q,R from the parent page, and
put F=D-2^d and p=M/2. Fix

```text
B=1-z^p, A=B+zR, z^(M-1)=T B+S,
v=(A,B), w=(S-zRT,S), det(v,w)=z^M R.
```

The failed object, on a cofinal sequence of n, is a matrix U in
SL_2(Z[z]) with

```text
U(0)=I,             deg U=t=o(M/d),
log_2 ||U||_1<=2M+o(M),                            (1)
```

where the norm sums the absolute values of all coefficients of all
four entries. Let (A_U,B_U)=Uv and H_U=A_U/B_U. Require

```text
H_U(z)=sum c_i z^i,  c_0=1,
c_(i+1)/c_i in {1,2},       0<=i<M-1,              (2)
B_U(q)!=0,
xi=-(F/D) A_U(q)/B_U(q) in Z,
2^(2M)<=xi<2^(2M+1).                              (3)
```

The particular xi in the arithmetic control may be prescribed to
retain its genuine previous segment. Matrix (5) of that control
already meets (1),(3), with degree three and coefficient logarithm
2M+O(d), but fails (2). All these tests are exact, not numerical
pole or small-singular-value tests.

Conditions (1)-(3) are incompatible. The implication below records
why this is a consequential test and which price a different
polynomial-determinant construction must preserve.
Both Uv and Uw have integer coefficients, cap L and contact M,
because their degrees are at most p+1+t<L eventually. Their
coefficient logarithms are at most 2M+o(M). The determinant is still
z^M R, and their evaluations are nonzero and collinear.

For any cap-L integer contact row not on that evaluated line, repeat
the all-row argument of the control. At q both model entries have
the factor (D^p-x^p)/D^p, followed by values of integer polynomials
of degree at most t. Clearing powers of D again proves divisibility
by N=D^p-x^p. The model Uv has degree at most p+t, so the
residual degree is at most L+p+t-M. Its coefficient height C satisfies

```text
C >= (1-q)N/[S_U D^(L+p+t-M)],
S_U=||A_U||_1+||B_U||_1,
log_2 C >= (r+1-t)log_2 D-2M-o(M)>6M.             (4)
```

The final inequality uses t d=o(M) and log_2 3>3/2. Thus every
coefficient-height-2^(6M) row is on the same evaluated line.

Condition (2) now supplies the genuine weight lattice. If e_j are
its exponents, multiplying Uv and Uw by 2^e_L gives integral weights:
2^e_j divides every resulting denominator coefficient. The weight
heights have logarithm at most

```text
e_L+2M+o(M)<=3M+o(M)<4M.                          (5)
```

The same scalar preserves contact, cap and nonzero determinants.
Conversely every row of weight at most 2^(4M) has coefficient height
below 2^(6M), by the binary convolution estimate. Equation (4)
therefore applies to the ENTIRE paid weight cube. Its polynomial
module has rank two and minimum R-order exactly one, with no paid
independent evaluated row. An exp(O(d^2)) repair starting from the
displayed rows would still lie inside 2^(4M), contradicting (4).

This would refute a local relation-only supplier from those binary
and comparison hypotheses at the displayed paid stage. Polynomial
rank two at the initial height 2^M is not asserted; refuting a
theorem restricted to that initial branch would require that extra
test. The construction would not exclude an additional
literal exit using the exact global prefix, the actual E_k, or the
fact that all windows come from one fixed original seed. No such
global compatibility is a premise or conclusion of this construction.

## A fixed-degree lift is impossible

There is a proved obstruction before attempting that interpolation.
Let U have degree at most t, U(0)=I and determinant one, and write
m=t+2. Define the low-degree rational function

```text
G(z)=[U_11(z)(1+zR)+U_12(z)]
     /[U_21(z)(1+zR)+U_22(z)].                    (6)
```

Its numerator and denominator have degrees at most m, its denominator
has constant one, and its fraction is reduced. Reduction follows
also by applying U^(-1): an everywhere common factor would divide
both 1+zR and 1. Since

```text
A/B-(1+zR)=z^(p+1)R/(1-z^p),
```

the series G and H_U agree through degree p. At q they have the
same value whenever the latter denominator is nonzero, because
R(q)=0. Thus (2) makes the first p+1 coefficients of G binary.

The quadratic propagation argument in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/dyadic_contact|finite
dyadic contact]] extends to the possible polynomial part as follows.
Let b be the reduced denominator degree of G. If b>=1, its tail
starting at j_0=max(0,deg numerator+1-b) is a proper rational series
of denominator degree at most b. Its quadratic error sequence
(a_(j+1)-a_j)(a_(j+1)-2a_j) obeys a recurrence of order at most
b(b+1)/2. Hence a binary prefix of length

```text
j_0+b(b+1)/2+1 <= m(m+1)/2+2                     (7)
```

forces the entire tail to be binary. The preceding coefficients
already are binary, so all coefficients satisfy 0<a_j<=2^j.
If b=0, G is a polynomial of degree at most m and a longer positive
binary prefix is impossible. This handles that boundary separately.

Consequently, if

```text
p+1 >= (t+2)(t+3)/2+2,                            (8)
```

then G is analytic and positive for 0<z<1/2, and 1<=G(q)<2.
The reduced denominator cannot vanish there. Formula (6) at q
then shows that H_U(q)=G(q), so its literal comparison is negative
and bounded. It cannot meet (3).

Thus a successful lift must have t>=sqrt(M)-O(1) for p=M/2.
This quadratic argument alone leaves room below o(M/d). The
stronger parity argument in [matrix normalization](matrix_normalization/_index.md)
requires t>M/4-2 for this integral conductor and closes that room.
The quadratic argument remains relevant to rational normalizations,
where its proof is unchanged. These restrictions concern this
specified construction, not all binary contact modules.

## The triangular failure and the paid successor

The integral object is excluded. The determinant-one rational test uses
W in M_2(Z[z]), W(0)=C I, det W=C^2 and C even, with
deg W<=ceil(4M/(3d)) and log_2||W||_1<=2M+o(M). Its binary
prefix, integral comparison and paid all-row implication are
specified in [the scalar normal form](matrix_normalization/_index.md).
The full-prefix pole argument there excludes this paid object too.
An unpriced rational matrix is not that object.

An even stronger failure holds for the direct triangular repair of the
control. Keep its lower shear fixed and replace its upper entry by an
arbitrary integer polynomial T with T(0)=0:

```text
U_T = [ 1   0 ] [ 1   T ]
      [ zR  1 ] [ 0   1 ].                        (9)
```

If the first p+1 coefficients of H_U are binary, then

```text
deg T>=p,        ||T||_infinity >= (x-12)^p.       (10)
```

Here x>=128, as holds in these windows. To prove this, write H for
that Taylor prefix and a_j for the coefficients of its formal inverse.
Since H_0=1 and |H_j|<=2^j, coefficient recursion gives
|a_j|<=4^j. Set

```text
f=H/(1-zR H),
1/f=1+(x-c_1)z+(a_2-D)z^2+sum_(j>=3)a_j z^j.
```

All equalities are needed only through degree p. Put lambda=x-12.
The recursion for f_n and induction on n show

```text
|f_n|>=lambda |f_(n-1)|,     n>=1.
```

Indeed the term -(x-c_1)f_(n-1) has magnitude at least
(x-2)|f_(n-1)|. All other terms together have magnitude at most

```text
[(D+16)/lambda+sum_(j>=3)4^j/lambda^(j-1)]|f_(n-1)|
 < 10 |f_(n-1)|,
```

because D<8x and x>=128. The base case is |f_1|=x-c_1.
The relation H_U=(A/B+T)/(1+zR(A/B+T)) gives
T=f-A/B. Through degree p, A/B=1+zR. Therefore T_1=c_1,
T_2=x^2-2xc_1+c_2>lambda^2, and |T_j|=|f_j|>=lambda^j
for 3<=j<=p. This proves (10). In particular its height logarithm
is at least (a-o(1))p, far above 2M when p=M/2 and d grows.
There is no cheap long-prefix repair within (9), even before requiring
the large positive literal value. The exact evidence checks this
coefficient recursion on binary prefixes; the universal inequality
is the argument above.

One failed parametrization starts with the arithmetic control's
matrix and composes elementary shears with entries zR F(z). These
preserve the evaluation at q and the constant matrix. They do not
preserve binary coefficients automatically: the first coefficient
changes only by a multiple of x. The full future residue constraints
and every subsequent coefficient therefore belong to the interpolation
problem. Clearing their denominators after a rational solution is not
a permissible unpriced repair. This gives a concrete first failure
test before attempting long prefixes. Varying only the upper entry
while keeping the lower shear fixed has already been ruled out by
(10); a new construction must change that restriction.

For the determinant-one rational test, a normalized scalar pair P_0,Q_0
determines the ENTIRE tested prefix as
P_0/Q_0+z^(p+1)R/Q_0^2 modulo z^(2p). Every Bezout representative
has that same prefix and value at q. The retained even-denominator
control has a long binary first half but fails the first correction;
changing only the Bezout choice cannot repair it. More strongly,
full binary contact forces every such inverse beyond the permitted
coefficient price. The next [polynomial-determinant test](matrix_normalization/paid_pole_exclusion/nonconstant_determinant.md)
uses Q H_M-P=z^(p+1)R modulo z^M instead; its full binary
prefix, paid matrix and literal comparison remain open.

The known two-clock continuations have bounded positive values and
do not supply (3). The same-modulus pole exclusion remains a relevant
test, with no mixed-modulus theorem assumed. The direct attack on
the complete binary relation price remains available. These are
related tests of one hard link, not independent method families or
accepted solutions.
