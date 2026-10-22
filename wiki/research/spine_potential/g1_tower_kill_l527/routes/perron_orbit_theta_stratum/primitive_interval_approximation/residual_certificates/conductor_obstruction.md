---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/conductor_obstruction
title: A conductor obstruction to fixed-degree short pairs
desc: |
  Two-run periods force a quadratic logarithmic coefficient lower bound
  on every independently evaluated pair at the prescribed degree.
  A short nonconstant residual repairs the same windows with at most
  four additional degrees and fully priced literal error.
tags: []
sources: []
created: 2026-10-20T00:00:00Z
updated: 2026-10-20T00:00:00Z
---

# A conductor obstruction to fixed-degree short pairs

This is an author-recorded proof by Plasma AI. It refutes the
uniform fixed-degree height link proposed for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_selection/_index|the
full-span evaluation alternative]]. That alternative remains a correct
conditional statement. Its short-span hypothesis does not hold
uniformly, even when the evaluation space is two-dimensional.

## 1. A necessary divisor for every complementary row

Take coprime h,ell>=2, p=h+ell, and the repeating choice
word 1^h 0^ell. Put c_i=2^(sum_(j<i)b_j) and

```text
A=sum_(i=0)^(p-1)c_i z^i,   B=1-2^h z^p,
C=1-2^h z^h,              T=(1-z)(1-2z).
```

The infinite coefficient series is A/B, and

```text
TA=zC+(1-2z)B.                                      (1)
```

The numerator and denominator are coprime by the unique
least-2-valuation argument in
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|the
residual construction]]. Suppose M>=2p and L=M-p.
For any integer row (P,Q) of degrees at most L having
order-M contact with H_M, one has

```text
QA-PB=2^h P_L z^M.                                  (2)
```

Indeed its order is at least M, its degree is at most M,
QA has degree at most M-1, and the coefficient at degree
M is 2^h P_L. If P_L=0, coprimality makes the row a
polynomial multiple over Q of (A,B). Its evaluated pair is
therefore collinear with that model's pair.

Define

```text
K=2^(h ell)-1,   J=(2^h-1)(2^ell-1),   D_*=K/J.      (3)
```

The two factors of J are coprime and divide K, so D_* is
an odd integer. Choose u with hu=1 modulo ell, put
v=(1-hu)/ell, and work modulo K at the unit t=2^(-hu).
Then t^h=2^(-h), t^ell=1, and hence B(t)=C(t)=0.
Multiplying (2) by T and using (1) gives

```text
K divides P_L T(t).
```

Moreover

```text
gcd(K,1-t)=2^h-1,       gcd(K,1-2t)=2^ell-1.
```

The first follows from gcd(ell,u)=1, the second from
1-hu=ell v and gcd(h,v)=1, using
gcd(2^a-1,2^b-1)=2^gcd(a,b)-1. Negative exponents
are cleared by units modulo the odd integer K. The two gcds
are coprime. Therefore every such integer row satisfies

```text
D_* divides P_L.                                    (4)
```

For a nonzero P_L,

```text
|P_L|>=D_*>2^(h ell-h-ell).                          (5)
```

This statement already includes primitive rows. Integer-content
normalization cannot evade it.

## 2. The example is in the two-dimensional branch

There is a complementary row over Q: invert A modulo B,
take Q=rem_B(z^M A^(-1)) and P=(QA-z^M)/B.
It has deg Q<p, deg P=L and determinant z^M.
Clearing denominators gives an integer row.

There is no nonzero order-M row of degree below p: its
determinant against (A,B) would have order M and degree
at most 2p-1<M, so would vanish. Coprimality then
contradicts its degree. The reduced module degrees are
therefore p and M-p=L. In particular the evaluation
space at every nonzero q has dimension two.

An independent evaluated pair must contain a row with
P_L nonzero, since all zero-P_L rows are multiples of
(A,B). Consequently at least one of its coefficients
has the lower bound (5). This is a coefficient-height
obstruction even when its top 3-valuation is small.

The normalized kernel has the same obstruction. Its reconstruction
satisfies

```text
|P_L|<=(L+1)c_(L+1)||W||_infinity.
```

A full rational span of that integer kernel must contain
a vector with P_L nonzero: the complementary rational row
above can be scaled into the kernel. Thus every full span
has a vector with

```text
||W||_infinity>=D_*/[(L+1)c_(L+1)].                 (6)
```

The result concerns all spans, not one choice of basis or
one lattice-reduction algorithm.

## 3. Placement in the literal logarithmic-depth family

For every sufficiently large p choose

```text
p odd:       h=(p-1)/2, ell=(p+1)/2;
p=0 mod 4:   h=p/2-1,   ell=p/2+1;
p=2 mod 4:   h=p/2-2,   ell=p/2+2.
```

These lengths are coprime, ell-h is 1, 2 or 4, and
h ell>=p^2/4-4. At the actual shifted plateau start
k=2^n, use d=n+6, M=ceil(8k/d), L=floor(5M/8)
and p=M-L. Equations (5)-(6) give

```text
log_2 max|coeff(P,Q)| > p^2/4-p-4
                         =9M^2/256-O(M)             (7)
```

for at least one row in every independently evaluated pair
of degree at most L. The normalized full-span logarithmic
lower bound has the same quadratic order.

The prescribed windows fit their plateaus and are disjoint
for different n. Assign these choices on every such window
and fill all remaining choices arbitrarily. L824's
author-recorded argument gives literal DIV*, TENDING and
subcriticality for the resulting word. This is a single
admissible choice sequence with the obstruction on all the
prescribed late windows. Since d=O(log M), the lower bound
also exceeds every uniform o(Md) coefficient budget there.

The same construction works with M=ceil(16k/d) on sufficiently
late plateaus. Its quadratic logarithmic lower bound still
exceeds (M/4)d log_2 3+O(M). Thus the larger sufficient
height allowance from extending the window does not restore
a uniform short span at its fixed cap L=floor(5M/8).

The argument does not exclude adaptive choices of other
windows or a certificate using one row and literal non-equality.
Nor does a coefficient lower bound prove the same lower bound
for every reduced evaluated linear form: evaluation can cancel
coefficients and common factors.

The same algebra applies at any prescribed cap L=M-p with
M>=2p and p tending to infinity. Moving the cap changes which
period puts its complementary degree exactly at that cap.
This does not refute the degree-slack theorem for words already
in the two-dimensional branch at a smaller, fixed baseline cap.

## 4. Repair by a short residual

Put s=ell-h in {1,2,4} and E=z^s-2^h. Directly,

```text
z^s(1+2^h z^h)C=E+2^h B.
```

Combining with (1), define

```text
S=2^[h floor((M+h+s+1)/p)],
Q_new=S rem_B[z^(M+s-1)T(1+2^h z^h)],
P_new=(Q_new A-S z^M E)/B.                          (8)
```

The row is integral, by monomial reduction modulo B and
B(0)=1. Its exact properties are

```text
deg Q_new<p,       deg P_new=L+s,
Q_new A-P_new B=S z^M E,
Q_new H_M-P_new=0 mod z^M,
max|coeff(P_new,Q_new)|<=6S(1+2^h)2^(L+s).           (9)
```

The l1 norm of T is six. Monomial reduction cannot increase
coefficient magnitudes; convolution with c_i<=2^i proves
the numerator bound. Since M/p is bounded on these windows,
the coefficient logarithm in (9) is O(M).

At q in (1/8,1/4), E(q)<0. Thus (A,B) and the new row
have independent evaluated pairs. Their degree overhead is
at most four and their extra denominator price is O(d).
The literal cleared-form margin is therefore
(3 log_2 3-3)k-o(k), exactly as proved in the parent
residual account. This repairs the certificates on the
counterfamily without assuming anything about its actual continuation.

## 5. Exact finite controls and post-mortem

At n=10 the exact parameters are

```text
k=1024, d=16, M=512, L=320, p=192, h=95, ell=97,
D_*=(2^9215-1)/[(2^95-1)(2^97-1)].
```

D_* has 9024 bits. The explicit primitive monomial complement
has 9119-bit coefficients, although its top 3-valuation is zero.
The table subtracts the universal 3k+2 allowance and cancels
the actual evaluated gcd on both size and precision sides.
The unknown additive log_2 C_nu is not included.

| row | degree | coefficient bits | formal margin floor | actual-error floor |
| --- | ---: | ---: | ---: | ---: |
| monomial complement | 320 | 9119 | -8285 | -8095 |
| period model | 192 | 96 | 3831 | not inferred |
| residual C | 415 | 191 | -1524 | -1334 |
| residual E | 322 | 191 | 592 | 828 |

For E, the remainder and literal-tail valuations are 12012
and 12797, and the cancelled gcd has 2-valuation 736.
The unequal valuations give the exact available valuation
12012 before cancellation. For the period row the two
valuations are both 12061; only a lower bound is inferred.
The n=7 repaired row has a negative formal margin -65;
the theorem is eventual, not a claim that every small window works.

The failed fixed-degree bound breaks at the necessary divisor
(4). More searches for full short spans at that degree cannot
repair it. The first cheap repair, using (1) alone and residual C,
has degree L+h. Its small coefficient height does not compensate
for the additional denominator powers, as the table shows.
The useful repair changes the residual and prices its degree;
it does not relabel the original rows as near-units.

The construction is extended to arbitrary two-run ratios in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/residual_certificates/_index|short
exponent-relation argument]]. It is a tested successor to a
refuted helper bound. General residual selection, evaluated
nonvanishing and the remaining rational exceptions stay open.
The actual finite rows and all displayed prices are reconstructed
by the accompanying evidence, without repeating any lattice search.
