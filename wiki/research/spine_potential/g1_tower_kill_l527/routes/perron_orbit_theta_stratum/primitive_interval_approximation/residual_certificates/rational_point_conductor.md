---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/rational_point_conductor
title: A rational-point conductor outside the binary class
desc: |
  A short formal pair with one determinant root can require large
  coefficients in every independently evaluated replacement of nearly
  the same degree. Positive integer coefficients with ratios in [1,2]
  still permit this obstruction; the examples fail the discrete ratio
  condition of the actual word class.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# A rational-point conductor outside the binary class

This author-recorded counterexample by Plasma AI tests the quantitative
correction proposed in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/degree_slack|the
degree-slack construction]]. It refutes a correction theorem whose only
inputs are short integer rows, their contact and degrees, and small
determinant-root multiplicity. Its coefficient sequences are not
binary-ratio words. A strengthening below retains positivity and even
the continuous ratio bounds. Neither example refutes the commissioned
construction on that class nor supplies a Collatz realizer.

## 1. An inexpensive pair whose determinant has one bad root

Let q=x/D=2^a/3^d in (1/8,1/4), M>=2p, p>=3, and L=M-p.
Write

```text
R=Dz-x,   B=1-z^p,   A=B+zR,   H=A/B.
```

The fraction is reduced: B has neither zero nor q as a root, and
A=B+zR. It has constant coefficient one, but its coefficient of z
is -x. Thus it fails c_(i+1)/c_i in {1,2} at the first step.

Divide z^M=TB+S, with S=z^(M mod p), and set

```text
(P_0,Q_0)=(A,B),
(P_1,Q_1)=(S-zRT,S).
```

These are integer order-M rows for the first M coefficients of H:

```text
Q_1 A-P_1 B=z^(M+1)R.                              (1)
```

Their degrees are p and L+2, and their coefficient heights are
at most D+1. The geometric quotient T has coefficients zero
or minus one; p>=3 separates its R terms. The determinant
in (1) has exactly one factor R, and the evaluated rows are
nonzero and collinear, both representing H(q)=1.

The minimal degrees of the order-M module are p and L.
Indeed a nonzero row of degree below p would have determinant
against (A,B) of degree less than 2p<=M and contact M, hence zero,
contradicting reducedness. A complementary row of degree L is
constructed below. Thus the example is also in the full
two-dimensional module branch, even though its displayed
short pair collapses at q.

## 2. Every affordable-degree replacement pays the conductor

Let (P,Q) be any integer order-M row of degree at most L+delta,
where delta>=0. There is an integer polynomial E with

```text
QA-PB=z^M E,       deg E<=delta.                    (2)
```

Let

```text
N=D^p-x^p.
```

This is positive and coprime to xD. At q, A(q)=B(q)=N/D^p.
If E has degree e, clear powers of D from (2).
Since x and D are units modulo N, it follows that

```text
N divides D^e E(q).                                (3)
```

Independence from the model at q is equivalent to E(q) nonzero.
In that case (3) gives |D^e E(q)|>=N. On the other hand,
if C is the coefficient height of (P,Q), then

```text
||E||_infinity <= (D+x+4)C,
|D^e E(q)| <= ||E||_infinity D^e/(1-q).
```

For the first inequality, expand
QA-PB=(Q-P)B+QzR; each B contributes two monomials.
Therefore every independently evaluated replacement obeys

```text
C >= (1-q)(D^p-x^p)/[(D+x+4)D^delta].               (4)
```

When p is proportional to M and delta=o(M), (4) gives
log_2 C >= (p-delta-1)d log_2 3-O(1)=Omega(Md).
The input pair has log_2 C=O(d) and only one determinant root.
Neither fact implies a correction with sublinear additional degree
and coefficient logarithm o(Md).

This is an evaluated-content obstruction. It is distinct from
the fixed-degree binary
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction|conductor
obstruction]], which a bounded extra degree repairs.

For completeness a replacement exists at the stated large price.
Set

```text
V=sum_(j=0)^(p-1) D^j x^(p-1-j) z^j.
```

Then RV=D^p z^p-x^p is N modulo B, and A=zR modulo B.
Consequently

```text
Q=rem_B[z^(M-1)V],   P=(QA-Nz^M)/B
```

is integral, has deg Q<p, deg P=L, and determinant Nz^M.
Its coefficient logarithm is O(pd). The missing cheap correction
is not a missing field inverse.

The local elimination itself is explicit. Put r=M mod p.
Since Q_1(q)=q^r, the degree-zero multiplier is
f=-x^r D^(p-r)/N. Hence

```text
(P_new,Q_new)
  =[N(P_1,Q_1)-x^r D^(p-r)(A,B)]/R
```

is an integer order-M row of degree at most L+1.
Its determinant against (A,B) is N z^(M+1), so its
evaluation is independent. This verifies that the obstruction
is the coefficient cost of clearing f, not degree growth or
algebraic existence.

## 3. Positivity and continuous ratio bounds are insufficient

The same obstruction can retain positive integer coefficients and
1<=c_(i+1)/c_i<=2. This tests a weaker hypothesis that discards
only the discrete choice of the ratio.

Let a_0=a_1=1 and a_(i+2)=a_(i+1)+a_i. Then
sum a_i z^i=1/B_0, where B_0=1-z-z^2.
Choose s>=5 with a_(s-2)>=D+2x, and p>=s+4. Put

```text
B_p=1-z^p,       B=B_0 B_p,
A=B_p+z^s R B_0,
H=A/B=1/B_0+z^s R/B_p.                            (5)
```

The Taylor coefficients are a_i, except for a subtraction of x
at i=s+jp and an addition of D at i=s+1+jp, for j>=0.
Every coefficient is positive. To check the adjacent bounds,
only the three transitions around each pulse matter. Writing
i=s+jp, the possible losses in c_(k+1)-c_k are
a_(i-2)-x at k=i-1 and a_i-D at k=i+1; both are
nonnegative. The only loss in 2c_k-c_(k+1) is
a_(i-2)-2x-D at k=i, also nonnegative. Every other
transition is a Fibonacci transition or improves its bound.
Thus

```text
c_0=1,  0<c_i<=c_(i+1)<=2c_i,  c_i<=2^i
```

holds for every i. But c_2=2 and c_3=3, so the discrete
condition c_(i+1)/c_i in {1,2} fails.

The model is reduced. A common root at B_p would have to be
a root of zR B_0, impossible because roots of B_p have
complex modulus one while neither q nor the roots of B_0 do.
At a root of B_0 the numerator is B_p, again nonzero.
Its degree is p+2. Let M>=2(p+2), L=M-p-2, and divide
z^(M-s)=TB_p+S. The integer row

```text
(P_1,Q_1)=(S-z^s R B_0 T, S B_0)
```

has degree L+5, height at most D+x+1, and

```text
Q_1 A-P_1 B=z^M R B_0^2.                           (6)
```

The model row has the same height bound. Both have order M,
and (6) has precisely one root at q, since B_0(q)>0.
As before the minimal module degrees are p+2 and L.

At q, both model entries contain the factor
B_p(q)=(D^p-x^p)/D^p. For every independently evaluated
order-M row of degree at most L+delta, (3)'s divisibility
argument therefore still applies. Here
||A||_1+||B||_1<=8+3(D+x), giving

```text
C >= (1-q)(D^p-x^p)/[(8+3(D+x))D^delta].             (7)
```

Since a_(i+2)>=2a_i, one can choose s=O(d). Taking
p=3M/8+O(1) and M/d tending to infinity then meets the
separation condition. Consequently (7) costs Omega(Md) for
delta=o(M), and exceeds the sufficient (M/4)log_2 D
allowance on the longer literal windows.

Local correction remains explicit: if r=(M-s) mod p,
clear f=-x^r D^(p-r)/(D^p-x^p) and divide the corrected
row by R. Its determinant is
(D^p-x^p)z^M B_0^2, with degree at most L+4.
The coefficient cost, rather than the algebra or degree,
is again responsible for the failure.

The checker uses (M,p,d)=(128,46,8) and (512,190,16).
For the latter, s=40, the model degree is192 and the short
second degree is325, with only26 coefficient bits.
Every independent replacement of degree at most326
has coefficient height exceeding2^4638. The explicit
local correction has4819 coefficient bits.

Both countermodels have positive value at q. They do not
obstruct a one-row real-sign certificate for a positive
realizer. They refute the generic affordable second-row
construction, which would cover signed rational seeds
without a sign hypothesis.

## 4. What this forces the next construction to use

The exact
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/evidence/_index|checker]]
reconstructs (1), the complementary row and the lower bound at
(M,p,d)=(32,12,8) and (512,192,16). It explicitly checks the
nonbinary coefficient. These finite cases test the identities;
the obstruction for all M is the argument above.

The failed proposal was to remove the determinant root using only
the quantitative data supplied by the general short-pair theorem.
That data does not distinguish this counterexample. Repeating
local elimination with a different basis cannot prove the proposed
bound on those hypotheses.

The surviving correction problem needs additional structure beyond
short formal rows, positivity and continuous adjacent-ratio bounds.
The actual class supplies c_0=1 and c_(i+1)/c_i in {1,2};
the discrete restriction has not been used in the countermodels.
A successful construction must either show that such words prevent
the large evaluated conductor responsible for (4), or build a
different residual certificate that bypasses it while retaining
degree, height and actual nonvanishing. The short exponent
relations for two-run periods prove such a bypass for that class.
The changing-bias finite witness gives a nonperiodic control.
Neither supplies the missing uniform theorem. These counterexamples
do not identify the weakest additional arithmetic hypothesis under
which a corrected statement might hold.

The next discrimination is thus a quantitative use of the adjacent
ratio condition in selecting the evaluated image, rather than
another field-level correction identity. This remains open, along
with the low-degree rational exceptions and the extension from
logarithmic depth to the whole target.
