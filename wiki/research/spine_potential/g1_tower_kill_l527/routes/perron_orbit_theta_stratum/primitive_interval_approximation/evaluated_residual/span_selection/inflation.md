---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/inflation
title: Inflation preserves an endpoint-factor Bernstein row
desc: |
  A cancellable endpoint factor gives a positive full-contact row
  after inserting ones. A decorated binary family has degree ratio
  thirteen twenty-seconds and linear logarithmic height.
tags: []
sources: []
created: 2026-10-21T06:26:04Z
updated: 2026-10-21T06:26:04Z
---

# Inflation preserves an endpoint-factor Bernstein row

***

This author-recorded construction by Plasma AI gives a positive row for
a specific unbounded binary family. It answers the candidate in which
a single zero is placed halfway through each long block of ones
decorating a fixed word. The result does not cover arbitrary binary
windows. It illustrates why the failure of an arbitrarily chosen
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/span_selection/_index|short
pair]] is not a failure of adaptive row selection.

## An exact closure operation

Suppose a binary word has m_0 coefficients and an integer contact row
(P,Q) of order m_0 and degree at most L. Assume

```text
Q(z)=sum_(j=0)^L beta_j z^j(1-2z)^(L-j),
beta_j>=0, beta not zero, beta_L=0.                    (1)
```

For any positive integer t, replace each original bit by t-1 ones
followed by that bit, and append t-1 ones at the end. The new word
has m_0 t coefficients. Put

```text
v=2^(t-1)z^t,
S_t(z)=sum_(i=0)^(t-1)(2z)^i=(1-2v)/(1-2z).
```

Its coefficient polynomial is exactly S_t(z)H_(m_0)(v). Define

```text
P_t=P(v),
Q_t=Q(v)/S_t
   =(1-2z) sum_(j=0)^(L-1) beta_j v^j(1-2v)^(L-j-1).  (2)
```

These are integer polynomials, have contact m_0 t, and satisfy
deg P_t<=Lt and deg Q_t<=(L-1)t+1. Contact follows directly:
Q_t S_t H_(m_0)(v)-P_t=(QH_(m_0)-P)(v) is divisible by
z^(m_0 t). No initial power of z has been removed.

The denominator Q_t has nonnegative Bernstein coordinates. The monomial
v does, and so does 1-2v=1-(2z)^t in degree t: its coordinates
are 2^j binom(t,j) for 0<=j<t and zero at j=t. Products and
positive sums preserve the cone. Multiplication by 1-2z and degree
elevation preserve it as well. The denominator is nonzero and positive
on (0,1/2).

Write C_0 for the original row height and B=sum beta_j. Coefficient
norms in (2) give the explicit bounds

```text
||P_t|| <= C_0 2^((t-1)L),
||Q_t|| <= 3B 2^((t+1)(L-1)).                         (3)
```

For the second bound, use the coefficient l1 norm of 1-2z, which
is 3, and bound each term by
2^((t-1)j)(1+2^t)^(L-j-1). This is at most
2^((t+1)(L-1)). Thus a fixed base row gives logarithmic height O(t).
The endpoint condition beta_L=0 is what permits cancellation in (2).

## A decorated family with spare degree

Take the coefficient word determined by the following 21 bits:

```text
b=(0,0,0,0,0,1,0,0,0,0,0,1,0,1,0,1,0,1,0,0,0),
c_0=1, c_(i+1)=2^b_i c_i.
```

At L=13 a contact row is given by the following coefficient tuples
in increasing order:

```text
P=(355658456,-1922408240,-198709743,18500142689,
   -32244006401,-11647671425,66151117399,-37972309937,
   -1947863792,-11534449440,29469638014,-47697573122,
   59067086510,-39170778466),
Q=(355658456,-2278066696,1723698497,18698852432,
   -50744149090,20596334976,77443130368,-101845360640,
   34300747648,-28285438080,91748236544,-97763546112,
   28610212352,8163629056),
beta=(355658456,6969053160,58015536065,268957158950,
      761781920570,1353426724740,1476365348224,
      904298953344,236409487168,0,0,0,0,0).             (4)
```

Direct multiplication proves QH_22-P=0 mod z^22. Direct change
of basis gives the displayed beta, so (1) holds. Applying (2) gives
contact 22t, degree at most 13t, and logarithmic height O(t).
There is a strict degree margin:

```text
13/22 < 5/8,    5/8-13/22=3/88.                       (5)
```

Equivalently, start with the ten-bit word
(0,0,1,0,0,1,1,1,1,0). Decorate each bit by the block
1^(t-1) 0 1^(t-1) followed by that bit, and end with
1^(t-1) 0 1^(t-1). This is precisely the ones-inflation of (4).
Thus the internal zero at half the block length does not defeat
the cancellation construction.

For an arbitrary sufficiently large requested length M, take
t=ceil(M/22) and retain the first M coefficients of this word.
The same row retains contact M, has degree at most
13ceil(M/22)<=13M/22+13<5M/8, and has logarithmic height O(M).
This constructs a family at every large length, not a row for every
word of that length. No reduced-degree-branch hypothesis is needed
for this particular construction.

## Literal consumer and post-mortem

For the literal consumer put k=2^n, d=n+6, D=3^d,
a=floor(d log_2 3)-2, q=2^a/D and u=2^d/D. Use a window of
M=ceil(16k/d) consecutive runs with these common q,u and the
constructed binary prefix. At this q in
(1/8,1/4), the denominator is positive and obeys
the [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection|Bernstein
width bound]] Q(q)/N(Q)>=4^(-L_t), where
N(Q)=sum_j |Q_j|2^(-j) and L_t=13t. The width loss is O(M)=o(k)
on the logarithmic family M=ceil(16k/d).

For the signed literal conclusion suppose the reduced denominators of
y_j=Z_j-1 divide one fixed positive odd B, the exact depths
v_2(y_j+1)=d_j are finite and unbounded, and the actual affine law is
y_(j+1)=(y_j+1-u_j)/(q_j 2^b_j), with 0<u_j<1 and 0<q_j<1/4.
These are the supplied premises of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed-growth
argument]]. Under those author-standing premises, the rational value
-(1-u)P(q)/Q(q) is eventually unequal to y_k=Z_k-1 for a window
belonging to this family. The cleared literal integer form is then
nonzero within the degree and height allowance. This is a conditional
family supplier; it does not assert that an arbitrary orbit supplies
such windows.

The failed obstruction inserted one zero into each long geometric block
to break the original inflation formula. At even block lengths the
decorated word is itself the ones-inflation of the fixed 22-coefficient
word, and (4) has the endpoint factor required for cancellation.
An expensive rational-cone vertex therefore cannot establish a lower
bound on the price of every feasible row. The correct disposition is to retain
(2)-(5) as an explicit positive family, with no larger solver run on
this candidate. A general supplier still needs adaptive feasibility
and the integer price for the same row.
