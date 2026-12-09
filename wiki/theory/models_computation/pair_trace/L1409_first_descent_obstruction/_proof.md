---
name: theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof
desc: "Positive first descents with fixed valuation endpoints, bounded squared-logarithmic drop and unbounded centered odd count."
tags: []
sources: []
created: 2026-10-24T22:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/pair_trace/L1409_first_descent_obstruction/_proof

***

This is the author-recorded proof of
[[theory/models_computation/pair_trace/L1409_first_descent_obstruction/_index|L1409's
first-descent supplier obstruction]]. All logarithms are natural.

## One-sided approximants

Put rho=log(2)/log(3). Unique factorization makes rho irrational, and
3^3<2^5 and 2^3<3^2 give 3/5<rho<2/3. There are arbitrarily large
integers L,A satisfying

~~~text
0<L*rho-A<1/L.                                           (1)
~~~

For completeness, maintain rational bounds a/b<rho<c/d with bc-ad=1,
starting at 0/1 and 1/1. Replace the appropriate endpoint by the
mediant (a+c)/(b+d). The determinant remains one. Each endpoint changes
infinitely often: if one became fixed, repeated mediants would make the
other tend to that fixed rational, eventually cross rho, and force the
opposite update. Lower denominators are consequently unbounded. After
an upper update d>b, and

~~~text
0<b*rho-a<b*(c/d-a/b)=1/d<1/b.
~~~

Taking A=a,L=b at such updates gives (1). The comparisons are exact:
p/q<rho if and only if 3^p<2^q.

## A parity word whose first contracting prefix is last

Choose such a pair with L>=8. For 0<=i<L put A_i=ceil(rho*i), and
put A_L=A. Write epsilon=L*rho-A. Since
0<epsilon<1/L<2rho-1, the last three unmodified ceiling counts are
A-1,A,A+1. Replacing the final one by A gives increments
q_i=A_(i+1)-A_i in {0,1}, ending in 1,0. The first three increments
are 1,1,0. Every proper nonempty prefix has

~~~text
3^A_i/2^i>1  (1<=i<L),       3^A/2^L<1.                 (2)
~~~

There is a residue r modulo 2^L that realizes this parity word. To
construct it, maintain

~~~text
T^i(m)=(3^A_i*m+B_i)/2^i,
B_0=0,
B_(i+1)=3*B_i+2^i if q_i=1, and B_i otherwise.           (3)
~~~

At stage i the current residue modulo 2^i has two lifts modulo 2^(i+1).
Adding 2^i changes the i-th endpoint by the odd number 3^A_i, so exactly
one lift has parity q_i. Induction constructs r in [0,2^L), and every
positive m=r+2^L*k follows the word. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.) This is a finite congruence argument,
without randomizing high bits or claiming an infinite word is integral.

Choose m in that progression with

~~~text
m>B_L/(2^L-3^A).                                        (4)
~~~

By (2) and the nonnegative intercepts, every proper nonempty prefix
exceeds m; (4) makes y=T^L(m)<m. Thus L is its actual first descent.

## Fixing both endpoint valuation pairs

Increasing k by one changes m by 2^L and y by 3^A. Hence k can be
chosen modulo 2 to make y even, and modulo 3 to make m+1 nonzero
modulo 3. These conditions are compatible. At most five increments of
k after the first admissible size in (4) are needed.

The initial bits 1,1,0 imply m=3 modulo 8. To see the landing residue,
the penultimate bit is odd, so its image is 2 modulo 3; the final bit
is even, so dividing that image by two gives y=1 modulo 3. Consequently

~~~text
(v_2(m+1),v_3(m+1))=(2,0),
(v_2(y+1),v_3(y+1))=(0,0).                              (5)
~~~

The second equality uses y even and y+1=2 modulo 3. This forces the
difference of every finite-valued g in the statement to be the same
finite number g(2,0)-g(0,0) throughout the construction.

## Size and logarithmic drop

Expanding (3) gives

~~~text
B_L/3^A=sum_(j:q_j=1) 2^j/3^(A_j+1)<=L/3.               (6)
~~~

Indeed the proper prefix slopes are at least one, including the empty
prefix. The denominator in (4) is a positive integer, so its right side
is less than (L/3)2^L. The least sufficiently large element of the
residue class, followed by the at most five increments just used, obeys

~~~text
1<=y<m<(L/3+7)2^L<4^L  (L>=8).                         (7)
~~~

For the last inequality, L/3+7<2^L holds at L=8 and persists on
increasing L. In particular log m<2L.

Let delta=L log(2)-A log(3). Formula (1) gives
0<delta<log(3)/L. The strictly positive affine intercept in (3) implies
y>exp(-delta)m. Therefore

~~~text
0<log(m/y)<delta,
0<(log m)^2-(log y)^2
  =log(m/y)*(log m+log y)<4 log(3)<6.                    (8)
~~~

In contrast, the centered count is

~~~text
c_L(m)=A-L/2>(rho-1/2)L-1>L/10-1.                       (9)
~~~

It tends to infinity as these approximants grow.

## Exclusion and scope

For p(s)=p_2 s^2+p_1 s+p_0, (8) bounds the polynomial difference
above by 6|p_2|+log(3)|p_1|. Equation (5) adds the fixed difference
g(2,0)-g(0,0). Equation (9) eventually exceeds this sum plus any
specified real C, proving the claim.

Replacing log x by log(x+1) only reduces the positive logarithmic drop.
Since m is integral, (7) also gives m+1<=4^L, so the same bound on the
squared-logarithmic drop applies. A uniformly bounded additional
remainder changes the endpoint difference by a bounded amount, absorbed
in the arbitrary allowance C.

The proof excludes a particular sufficient payment for a first-descent
induction. It does not require, or prove, that every hypothetical upper
bound on an orbit's surplus must admit that payment. In particular no
impossibility for all finite-state formulas, full-cofactor corrections,
history-dependent functions or signed averaged inequalities follows.

## Finite evidence

The brackets 5/8<rho<7/11, 41/65<rho<53/84, and
306/485<rho<359/569 have determinant one and larger upper denominator.
They certify (1) for L=8,65,485. The corresponding centered counts are
1,17/2,127/2. The evidence constructs the residues and checks every
trajectory prefix, descent, size bound and valuation pair using integers.
It also checks longer words with 0<Lrho-A<1; those latter examples
certify a bounded log drop but are not used as squared-log certificates.
The infinite conclusion rests on the construction above.
