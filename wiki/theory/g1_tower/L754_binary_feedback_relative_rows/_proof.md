---
name: theory/g1_tower/L754_binary_feedback_relative_rows/_proof
desc: |
  Binary feedback blocks, exact contact, relative estimates and
  a surviving pole derived from an algebraic unit.
tags: []
sources: []
created: 2026-10-21T00:16:15Z
updated: 2026-10-21T00:16:15Z
---

# theory/g1_tower/L754_binary_feedback_relative_rows/_proof

This author-recorded proof by Plasma AI establishes
[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754]].
It uses no unproved uniform selection premise.

## 1. A freely chosen binary feedback block

First take integers h>p>=1 and a polynomial
B(t)=sum_(j=0)^p e_j t^j with all e_j in {0,1} and
e_0=e_p=1. Define

```text
A(t)=t^h/(1-t^h B(t))
    =t^h+t^(2h)B(t)+t^(3h)B(t)^2+....             (1)
```

For m<3h, its coefficient a_m=[t^m]A is either zero or one.
Its nonzero positions are exactly

```text
S={h} union {2h+j:e_j=1}.                          (2)
```

Let j_0 be the least positive index with e_(j_0)=1. The
coefficient of t^(3h) in (1) is one; the next nonzero
coefficient from that block is 2 at t^(3h+j_0).
The earlier block ends before 3h because p<h, and the
next block starts at 4h>3h+j_0. Thus all a_m before
T=3h+j_0 are binary, and a_T=2 is the first nonbinary one.

Substitute t=2z^2 and define

```text
F(z)=(1+z)/(1-t)+(z/t)A(t)=P(z)/Q(z),
Q=(1-t)(1-t^h B(t)),
P=(1+z)(1-t^h B(t))+z t^(h-1)(1-t).               (3)
```

There is no negative power in the second summand, since
A has order h>=1. The Taylor coefficients are

```text
[z^(2n)]F=2^n,
[z^(2n+1)]F=2^n(1+a_(n+1)).                       (4)
```

For a_(n+1) in {0,1}, the successive pair of transition
bits is a_(n+1), 1-a_(n+1). Consequently the first
K=2T-1=6h+2j_0-1 coefficients have binary ratios.
The coefficient at index K is 3*2^(T-1), following
2^(T-1), so the first forbidden ratio is exactly 3.

## 2. Degree, contact and coefficient height

For M>=288 use the h and p_max in the statement. We have
h<=M/6+1 and L<=5M/8, so

```text
M-L-2h-3>=M/24-5>=7.
```

In particular p_max>=3, and the allowed p interval is nonempty.
Also M<=6h-1 and L>=5M/8-1 give

```text
2p<=M-L-2h-3<=3M/8-2h-2<h/4,
```

so p<h. The degree calculation in (3) is exact:

```text
deg P=2(h+p)+1, deg Q=delta=2(h+p+1),
delta+L<=M-1.                                    (5)
```

The leading term of P is the odd-degree term from
-z t^h B(t); it cannot cancel against z t^(h-1)(1-t)
when p>=1. Since M-1-L<=L, (5) also gives delta<=L.

For Q, the coefficient of each power of t in
(1-t)t^h B(t) is 0, 1 or -1, and its leading coefficient
is -1. The constant and linear terms of 1-t are separate
because h>1. In P the only coefficient of absolute value
larger than one in the t-polynomials is the coefficient -2
of z t^h. Therefore

```text
max|coeff(P,Q)|=2^(h+p+1), P(0)=Q(0)=1.            (6)
```

The coefficients through degree M-1 in (4) use only a_m
with m<3h because M<=6h-1. They give exactly the word
specified by (2). This proves QH_M-P=0 mod z^M.

The height (6) is exp(O(M)) with an absolute constant, so
it fits D^(M/4)exp(O(M)) uniformly for D>=1. If an
integral representative in the normalized integer kernel is
required, multiplying by c_(L+1)<=2^(L+1) is another
exp(O(M)) price. It does not change a relative ratio.

## 3. Coprimality and contact uniqueness

At t=1 the numerator is (1+z)(1-B(1)), which is nonzero:
B(1)>=2 and z=+/-1/sqrt(2). At a root of
1-t^h B(t), we have t nonzero and t different from one.
There P=z t^(h-1)(1-t), also nonzero. These are all
roots of Q. Thus P and Q are coprime over the complex numbers,
and their joint integer content is one by their constant terms.

Let C,E be any other order-M contact pair of degrees at most L
with E nonzero. Its determinant against (3) satisfies

```text
CQ-EP=0 mod z^M,
deg(CQ-EP)<=L+delta<M.
```

It vanishes identically. Coprimality gives C=JP and E=JQ
for a nonzero polynomial J over the coefficient field. This
includes initial powers of z. Any common-factor cancellation
can remove only a factor of J, so the final denominator still
contains Q. The exhibited row needs no cancellation and has
valuation zero; no unconstructed division cost is being assumed.

## 4. Full-interval relative escape and the weaker cone

Submultiplicativity of the absolute coefficient sum at z=1/2 gives

```text
N(Q)<=(3/2)(1+2^(-h)B(1/2))
    <(3/2)(1+2^(1-h))<2.                          (7)
```

For 0<q<=1/4 put t_q=2q^2<=1/8. Because
(1-t_q)B(t_q)<=1 and h>=2,

```text
Q(q)=1-t_q-t_q^h(1-t_q)B(t_q)
    >=1-t_q-t_q^h>=7/8-1/64=55/64>3/4.           (8)
```

Thus Q(q)/N(Q)>3/8, whereas
(2q)^M/(1-2q)<=2^(1-M)<3/8. This proves strict relative
escape for every allowed q.

At z=1/7 put tau=2/49<1/4. We similarly have

```text
sum_j |Q_j|7^(-j)<=(1+tau)(1+tau^h B(tau))
                 <=(5/4)(1+(1/16)/(3/4))
                  =65/48<2.
```

Subtract the constant term to obtain the strict radius-1/7 cone.
This is checked on the primitive row itself; no inheritance of
coefficient dominance under division is used.

## 5. A pole outside every dyadic-binomial product

The function t^h B(t) is strictly increasing on [0,1], starts
at zero and has value B(1)>=2 at one. Hence 1-t^h B(t)
has a unique positive root theta in (0,1). It satisfies theta>1/2,
since 2^(-h)B(1/2)<2^(1-h)<1. Thus
rho=sqrt(theta/2)>1/2 is a positive root of Q. It survives
in every competing denominator by Section 3.

The polynomial t^h B(t)-1 is monic with integer coefficients
and constant term -1. Its root theta is an algebraic unit:
theta and its inverse are algebraic integers, the latter by the
reversed polynomial. If rho were a root of 1-2^s z^r with
r>=1 and 0<=s<=r, then

```text
theta^r=2^r rho^(2r)=2^(r-2s).                     (9)
```

A rational algebraic unit is 1 or -1: both it and its inverse
must be rational integers. Positivity in (9) therefore gives
theta^r=1, contradicting theta<1. So rho is no allowed
binomial root.

Every root of a rational divisor of a finite binomial product
is a root of one of its factors. A scalar or monomial adds no
positive nonzero root. Equation (9) excludes that entire divisor
class for every competing denominator, even after common-factor
cancellation.

The constructed pole is larger than 1/2. It is a general pole
compatible with relative escape, not an unstable pole or a
counterexample to the weak cone. The arbitrary feedback block
occupies only the positions in (2); it does not encode an
arbitrary full transition word.
