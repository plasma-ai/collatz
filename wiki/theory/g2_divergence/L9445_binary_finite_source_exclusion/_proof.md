---
name: theory/g2_divergence/L9445_binary_finite_source_exclusion/_proof
title: "Proof: Long normal-order gaps exclude bounded binary sources"
desc: "A forced Hankel gap gives a bounded-height recurrence; rational-root removal and propagation on that whole gap contradict the positive geometric component."
tags: []
sources: []
created: 2026-10-28T08:03:30Z
updated: 2026-10-28T08:03:30Z
---

# Proof: Long normal-order gaps exclude bounded binary sources

***

Put P=243, Q=128, D=115 and lambda=P/Q. Suppose the finite trajectory
in the statement exists. Since y_0>=2, every state is positive and
increasing, and y_i<=lambda^i y_0. Define

```text
D_n=det(s_(i+j))_(0<=i,j<n).
```

All determinants below use only the stated finite digit word.

## A long interval of zero determinants

Apply L9444 with w defect rows and L=w+1. The matrix has w+2 columns.
Its rank rho is at most w. The bound of L9444 is increasing as a
function of rho, since sqrt(w+3)/2>=1. It follows that

```text
det(ker_Z M) <= (w+3)^((w+1)/2)/2^w,
||(y_0,...,y_(w+1))||_2 <= sqrt(w+2)lambda^(w+1)y_0.
```

Thus D_(w+1)=0 whenever log_2 y_0 is less than

```text
B(w)=8w-(w+1)log_2(w+3)/2-log_2(w+2)/2
     -(w+1)log_2(lambda).
```

The function B is strictly concave for real w>=1. Indeed, the sign
opposite to B'' is the sign of

```text
(w+5)/(w+3)^2-1/(w+2)^2,
```

whose positive numerator is w^3+8w^2+18w+11. At w=1000 and
w=15000 the exact integer inequalities

```text
4^w Q^(4w+2) > (w+3)^(w+1)(w+2)2^4000 P^(2w+2)
```

certify B(w)>2000. These are the two endpoint checks in the evidence
entry point. Concavity therefore gives B(w)>2000 throughout that
closed interval. Hence

```text
D_n=0 for 1001<=n<=15001.                         (1)
```

The largest forcing window needs the states through y_30001 and the
digits through s_30000, exactly the stated prefix length.

## A short recurrence valid for a long interval

The first 286 digits cannot all be zero. Otherwise Q^286 divides y_0,
contradicting 7*286>2000. If the first nonzero digit has index r<=285,
the order-(r+1) Hankel matrix is anti-triangular with anti-diagonal one,
so D_(r+1)!=0. Let h be the largest index at most 1000 with D_h!=0.
Together with (1), this says D_n=0 for h<n<=15001.

Solve the invertible order-h system for c_0,...,c_(h-1) such that
s_(j+h)=sum_(i<h)c_i s_(j+i), 0<=j<h. The normal-order identity in
L4350's proof says: if j>=h is the first later nonzero residual e_j,
then

```text
D_(j+1)=(-1)^((j-h)(j-h+1)/2) D_h e_j^(j-h+1) != 0.
```

It follows by subtracting recurrence columns: the lower-right block is
anti-triangular with that anti-diagonal, while the upper-right block is
zero. The absence of subsequent normal orders therefore gives an exact
recurrence for every 0<=j<15000.

Multiply the recurrence by D_h. We obtain a nonzero integral polynomial
a(X)=sum_(i=0)^h a_i X^i, with a_h=D_h, such that

```text
sum_(i=0)^h a_i s_(j+i)=0, 0<=j<J, J=15000.       (2)
```

Cramer's rule expresses each a_i as a determinant of an h-by-h binary
matrix. Hadamard and h<=1000 give

```text
max_i |a_i| <= h^(h/2) <= 1000^500 < 2^5000,
sum_i |a_i| < 2^5010.                            (3)
```

This bound is much larger than Q. No small-mass propagation hypothesis
is used.

## The recurrence cannot have the rational root lambda

Suppose a(P/Q)=0. Since P and Q are coprime, polynomial division gives
a(X)=(QX-P)b(X) with b in Z[X] and deg b<=h-1. For example, the
rational-root identity first gives Q|a_h; subtract its integral
leading factor and continue downward. If b_i denotes a coefficient,
a_i=Qb_(i-1)-Pb_i, with b_(-1)=0. Starting at the constant term gives

```text
|b_i| <= max_j |a_j|/(P-Q),
sum_i |b_i| < 2^5010.                            (4)
```

Set Z_j=sum_i b_i s_(j+i). By (2), QZ_(j+1)=PZ_j for 0<=j<J.
The Z_j are integers, so Q^J divides Z_0. Its bound (4) implies
Z_0=0, and then every Z_j for 0<=j<=J is zero. In particular, the
first h such equations give an element of the kernel of the invertible
order-h Hankel matrix. Thus b=0, a contradiction. We have proved

```text
a(lambda)!=0, and |a(lambda)|>=Q^(-h).            (5)
```

## Propagation and the positive real component

Let N_j=sum_i a_i y_(j+i). Equation (2) and the binary recurrence give
QN_(j+1)=PN_j for 0<=j<J. Thus Q^J divides N_0. By (3),

```text
|N_0| <= (sum |a_i|) lambda^h y_0 < 2^8010 < Q^J.
```

Consequently N_0=0 and N_J=0.

For completeness the real comparison requires no infinite extension.
Take T=J+h. Backward iteration from y_T gives

```text
y_j=c lambda^j+e_j, 0<=j<=T,
c=lambda^(-T)y_T,
e_j=(1-lambda^(-1))sum_(i=j)^(T-1) s_i lambda^(j-i),
0<=e_j<1, c=y_0-e_0>y_0-1>=1.
```

Now N_J=0, (3) and (5) imply

```text
c lambda^J Q^(-h) <= sum |a_i| < 2^5010.          (6)
```

But 243^10>2^79 proves lambda>2^(9/10). Since J=15000 and h<=1000,
the left side of (6) is greater than 2^(13500-7000)=2^6500.
This contradiction proves the claim.

## Controls and exact limits

The fixed trajectories y=0 and y=1 have zero geometric component and
fall outside y_0>=2. The denominator-two map with multiplier 3/2 has
positive infinite integer trajectories; it fails the forcing endpoint
inequalities. Replacing P by 3125 likewise fails the displayed ternary
band, so these constants do not transfer to the quinary system.
The full-digit control lacks the binary determinant bound. Signed
positive shortcut cycles do not supply this positive expanding binary
recurrence. These controls do not assert that any control settles the
larger source problem.

The available determinant estimate has bounded forcing range as a
function of log_2 y_0. A source exceeding 2^2000 is not contradicted by
the displayed argument. A formal word, a two-adic trajectory, or a
family of positive lifts with growing y_0 cannot substitute for the one
ordinary integer source used in the proof.
