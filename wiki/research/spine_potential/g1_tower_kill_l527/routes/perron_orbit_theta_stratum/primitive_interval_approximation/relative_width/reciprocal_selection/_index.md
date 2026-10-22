---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection
title: Numerator selection through the reciprocal series
desc: |
  A uniform reciprocal coefficient bound transfers a positive-prefix
  numerator into relative escape at the same height. The condition
  strictly enlarges denominator-prefix selection; affordable membership
  for arbitrary binary words remains open.
tags: []
sources: []
created: 2026-10-21T08:54:50Z
updated: 2026-10-21T08:54:50Z
---

# Numerator selection through the reciprocal series

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection/evidence/_index|evidence/]]: The complete retained binary row, all formula-defined controls, and the
runtime input closure for the exact one-thread checker.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection/selection_boundary|selection_boundary]]: Binary three-run words forbid every coefficientwise nonnegative
contact numerator. A small nonbinary perturbation defeats even
the prefix cone while preserving the reciprocal norm bound.

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/reciprocal_selection/strict_enlargement|strict_enlargement]]: Primitive binary contact rows have nonnegative numerator prefixes
while an exact functional separates their denominators from C_7+B_4.
The uniform selection problem is unchanged.

***

This author-recorded argument by Plasma AI supplies another sufficient
condition for the [relative-width construction](../_index.md).
It uses the same contact pair and the same coefficient budget throughout.
The uniform selection theorem remains open.

Put M>=64, L=floor(5M/8), r=M-L-1, and let c_0=1 with
c_(n+1)/c_n in {1,2}. Write H=sum c_n z^n formally; only its
first M coefficients are used. A contact pair satisfies

```text
deg P,deg Q<=L, QH-P=0 mod z^M, Q!=0.
N(T)=sum_j |T_j|2^(-j),
epsilon=(2q)^M/(1-2q), 1/8<q<=251/2000.
```

Extend the finite binary word arbitrarily when evaluating the convergent
real series F(q)=sum c_n q^n. Then 1<=F(q)<=1/(1-2q) and

```text
|Q(q)F(q)-P(q)|<=epsilon N(Q).                    (1)
```

This real extension is used only for the error bound. It does not identify
F(q) with the original dyadic seed.

## A uniform reciprocal bound

In fact, the following calculation needs only 0<c_n<=2c_(n-1).
Define

```text
s_n=2c_(n-1)-c_n>=0, S=sum_(n>=1)s_n z^n,
R=1/(1-S)=sum r_n z^n, G=1/H=sum g_n z^n.
```

Formal multiplication gives

```text
(1-2z)H=1-S, G=(1-2z)R,
sum_(j=1)^n s_j/2^j=1-c_n/2^n<=1.                (2)
```

Since r_0=1 and r_n=sum_(j=1)^n s_j r_(n-j), induction
in (2) proves 0<=r_n<=2^n. Both r_n and 2r_(n-1) lie
in [0,2^n], so

```text
|g_n|=|r_n-2r_(n-1)|<=2^n.                       (3)
```

Here r_(-1)=0. The binary case makes all the coefficients integral.
For a finite prefix, the same induction proves (3) through that
prefix; no hypothesis on an unseen continuation is needed.

Contact implies P=(QH)_(<=L) and Q=(PG)_(<=L).
Weighted convolution with c_i<=2^i and (3) therefore gives

```text
N(P)<=(L+1)N(Q), N(Q)<=(L+1)N(P).                 (4)
```

For example, the first inequality follows by summing
|Q_j|2^(-j) times sum_(i=0)^(L-j)c_i2^(-i).
Thus this change of coordinates has only a polynomial norm loss.

## Positive-prefix numerator certificate

For a degree-at-most-L polynomial T, put

```text
U_(-1)=0, U_j=7U_(j-1)+T_j  (0<=j<=L).
C_7={T: U_j>=0 for every j}.
```

Equivalently,

```text
T=sum_(j=0)^(L-1) U_j z^j(1-7z)+U_L z^L.         (5)
```

Every nonzero T in C_7 is positive on (0,1/7). The
[denominator cone estimate](../positive_cones/_index.md), or direct
comparison on the generators in (5), gives

```text
T(q)>=(27/251)(2q)^L N(T).                        (6)
```

For j<L the generator's evaluation-to-norm ratio is
(2q)^j(1-7q)/(1+7/2). Its minimum is at j=L-1,
and (1-7q)/(9q)>=27/251. The last generator has ratio
(2q)^L. Nonnegative summation and the norm triangle inequality
prove (6).

**Certificate.** If a nonzero contact pair has P in C_7, then

```text
Q(q)>2 epsilon N(Q).                             (7)
```

Indeed P is nonzero: a nonzero Q of degree at most L has a
first nonzero coefficient below contact M, which must also occur
in P. Let delta=epsilon N(Q)/P(q). Equations (4)-(6) give

```text
delta<=(251/27)(L+1)(2q)^(M-L)/(1-2q)
     <15M 3^(-3M/8)<1/8.                         (8)
```

For the last inequality, on 64+8h<=M<=71+8h the expression
is at most 15(71+8h)/3^(24+3h), which decreases with h
and starts at 1065/3^24<1/8. The preceding bounds use
2q<=251/1000<1/3, M-L>=3M/8 and L+1<=M.
As F(q)<3/2, (1) yields Q(q)>(7/12)P(q).
Together with (8), this is stronger than (7).

The certificate covers every leading valuation. It introduces no
common-factor cancellation and no new height. If a factor is later
removed, the resulting contact and relative inequality must be
checked under the original cancellation rules.

## A numerator root certificate after priced cancellation

The same transfer also applies to a primitive pair with contact K
and maximum degree ell<K after every cancellation. Suppose every
root of its numerator has modulus at least R>q. If its degree
is s, the elementary coefficient and root-product estimates give

```text
|P(q)|/N(P)>=((R-q)/(R+1/2))^s.                  (9)
```

The estimate is the same as the denominator calculation in
[[theory/g1_tower/L750_primitive_pole_certificate/_proof|L750,
Root certificate]]. The reciprocal bound still uses the first K
coefficients of H, so N(Q)<=(ell+1)N(P). With
epsilon_K=(2q)^K/(1-2q), the sufficient condition

```text
((R-q)/(R+1/2))^s>4(ell+1)epsilon_K              (10)
```

implies |P(q)|>4epsilon_K N(Q). Orient the pair so P(q)>0.
Equation (1), with M replaced by K, and F(q)<3/2 then
give Q(q)>2epsilon_K N(Q).

In the common-function branch, let r=M-L-1 and assume the
priced primitive pair satisfies ell+v<=r+E and K=M-v.
For R=1/7 on the fixed band, put eta=27/1000 and
theta=251/1000. A sufficient numerical condition is

```text
(1-theta)eta^(r+E)>4(r+E+1)theta^M.              (11)
```

Indeed the ratio of the two sides of (10) is bounded below
by the corresponding ratio in (11), multiplied by
(theta/eta)^v and by (r+E+1)/(ell+1), both at least one.
For E=O(M/d), (11) holds eventually on the prescribed
scales: 27^3*1000^5>251^8 gives the positive linear
exponent, while the extra factor 4(r+E+1) costs only
O(log M). The coefficient price remains that of the already
priced primitive pair.

Thus a numerator root bound is an alternative sufficient premise
in this branch. No such root bound for arbitrary binary words is
proved here, and no independent root classification is used.

## The exact affordable-span obligation

Let S_H be the real span of all integer contact pairs of joint height
at most H=D^(M/4)exp(cM), with one uniform c. Its projections
to P and Q are isomorphic, since contact determines either
polynomial from the other. A sufficient theorem is

```text
there exists 0!=(P,Q) in S_H with P in C_7.        (12)
```

By (7) and the [short-span rounding lemma](../short_span_rounding/_index.md),
(12) produces an integer relative row at joint height at most
6sH 2^(2M+L), where s<=L+1 independent height-H rows
span the direction. The exp(O(M)) multiplier fits the commissioned
budget. No full short basis or bound on the real combination
coefficients is assumed.

There is also a direct integral formulation. Let g_n be the
coefficients in (3), and seek U in Z_>=0^(L+1), U!=0, with

```text
sum_(j=0)^(L-1) U_j [g_(L+t-j)-7g_(L+t-j-1)]
       +U_L g_t=0,              1<=t<=r.          (13)
```

Take P from (5) and Q=(PG)_(<=L). Equation (13) is
equivalent to contact through order M. A bound max U_j<=W
gives height(P)<=8W and height(Q)<=8(L+1)2^L W.
Thus W<=D^(M/4)exp(O(M)) would be sufficient. Existence
at that price has not been established.

If (12) fails, separation of a linear subspace from the finite
cone (5) gives an annihilator a of its numerator projection with

```text
a_L>0, a_j-7a_(j+1)>0  (0<=j<L).                 (14)
```

For the full contact kernel, its annihilators are precisely the
row span of the reciprocal tail matrix. Then (14) becomes

```text
F_i=sum_(t=1)^r lambda_t g_(t+i),
F_0>0, F_i>7F_(i-1)  (1<=i<=L).                  (15)
```

The canonical affordable span may have extra annihilators.
Excluding (15) alone does not establish (12).

Multiplication by H preserves nonnegative prefix coordinates:
if Q/(1-7z) has nonnegative coefficients through L, then
P/(1-7z)=(Q/(1-7z))H mod z^(L+1) does too.
Thus denominator C_7 implies numerator C_7 for a contact pair.
The [explicit binary family](strict_enlargement.md) proves that
the latter can hold for affordable primitive rows outside even
C_7+B_4 in denominator coordinates. That family also has an
older cheap cone row; it does not add an arbitrary-word selection
theorem.

The [selection boundary](selection_boundary.md) gives exact failures
of coefficientwise nonnegative numerators and of replacing the binary
hypothesis by positive ratios at most two. Consequently (3)-(4)
are useful transfer bounds, but cannot by themselves supply (12).
The next unproved link is binary, priced membership in this particular
span, or a direct solution of (13) at the same price.

The entry point [evidence/main.py](evidence/main.py) checks the complete
retained row, the formula families, the reciprocal identities and the
margin constants. Its exact input and runtime closure are retained
beside it. These are author checks, not independent verification.
