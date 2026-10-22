---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/selective_relations/matrix_normalization/paid_pole_exclusion/nonconstant_determinant
title: A polynomial determinant changes the scalar construction
desc: |
  A triangular matrix replaces the reciprocal-square correction by
  a linear inhomogeneous recurrence and avoids the Bezout inverse.
  The complete conductor price still composes conditionally. Its
  simultaneous binary, literal and coefficient construction is open;
  a primitive scalar/multiplier split gives its exact remaining tests.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A polynomial determinant changes the scalar construction

The [paid pole obstruction](_index.md) excludes determinant-one
normalizations at the proposed degree and full coefficient budget.
Its decisive inverse identity does not apply to a polynomial
determinant. The following construction is an explicit successor,
with a different scalar equation and no Bezout inversion. Its
target is still a local counterexample to the proposed uniform
relation-price supplier, not an infinite rational Collatz realizer.
All arguments and controls are author work by Plasma AI.

Retain the whole-plateau parameters M=2^n=2p, d=n+6, D=3^d,
x=2^(floor(d log_2 3)-2), q=x/D, F=D-2^d and R=Dz-x.
Let P,Q be rational polynomials with
P(0)=Q(0)=1, degree at most b, and put

```text
f=1+zR,
U=[ 1  P-f ],       det U=Q,
  [ 0    Q ]
W=C U,             C the least common coefficient denominator.
```

Here U(0)=I, deg U<=max(b,2), and every clearing factor is paid
in the integral matrix W. No coprimality or Euclidean certificate
is needed to form U. Common polynomial factors of P,Q are allowed
and can change the corrected prefix. The actual conductor fraction satisfies

```text
H_U = [P(1-z^p)+z^(p+1)R]/[Q(1-z^p)],
H_U = P/Q+z^(p+1)R/Q mod z^(2p),
H_U(q)=P(q)/Q(q) when Q(q)!=0.                     (1)
```

Consequently its full prefix H_M is fixed by the LINEAR equation

```text
Q H_M-P = z^(p+1)R mod z^(2p).                    (2)
```

The full scalar construction asks for (2) with all coefficients
c_0,...,c_(M-1) binary products, together with

```text
max(b,2)<=t_*=ceil(4M/(3d)),
log_2||W||_1<=2M+o(M), Q(q)!=0,
xi=-(F/D)P(q)/Q(q) in Z intersect [2^(2M),2^(2M+1)). (3)
```

All conditions concern the same pair and the same clearing C.
For a prescribed binary word, (2) is a linear system in the b
nonconstant coefficients of Q. Its numerator is determined by
the coefficients through b of QH_M. Explicitly, for b<j<M,

```text
sum_(i=0)^b Q_i c_(j-i)
  = -x if j=p+1, D if j=p+2, and 0 otherwise.       (4)
```

Terms with a negative subscript are zero. Thus an exact
inhomogeneous recurrence, its primitive rational normalization and
its price can be tested directly. The binary word remains an
essential unknown; linearity for a fixed word does not supply it.

The [primitive scalar/multiplier split](scalar_multiplier_split/_index.md)
retains all that freedom. Writing the reduced model as A/B with
A(0)=B(0)=K and joint integral content one gives C=mK,
CP=JA and CQ=JB for a primitive integer J with J(0)=m.
The reduced model fixes both the first correction and the literal
value. The remaining binary choices determine a triangular multiplier
completion, whose degree, nonzero J(q) and actual matrix norm must
still be tested. A multiplier that repairs one failed coefficient
can leave the next coefficient and the fixed literal value wrong.
No cofinal simultaneous construction or universal exclusion follows.

## The conditional conductor argument survives

Use v=(1-z^p+zR,1-z^p) and the companion w in the
[original matrix construction](../../binary_matrix_lift.md), with
det(v,w)=z^M R. Then

```text
det(Wv,Ww)=C^2 Q z^M R.                            (5)
```

If Q(q)!=0 its R-order is exactly one. The displayed rows have
contact M whenever (2) holds, and their degrees are at most
p+max(b,2). Their coefficients have logarithm at most
2M+o(M) if (3) holds, since multiplication by the base rows adds
only O(d+log M) bits.

At q, both coordinates of Wv still contain the conductor
(D^p-x^p)/D^p, followed by values of integral polynomials of
degree at most t_*. Therefore the all-row divisibility argument
in [matrix normalization, Section 5](../_index.md) remains valid:

```text
r=ceil(7M/d), L=M-r-1,
log_2 C_row >= (r+1-t_*)log_2 D-2M-o(M)>6M          (6)
```

for any cap-L integer contact row not on their evaluated line.
That proof uses the conductor in the evaluated integral row; it
does not require the polynomial determinant of U to equal one.
The determinant (5) supplies the required nonzero pair and exact
minimum R-order. Multiplying both rows by 2^e_L places them in
the genuine integer-weight lattice at height below 2^(3M+o(M)).
Every row of the full weight-2^(4M) cube has coefficient height
below 2^(6M). Thus (2)-(3), if constructed cofinally, would give
the same local supplier failure at that paid stage.

This remains conditional. It supplies neither initial rank two
at weight 2^M nor one fixed rational original seed across windows.
It would not refute a global literal-exit argument or L527.

## The changed determinant has a tested mathematical effect

The missing inverse cannot be silently reinstated. For any p>=5,
even x, odd D>1, choose alpha=x, delta=D alpha-x, and

```text
Q=1-z/alpha, P=Q-delta alpha^p z.
```

These polynomials are coprime. In (2), the polynomial
P+z^(p+1)R vanishes at alpha, so division by Q is exact.
The resulting H has integer coefficients

```text
c_0=1,
c_j=-delta alpha^(p+1-j) for 1<=j<=p,
c_(p+1)=-D alpha,
c_j=0 for j>=p+2.                                 (7)
```

The triangular matrix has least clearing C=alpha, hence
v_2(C)=a. For p>2(max(b,2)+2)+2 this violates the bound that
would follow from incorrectly extending the determinant-one
pole proof to this matrix. At the pole alpha, det U=Q vanishes;
there is no identity A Q-B P=1 with B equal to the matrix's
lower-left entry. This identifies the exact broken inference.

This control fails binary positivity. The coefficient of z in the
upper-right entry of W has absolute value
delta alpha^(p+1)+1-alpha^2>=alpha^(p+2). Thus its coefficient
logarithm is at least (p+2)a, exceeding the O(M) budget at the
logarithmic target scales. It supplies no joint construction in
(2)-(3). It establishes that the new matrix changes the inverse
obstruction, not that its binary or height problems have been solved.

The degree-eight pair retained in the pole page gives another
control. Its triangular matrix has least clearing C=2 and a
binary first half of length twenty. For p=19, x=128, D=729,
the linear correction gives c_20=512 but c_21=985. It too fails
the full prefix. Its normalized determinant is Q, so the failed
determinant-one construction is not being re-used implicitly.

The successor's next deciding test is a target-scale solution or
obstruction for (4), retaining binary coefficients and the actual
cleared price and value in (3). Neither a longer finite census nor
changing the Bezout representative of the excluded construction
answers it. A linear contact-to-integrality theorem for rational
binary series would be one sufficient obstruction, but remains
unproved. The direct several-row price and same-seed cylinder
estimate remain distinct alternatives.
