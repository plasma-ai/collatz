---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/generic_module_control
title: A small full-module defect need not pay root removal
desc: |
  At whole-plateau scales an integer-series control has an exact
  codimension-one affordable span and a persistent simple evaluation
  root throughout the budget. A positive continuous-ratio variant
  retains the obstruction. Neither control is a binary word.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T00:00:00Z
---

# A small full-module defect need not pay root removal

This author-recorded control by Plasma AI tests one proposed step in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_descent/_index|whole-plateau
root descent]]: whether taking the complete affordable module, rather
than an arbitrary pair, makes its small index defect sufficient for
affordable evaluation escape. It specializes and strengthens the
scope of the existing
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/rational_point_conductor|rational-point
conductor]] to this precise inference. It supplies no binary
counterexample and no new literal-exclusion result.

## 1. Exact full affordable span

Use M=2^n, d=n+6, r=ceil(7M/d), L=M-r-1, D=3^d and
x=2^(floor(d log_2(3))-2), with q=x/D and R=Dz-x.
All assertions below are for sufficiently large n. Set

```text
p=r+2,       B=1-z^p,       A=B+zR,       H=A/B.
```

Then p<=L and H has integer Taylor coefficients and constant one.
Its coefficient of z is -x, so it is outside the binary class.
The reduced model has A(q)=B(q)>0 and H(q)=1.

Write z^(M-1)=T B+S, where S=z^((M-1) mod p). The two rows

```text
v=(A,B),       w=(S-zRT,S)
```

have contact M, degrees p and L, and coefficient height at most
D+x+2. Their determinant is exactly

```text
det(v,w)=z^M R.                                    (1)
```

The geometric quotient T has coefficients zero or minus one.
The leading vectors of v and w are independent, so their basis
is row-reduced. Its polynomial module N has

```text
dim(N intersect {degree<=L})=2L+2-(M+1)=t_0-1,
t_0=2L+2-M.                                        (2)
```

Every monomial shift of v or w that stays under L has the same
coefficient-height bound. These shifts span the space in (2).

Now consider ANY integer contact-M row (P,Q) of degree at most L
and coefficient height C. Its determinant against v is

```text
QA-PB=z^M E,       E in Z[z],       deg E<=1.        (3)
```

Put N_p=D^p-x^p, which is positive and prime to xD. At q the two
model coordinates agree and equal N_p/D^p. If e=deg E, clearing
odd denominators in (3) shows

```text
N_p divides D^e E(q).
```

If E(q)!=0, its absolute value after clearing that denominator is
at least N_p. The coefficient and real evaluation estimates give

```text
||E||_infinity <= (D+x+4)C,
C >= (1-q)(D^p-x^p)/[(D+x+4)D].                   (4)
```

In particular the right side is greater than D^r/4: use
1-q>3/4, 1-q^p>3/4 and D+x+4<2D. Since
r d>=7M and log_2(3)>3/2, this exceeds 2^(6M) eventually.
Thus every integer row with C<=2^(6M) satisfies P(q)=Q(q).
The bound covers all such rows, regardless of how they are selected.

For any height threshold

```text
D+x+2<=H_0<=2^(6M),
```

let Sigma be ALL integer contact-M rows of degree at most L and
coefficient height at most H_0. Its rational span is exactly the
space in (2), and its polynomial module is N. To see the reverse
inclusion, work over Q[z]. Contact at zero and the independent
condition P(q)=Q(q) define a module of determinant z^M R: the
two conditions are supported at the relatively prime polynomials
z and R, so the Chinese remainder theorem makes their combined
quotient have dimension M+1. Equation (1) therefore makes v,w
a basis of that constrained module. Its cap-L part is precisely
the space spanned by the shifts already inside Sigma. This proves
the assertion for the entire affordable set.

Consequently chi_(H_0)=R up to primitive sign, with the convention
of the parent page. Its minimum R-order is one at EVERY height in
that interval. The full affordable coefficient span has defect
one, not merely a lower bound obtained from sampled vectors.
Taking H_0=2^M is allowed eventually. No re-selection within the
entire 2^(6M) coefficient budget can remove its root. This defeats
the generic implication from a small full-module defect to a cheap
complete descent.

The coefficient threshold is deliberately wider than the binary
weight budget. For actual binary rows with weight at most 2^(4M),
the bound (L+1)c_(L+1)2^(4M) is less than 2^(6M) eventually.
The control itself has no binary normalized-weight interpretation;
this comparison identifies the failed coefficient-data shortcut,
not a transfer of the control into that lattice.

## 2. Positivity and continuous ratios do not repair the shortcut

The failure also survives much stronger coefficient hypotheses.
Let a_0=a_1=1 and a_(i+2)=a_(i+1)+a_i, and put

```text
B_0=1-z-z^2,       p=r+4,       B_p=1-z^p.
```

Choose s>=5 with a_(s-2)>=D+2x. It may be chosen O(d), whereas
p is comparable to M/d, so p>=s+4 eventually. Define

```text
B=B_0 B_p,       A=B_p+z^s R B_0,
H=A/B=1/B_0+z^s R/B_p.                             (5)
```

The Taylor coefficients c_i are a_i, except for subtracting x at
i=s+jp and adding D at i=s+1+jp. At each pulse, the possible
losses in c_(i+1)-c_i are controlled by a_(i-2)-x and a_i-D.
The possible loss in 2c_i-c_(i+1) is a_(i-2)-2x-D. These are
nonnegative by the choice of s. Therefore

```text
c_0=1,       0<c_i<=c_(i+1)<=2c_i
```

for every i. But c_2=2 and c_3=3: the discrete ratio condition
still fails. The fraction in (5) is reduced; roots of B_p have
modulus one, and neither R nor B_0 vanishes there. At a root of
B_0 its numerator is B_p, also nonzero.

Divide z^(M-s)=T B_p+S. The model row (A,B) and

```text
w=(S-z^s R B_0 T, S B_0)
```

are integer contact-M rows of degrees p+2 and L and height at most
2(D+x+2). Their determinant is

```text
det((A,B),w)=z^M R B_0^2.                          (6)
```

Their independent leading vectors show that their shifts span
dimension t_0-5 at cap L. These rows are inside coefficient height
2^M eventually. Thus the full affordable span has defect at most
five, is of polynomial rank two, and its minimum R-order is at
most one.

For an arbitrary contact-M row of cap L, the remainder E in
QA-PB=z^M E now has degree at most five. At q, both A and B
have the evaluated factor B_p(q)=N_p/D^p. The same divisibility
argument and the bound ||A||_1+||B||_1<=8+3(D+x) give

```text
E(q)!=0  ==>
C >= (1-q)(D^p-x^p)/[(8+3(D+x))D^5].               (7)
```

The right side is at least a fixed positive constant times
D^(r-2), which exceeds 2^(6M) eventually. Every affordable row
therefore has the model's evaluated ratio. The full module's
minimum R-order is exactly one, by (6); extra affordable generators
cannot lower it. This proves the failure even with positive integer
coefficients, continuous ratios in [1,2], bounded index defect,
arbitrary pair re-selection and the full stated height budget.

## 3. What the control does and does not decide

The exact binary condition is not a cosmetic assumption in the
weighted selector. Neither arbitrary contact-module rank nor a
small index degree supplies the missing arithmetic relation. Even
replacing a sampled module by the entire affordable cube does not
repair that generic proof. The fixed conductor supplies a lower
bound against every replacement, so an unsuccessful search is not
being used as the obstruction.

Both controls nevertheless have a cheap bounded positive model:
H(q)=1 in Section 1, and

```text
H(q)=1/(1-q-q^2)<2
```

in Section 2. Their associated literal comparison -(1-u)H(q) is
bounded and negative. Thus they do not defeat a selecting theorem
that permits a bounded-model exit, and are not uncovered binary
profiles. Adding arbitrary masks vanishing at q preserves that
model value; it cannot manufacture the missing uncovered control.

The post-mortem is a restriction on this attempt. The full-module
dimension improvement is valid, but it cannot replace a use of
the ordered binary arithmetic or the literal-seed restriction.
The open successor must select a useful relation on those actual
objects, or construct a different paid literal exit. No general
impossibility theorem for root descent, binary words, or L527 is
asserted. These elementary arguments remain author-recorded.
