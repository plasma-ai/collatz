---
name: theory/g1_tower/L764_balanced_literal_orbit/_proof
title: Balanced homogeneous lifting of a literal orbit
desc: |
  Balanced base-D division gives proper comparison models;
  primitive division by Dz-x bounds every transition carry by two.
tags: []
sources: []
created: 2026-10-20T23:22:20Z
updated: 2026-10-20T23:22:20Z
---

# Balanced homogeneous lifting of a literal orbit

***

This is the author proof of
[[theory/g1_tower/L764_balanced_literal_orbit/_index|L764]],
by Plasma AI. Polynomial height means the largest absolute
coefficient. Homogenization in this proof always uses the
specified common degree h, including for polynomials of
smaller actual degree.

## Balanced homogeneous digits

Let K=(D-1)/2 and let v be an integer with |v|<=D^h.
Set r_h=v. For j=h,h-1,...,1 choose the unique integer p_j
in [-K,K] satisfying

```text
p_j x^j = r_j mod D,
r_(j-1)=(r_j-p_j x^j)/D.
```

This is possible because x is a unit modulo D. Put p_0=r_0
and P_v(z)=sum_(j=0)^h p_j z^j. Successive substitution gives

```text
sum_(j=0)^h p_j x^j D^(h-j)=v.                    (1)
```

The constant coefficient obeys

```text
|p_0| <= |v|/D^h + K sum_(j=1)^h q^j
       < 1+K/3=(D+5)/6 <=K.                     (2)
```

Thus the same bound K holds for every coefficient. Reduction
of (1) modulo x gives p_0 D^h=v mod x. In particular p_0 is
odd whenever v is odd.

If D divides v, the first digit p_h is zero. If v/D is a
3-unit, the next digit satisfies

```text
p_(h-1) x^(h-1)=v/D mod D
```

and is a 3-unit. In that case deg P_v=h-1. If v itself is
a 3-unit, p_h is a 3-unit and deg P_v=h.

## Models and transition carries

Apply this construction to v=-D A_j and to v=B N, and call
the resulting polynomials P_j and Q respectively. The height
hypothesis permits every application. N is an odd 3-unit;
hence Q(0) is odd, Q has degree h, and every P_j has degree
h-1. All their leading coefficients are 3-units. Equation
(1) proves both evaluation identities on the card.

The integer orbit equation gives

```text
P_j(q)=Q(q)+2^b_j q P_(j+1)(q).                  (3)
```

Consequently R divides the integer polynomial
P_j-Q-2^b_j z P_(j+1) over Q[z]. Since R is primitive,
Gauss's lemma makes the quotient C_j integral. Its degree
is at most h-1, and the quotient is unique.

For every nonzero integer polynomial C,

```text
||RC||_infinity >= (D-x)||C||_infinity.            (4)
```

Indeed choose an index i at which |C_i| is maximal and inspect
the coefficient D C_i-x C_(i+1), taking the missing coefficient
to be zero. The dividend in (3) has height at most 4K. Thus

```text
||C_j||_infinity <= 4K/(D-x)<8/3.
```

Its coefficients are integers, so their absolute values are
at most two.

Let t=Q_h and p=(P_(j+1))_(h-1). Comparing leading
coefficients gives

```text
D (C_j)_(h-1)=-t-2^b_j p.                        (5)
```

Both p and t lie in [-K,K]. If b_j=0, divisibility by D
and |-t-p|<=D-1 force p=-t and a zero carry. If b_j=1,
then 2p=-t mod D. When t is even, the unique balanced
representative is p=-t/2. When t is odd, it is

```text
p=(-t+sgn(t)D)/2.
```

Substitution in (5) proves the stated endpoint formula.

Multiply the transition identity by c_j z^j and sum from
j=0 to M-1. The P terms telescope because
c_(j+1)=2^b_j c_j. Rearranging gives exactly

```text
QH_M-P_0=-R sum_(j<M)c_j z^j C_j-c_M z^M P_M.     (6)
```

Since R(0)=-x is nonzero, (6) also shows that (P_0,Q)
has order-M contact if and only if the weighted carry sum
is divisible by z^M. No individual zero-carry assertion
was used or proved.

## Degree price along the finite orbit

The recurrence and D/x<8 imply

```text
|A_(j+1)|<8|A_j|+8B.
```

Induction yields

```text
|A_j| < 8^j(H_0+8B/7) <= (15/7)8^j H_0
```

for positive j; the weaker bound 3*8^M H_0 holds for all
j and also bounds B. Taking

```text
h=max(2,ceil(log_D(3D*8^M H_0)))
```

therefore meets the height hypothesis. Since H_0>=1 and
D>=3^6, rounding gives

```text
h<=2+[log_2(3H_0)+3M]/log_2 D.
```

This proves the degree bound. The construction does not require
coprimality of P_j and Q, and none is asserted. Their
evaluated denominator is nonzero, so cancelling a common
polynomial factor would preserve their value, but a height
bound for that optional operation is not part of the claim.

## A constrained carry row and its return

Write K_M=sum_(j<M)c_j z^j C_j and k_i=[z^i]K_M, setting
k_i=0 for negative i. The carry bound and c_j<=2^j give

```text
|k_i| <= 2 sum_(j=0)^i 2^j < 2^(i+2)  for i>=0.  (7)
```

Take V=sum_(j=0)^r v_j z^j. Requiring the coefficients
of R V K_M at indices r+2,...,M-1 to vanish imposes m
integer homogeneous equations on n unknowns, where
n=r+1, m=M-r-2 and n>m. Their entries are

```text
D k_(i-j-1)-x k_(i-j),
```

of absolute value at most H=D 2^(M+2). This same bound
holds for the entries used to compute all coefficients
of R V K_M below degree M.

For completeness the needed small-vector bound is a
pigeonhole calculation. Apply the equation matrix to the
(J+1)^n integer vectors in {0,...,J}^n. There are at
most (2nHJ+1)^m possible images, and

```text
(J+1)^n > J^n >= J^m(2nH+1)^m >= (2nHJ+1)^m.
```

The definition of J proves the middle inequality; the
last uses J>=1. The difference of two vectors with the
same image is a nonzero integer solution of height at
most J. This also covers m=0, when J=1.

Let W be the truncation of R V K_M through degree r+1.
The imposed equations give R V K_M-W=0 mod z^M, and
coefficientwise multiplication gives ||W||<=nHJ.
Equation (6) now yields

```text
Q V H_M-(P_0 V-W)=0 mod z^M.                     (8)
```

Since Q V is not zero, this is a nonzero row. Its degree
is at most h+r. Finally the evaluation identities give

```text
B N(P_0 V-W)(q)+A_0 D(Q V)(q)=-B N W(q).          (9)
```

Thus W(q)!=0 is precisely the desired literal
nonvanishing. The construction proves no such condition.
If W(q)=0, primitivity of R instead gives W=R W_1,
and (W_1,V) is an ordinary order-M row for K_M of
degree at most r. Dividing out this common factor
removes the constraint on the denominator; it does not
give a nonvanishing return for H_M.

In fact an integer carry polynomial alone forces a price
on that numerator. Write R V K_M-W=z^M T, with T
integral. Evaluation gives W(q)=-q^M T(q), so
v_2(W(q))>=aM because D is odd. If e=deg W and
W(q)!=0, the nonzero integer D^e W(q) is divisible
by x^M. On the other hand

```text
|D^e W(q)|<=||W|| D^e/(1-q).
```

This proves the height lower bound on the card. It uses
no rational-seed or binary hypothesis. In particular,
requiring the carry denominator to vanish at q transfers
the entire 2-adic precision to its numerator; it does not
make a cheap nonzero numerator available.
