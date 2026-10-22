---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/arithmetic_control
title: Large literal values do not pay a generic full-module conductor
desc: |
  Proper integer-series rows have a positive integer comparison of
  size 2^(2M), a growing genuine preceding segment, and full-module
  defect at most six. Every independently evaluated row exceeds
  the complete coefficient budget. Their future prefix is not binary.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# Large literal values do not pay a generic full-module conductor

This author-recorded construction by Plasma AI tests the arithmetic
relaxation of [selective root repair](_index.md). It concerns the
complete set of integer contact rows, not a bad selected pair. It
retains properness, a positive integral comparison and actual preceding
Collatz hops. It fails the binary future coefficient condition at the
first coefficient, so it does not refute the binary selector or L527.

## An integer comparison with a genuine preceding segment

Use M=2^n, d=n+6, r=ceil(7M/d), L=M-r-1 and
D=3^d, x=2^(floor(d log_2 3)-2), q=x/D, F=D-2^d.
All asymptotic assertions below are for sufficiently large n.
Put h=floor(M/(16d)). For the preceding depth d_-=d-1 put

```text
D_-=3^(d-1), x_-=2^(floor((d-1) log_2 3)-2),
F_-=D_--2^(d-1), J=D_-^h, W=xJ, U=2^(2M).
```

Choose the unique K_0 in [0,W) satisfying

```text
D K_0=1 mod x,
K_0=-F_- F^(-1) sum_(j=0)^(h-1) D_-^j x_-^(-j-1) mod J.
```

All inverses in the second line exist modulo J; the two moduli are
coprime. Define

```text
K=K_0-W ceil((F K_0+U)/(F W)),
xi=-F K,                  kappa=D(DK-1)/x.          (1)
```

Then K<0, kappa is an integer, and

```text
U<=xi<U+FW<2U,             den(xi)=1.               (2)
```

The last inequality is eventual because
log_2(FW)=O(d)+h(d-1)log_2 3=O(d)+O(M/16), whereas
log_2 U=2M. Since a=log_2 x>d and DK=1 mod x,

```text
xi+1=1-DK+2^d K,          v_2(xi+1)=d.             (3)
```

The second congruence supplies h actual previous short-gap blocks.
Starting at y_0=xi, define backwards

```text
y_(-j)=(x_- y_(-j+1)-F_-)/D_-,    1<=j<=h.        (4)
```

Iterating (4) shows its only integrality condition is the displayed
congruence modulo J, so every state is integral. They are positive:
y_(-j)=q_-^j xi-(1-2^(d-1)/D_-)sum_(i<j)q_-^i,
where 1/8<q_-=x_-/D_-<1/4. Hence y_(-j)>2^(2M-3h)-2.
They are odd, and

```text
y_(-j)+1=(x_- y_(-j+1)+2^(d-1))/D_-
```

has valuation d-1. Their odd-run exits are
2^(log_2 x_--(d-1)) y_(-j+1). Thus their exact even gaps are
floor((log_2 3-1)(d-1))-2, and each block reaches the next
displayed state under the shortcut map. Because h<M/2, these depths
and gaps fit the final h runs before a logarithmic-family depth-d
plateau. In particular xi is a 3-adic unit.

This is a genuine finite past, not just a congruence label. It gives
no fixed original seed shared between different n, nor a binary
future of length M. Those qualifications are essential.

## Proper contact rows with a large common comparison

Choose either p=r+5 or p=M/2, and set

```text
R=Dz-x, B=1-z^p, A=B+zR,
z^(M-1)=T B+S,
v=(A,B),                  w=(S-zRT,S).
```

The quotient T has coefficients zero or minus one. These integer
rows have contact M with A/B, and det(v,w)=z^M R. Their degrees
are p and M-p+1. Apply the integral determinant-one matrix

```text
U_kappa(z) = [ 1       kappa z          ]
             [ zR      1+kappa z^2 R    ].          (5)
```

Here matrices act on the column (P,Q). Write v'=(A',B') and w'
for the transformed rows, and H=A'/B'. Both rows are proper:
their numerator degrees are p+1 and M-p+1, and their denominator
degrees are p+3 and M-p+3. These are at most L eventually.
Also A'(0)=B'(0)=1, so H has an integer Taylor series with c_0=1.
The determinant-one transformation preserves

```text
det(v',w')=z^M R.                                  (6)
```

In particular w' has contact M with H, with no need to generate
its very large Taylor coefficients. At q, the lower shear in (5)
is the identity, while its upper shear gives

```text
B'(q)=B(q)!=0,   A'(q)=DK B(q),
-(F/D) A'(q)/B'(q)=xi.                             (7)
```

The two rows are nonzero and collinear at q. By (1)-(2),
log_2 |kappa|=2M+O(d), and their coefficient heights and the sum
of the coefficient one-norms of A',B' have logarithm 2M+O(d).
Thus both rows have coefficient height below 2^(5M/2) eventually.

This series is not binary or positive. Its first coefficient is

```text
c_1=A'_1-B'_1=kappa<0.                             (8)
```

Properness and the literal arithmetic have not repaired that failure.

## An all-row lower bound

Let (P,Q) be ANY integer contact-M row for H with degrees at most
L and coefficient height C. Put

```text
A'Q-PB'=z^M E,
e=deg E<=L+p+3-M=p-r+2,
N=D^p-x^p,              S_1=||A'||_1+||B'||_1.
```

At q both model entries in (7) contain N/D^p. Since N is
coprime to xD, clearing the powers of D gives

```text
N divides D^e E(q).                                (9)
```

If the row is not collinear with v'(q), E(q)!=0. The convolution
bound ||E||_infinity<=C S_1 and the geometric sum at q imply

```text
C >= (1-q)N/[S_1 D^(p-r+2)].                       (10)
```

This lower bound applies to every proposed output, including outputs
with cancellation much smaller than their relation-coefficient price.
Its logarithm is

```text
(r-2)log_2 D-2M-O(d)
 >= (7 log_2 3-2)M-O(d) > 6M                      (11)
```

eventually. Consequently every row of coefficient height at most
2^(6M) is collinear with the same model.

For each H_c between 2^(5M/2) and 2^(6M), consider the ENTIRE
coefficient-height cube of contact rows. It contains v',w', so its
polynomial module has rank two. Every minor vanishes at q, and (6)
has precisely one R factor. Its minimum R-order is therefore exactly
one throughout this complete interval of heights.

In fact its polynomial module is exactly Q[z]v'+Q[z]w'. For any
contact row also collinear at q, both Cramer numerators have factors
z^M and R. These factors are coprime, and (6) makes the Cramer
coefficients polynomials. This proves containment; the exhibited
rows prove the reverse containment. The module index away from zero
is exactly R, not a sampled-minor estimate.

The shifts of v' and w' staying under L are linearly independent
over Q and remain below the same height. They span

```text
(L-p-2)+(L-M+p-2)=2L-M-4=t_0-6,
t_0=2L+2-M.
```

Thus even the full affordable vector-space defect is at most six.
For p=M/2, every nonzero row in this module has degree at least
M/2-3. Before transformation v,w are a row-reduced basis of degrees
p,p+1: their leading vectors are independent. The inverse of (5)
has degree at most three, giving the stated lower bound. A low-degree
model is not supplied by these generic data either.

## What failed, and what remains open

Small full-module defect, proper rows, a large positive integral
comparison and even the actual finite past (4) do not pay root
removal on integer series. Equation (10) rules out all replacements
through the entire stated cube. A bound of exp(O(d^2)) per root
cannot remove this single root inside that cube.

The coefficient norm here is not the binary weight norm. Actual
binary rows of weight at most 2^(4M) have coefficient height below
2^(6M) eventually; this explains the width of the comparison budget.
It does not assign a binary weight lattice to the present series.

The size 2^(2M) in (2) is deliberate. A control of size 2^(M/2)
would already have the bounded-comparison exit from E_k>=M-1.
The coarse bounds M-1<=E_k<3(M-1) do not by themselves reject
(2). Still, no same global rational seed is claimed, and no failure
of the full literal-exit disjunction is inferred.

The failed proof strategy was to use the comparison's arithmetic to
price a generic module relation, leaving binary membership for a
later step. It must use the actual binary coefficient coupling at
the price estimate instead. The [matrix-lift test](binary_matrix_lift.md)
preserves the conductor and makes that missing coupling an explicit
construction problem. Its low-degree exclusion prevents an immediate
polynomial adjustment of this control. The full binary question remains
open; these arguments and their finite checks have author standing only.
