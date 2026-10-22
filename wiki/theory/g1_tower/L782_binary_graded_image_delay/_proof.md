---
name: theory/g1_tower/L782_binary_graded_image_delay/_proof
desc: |
  A reduced mod-five rational model forces every sufficiently
  low-degree integer contact row onto one evaluated line. Dividing
  a binary period row by five leaves that line, giving a linear
  lower bound on the degree and contact slack of any lift.
tags: []
sources: []
created: 2026-10-21T04:42:25Z
updated: 2026-10-21T04:42:25Z
---

# theory/g1_tower/L782_binary_graded_image_delay/_proof

This is an author-recorded proof by Plasma AI of
[[theory/g1_tower/L782_binary_graded_image_delay/_index|L782]].
All polynomial identities are over Z unless a reduction is stated.

## 1. The binary period and its reduced model modulo five

Put T=(1-z)(1-2z), t=4m, gamma=2^t, and

```text
A=sum_(i=0)^(2t-1) 2^min(i,t) z^i,       B=1-gamma z^(2t),
A0=z+(1-2z)(1+z^t),                     B0=T(1+z^t).
```

The coefficients of H=A/B have ratios two for t successive
steps and one for the next t steps, repeated indefinitely.
Direct multiplication of the two finite geometric sums gives

```text
T A = z(1-gamma z^t)+(1-2z)B.                       (1)
```

In F_5[z], gamma=1 and T divides 1-z^t: its two distinct
roots are 1 and 3, both fourth roots of unity. With
G=(1-z^t)/T in that polynomial ring, (1) gives

```text
A mod 5=G A0,             B mod 5=G B0.             (2)
```

The pair A0,B0 is coprime over F_5. At a root of 1+z^t,
A0=z is nonzero. At z=1, A0=-1, and at z=3, A0=3.
These account for all roots of B0 over an algebraic closure.
Also B0(0)=1, deg A0=t+1 and deg B0=t+2. Thus the reduced
series H modulo five is A0/B0, with no denominator at zero.

## 2. An obstruction in the true integer image

Let (P,Q) be any integer contact-K row of degree at most j.
Reducing its formal contact equation modulo five gives

```text
Q A0-P B0 = 0 modulo z^K.
```

The polynomial on the left has degree at most j+t+2. If
j+t+2<K, it is identically zero over F_5. In particular
every actual integer image at q obeys

```text
A0(q) Q(q)-B0(q) P(q)=0 modulo 5.                  (3)
```

This is a necessary condition on integer rows. No converse
or modular lifting claim is used.

Now q modulo five is 2 or 4. Consequently q^t=1 modulo
five and T(q) is a unit. Equation (1) shows that both
A(q) and B(q) are divisible by five in Z_(5). A second
identity, still over Z, is

```text
A0 B-B0 A=(gamma-1)z^(t+1).                        (4)
```

Indeed substituting (1) into the left side leaves
`z[B-(1+z^t)(1-gamma z^t)]`. Moreover

```text
(gamma-1)/5 = (16^m-1)/5 = 3m modulo 5,
```

which is nonzero by hypothesis. The evaluated pair
(A(q)/5,B(q)/5) therefore violates (3), since its left
side is `3m q^(t+1)=3m q` modulo five. Multiplying this
pair by q^(L-2t), or by any integer prime to five, preserves
the violation. This proves every stated no-lift assertion.
It also proves divisibility of E_L(r), because D is a unit
at five and r has degree L.

## 3. The combined degree and contact price

Substituting j=L+s and K=M-e into the strict inequality
in Section 2 shows that a lift requires

```text
s+e >= M-t-2-L.                                   (5)
```

For all sufficiently large M choose m within a bounded
distance of 3M/64, with 5 not dividing m, and put t=4m
and L=floor(5M/8). Then 2t<=L<M-t-2 and the right side
of (5) is 3M/16+O(1). The row z^(L-2t)(A,B) has degree
L, height gamma=2^t, and exact contact with the entire
periodic series. Its logarithmic coefficient height is
O(M), which is o(Md) when d tends to infinity.

Nonmembership is independent of coefficient height. Thus
neither an arbitrarily large height bound nor a combined
o(M) degree increase and contact loss repairs this example.
This is not a lower bound against operations that change
the target rational pair or invoke a separate model exit.

For completeness, there is an integer lift at degree M.
Write v=E_M(r)/5 in Z^2 and choose an integer h with
5h=1 modulo x^M. Set k=(5h-1)/x^M. The row

```text
u=h r-k(v_1 z^M,v_2 z^M)
```

has integer coefficients, degree at most M, and contact M.
Its evaluated homogeneous pair is `5h v-k x^M v=v`.
This proves existence at that degree, without asserting
an affordable height or a sharp first lifting degree.

## 4. Actual plateau points and the bounded-model scope

For D=3^d and x=2^a, a=floor(d log_2 3)-2, the residue
of q modulo five is 2^(a+d), since the inverse of 3 is
2 modulo five. As d increases by one, a+d increases
by either two or three. The two bad exponent residues
modulo four are 0 and 3. From 3, either increment leaves
this set; from 0, at most one further bad residue, 3,
can occur. Hence among every three consecutive depths
at least one has q modulo five in {2,4}.

The inequalities 1/8<q<1/4 follow directly from the
definition of a. Since 1<=c_i<=2^i,

```text
0<H(q)<=sum_(i>=0)(2q)^i=1/(1-2q)<2.               (6)
```

The prescribed periods fit ordinary logarithmic windows
M=ceil(8k/d) at cofinally many plateaus. Distinct such
forward windows can be prescribed independently within
the arbitrary-choice word. No global rational seed is
constructed by doing so.

The periodic model also meets any finite periodic past
test that stays at this depth. For each cyclic rotation
of the bits, its series has denominator 1-gamma z^(2t)
and numerator of degree 2t-1 with leading coefficient
a power of two. At q, that series has 3-adic valuation
d, and its literal shifted model
`y_j=-(1-2^d/D)H_j(q)` is a 3-adic unit. The identities

```text
H_j=1+2^(b_j) z H_(j+1),
y_j=2^(a+b_j)y_(j+1)/D-(D-2^d)/D
```

hold exactly. Integrality of y_j gives the required
preceding-run congruence for y_(j+1), with the actual
preceding bit b_j. Iteration gives every finite ordered
comparison on the repeated past.

On the real side, (6) bounds all these literal models
in absolute value by two. They are therefore already
excluded whenever the separate signed seed-growth
interface applies. The obstruction decides against
unconditional arithmetic division, not against a
restricted supplier on the still-uncovered profiles.
