---
name: theory/g1_tower/L756_renewal_degree_price/_proof
desc: |
  Row-wise integer counting supplies the upper price. A binomial
  resultant gives a matching-order lower delay for two-run words,
  uniformly over valuations and common-factor removals.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# theory/g1_tower/L756_renewal_degree_price/_proof

***

This author-recorded proof by Plasma AI establishes
[[theory/g1_tower/L756_renewal_degree_price/_index|L756]].
The upper bound and the real escape of its short row are separate
questions; only the former is asserted for arbitrary words.

## 1. An affordable renewal row after degree slack

Write s_n=2c_(n-1)-c_n for n>=1 and s_0=0.
For each n, s_n is either zero or c_n. For R=r+s<=L-1
form the r by u integer matrix, u=R+1,

```text
A_(a,j)=s_(L+1+a-j)/c_(L+1-j),
0<=a<r, 0<=j<=R.
```

Each denominator divides a nonzero numerator because all c_i
are powers of two and the indices increase. The entries lie in
[0,2^a]. Map the (H+1)^u integer points of [0,H]^u through A.
The number of images is at most

```text
product_(a<r)(u H 2^a+1)
 <=(2u)^r (H+1)^r 2^[r(r-1)/2].                 (1)
```

The hypothesis H^(s+1)>(2u)^r 2^[r(r-1)/2], with
u-r=s+1, makes (1) smaller than the number of points.
Two points have the same image. Their difference is a nonzero
integer W with AW=0 and ||W||_infinity<=H.

Put

```text
beta_j=c_(L+1)/c_(L+1-j), V_j=beta_j W_j,
U=(V S_M)_(<=L), P=V-U, Q=(1-2z)V.             (2)
```

The remaining coefficients of V S_M below M vanish by AW=0.
Thus (2) is an order-M contact row and its degrees are at most L.
For n<=L and j<=n,

```text
beta_j s_(n-j)<=c_(L+1),
|V_j|<=c_(L+1)H, |U_n|<=u c_(L+1)H.
```

Consequently the joint height of P,Q is at most
(u+1)c_(L+1)H. No sign or geometric property of W was used.

Take the least power of two H satisfying the strict hypothesis.
Since c_(L+1)<=2^(L+1),

```text
log_2 height(P,Q)
 <=L+2+log_2(u+1)
   +[r(r-1)/2+r log_2(2u)]/(s+1).              (3)
```

At the stated logarithmic scales take s=ceil(M/d).
Eventually R<=L-1. Since r<3M/8, d=O(log M), and
d log M=o(M), (3) gives

```text
log_2 height(P,Q)<=9Md/128+O(M).                (4)
```

In particular 9/128<(log_2 3)/4, so (4) is inside the
stated height price. Entering the original normalized
integer kernel costs at most another c_(L+1), an exp(O(M))
factor. Integer content and common monomials can be removed.
Removing a general common polynomial has the usual exp(O(M))
coefficient cost; (4)'s leading constant is unaffected.
None of these operations establishes relative escape.

## 2. A periodic family and its modular conductor

Now use the lower-bound parameters. Put eta=r-2h, so
0<=eta<=3. Since h is odd and t is a power of two,
gcd(h,ell)=gcd(h,t)=1. Also

```text
p=2h+t=r+t-eta,
p+L-M=t-eta-1<t.                              (5)
```

Consider any cyclic phase of 1^h 0^ell. Write its generating
function as A_s/B, where

```text
B=1-2^h z^p,
A_s=sum_(i=0)^(p-1)c_i^(s) z^i.
```

The coefficients of A_s are positive integers at most 2^h.
For the phase zero numerator A_0, direct summation gives

```text
J(z)A_0=z(1-2^h z^h)+(1-2z)B,
J(z)=(1-z)(1-2z).                              (6)
```

A common root of A_0,B would have both rho^ell=1 and
|rho|=2^(-h/p)<1, impossible. Removing the first s terms
of A_0/B gives

```text
c_s z^s A_s=A_0 mod B,                         (7)
```

where c_s is a power of two and z is invertible modulo B.
Thus A_s,B are coprime for every phase. The renewal numerator
C_s=B-(1-2z)A_s is also coprime to B, since B(1/2) is nonzero.

Set

```text
N=2^(h ell)-1, G=(2^h-1)(2^ell-1), D_*=N/G.
```

The two factors of G are coprime and divide N. Choose
integers a,b with ha+ell b=1 and, modulo N, set tau=2^(-ha).
Then

```text
tau^ell=1, tau^h=2^(-h),
B(tau)=1-2^h tau^p=0,
1-2^h tau^h=0, tau^t=2^h.                     (8)
```

The elementary gcd formula for powers of two gives

```text
gcd(N,1-tau)=2^h-1,
gcd(N,1-2tau)=2^ell-1,
gcd(N,J(tau))=G.                              (9)
```

For example gcd(ell,a)=gcd(h,b)=1, and negative powers
are cleared by units modulo the odd integer N. All identities
here hold for the actual cyclic phase; phase changes introduce
only the unit c_s tau^s.

## 3. Retain the determinant through every cancellation

Fix any initial valuation 0<=v<L. Put K=M-v and m=L-v.
Start with any nonzero integer contact pair P,Q of degrees at
most m and order K whose rational function is not A_s/B.
Since K>m, a nonzero contact row necessarily has Q nonzero.

In particular this includes every nonzero renewal row U,V with

```text
V S_K-U=0 mod z^K,
deg U<=m, deg V<min(m,p),
P=V-U, Q=(1-2z)V.                              (10)
```

Equality P/Q=A_s/B in (10) would give V C_s=U B;
coprimality would force B to divide V of degree below p.
Thus this renewal degree restriction guarantees that the model
is different. The ensuing height bound applies to all different
contact models, not only to renewal rows.

Remove joint integer content and any common polynomial factor
of degree g and order w at zero, with 0<=w<=g. The resulting
integer pair P_*,Q_* has degree at most m-g, contact at least
K-w, and still is not the period model. Hence

```text
Q_* A_s-P_* B=z^(K-w) E,
E in Z[z], E nonzero,
deg E<=m-g+p-(K-w)
     <=p+L-M<t.                               (11)
```

Gauss's lemma justifies integral division by a primitive common
factor. An exact evaluation factor Dz-x is included among these
factors; it has w=0. There is no assumption that removing a
factor preserves the real relative inequality.

Multiply (11) by c_s z^s J and evaluate at tau modulo N.
Equations (6)-(8) kill the left side. The factors c_s, tau
and 2 are units, so (9) yields

```text
D_* divides E(tau).                           (12)
```

If C is the joint height of the final pair, convolution in
(11) and the bounds for A_s,B give

```text
||E||_infinity<=(p+2)2^h C.                    (13)
```

Thus the following price is a price of the final pair, not of
an uncancelled presentation. The same bound holds at every v.

## 4. The resultant forces the price

The polynomial F(z)=z^t-2^h is irreducible over Q because
gcd(h,t)=1. Here is a short valuation proof. All its roots in
an algebraic closure of Q_2 have 2-adic valuation h/t. A monic
rational factor is integral by Gauss's lemma. If its degree is
j, its nonzero integer constant coefficient has valuation jh/t,
an integer. Coprimality forces t to divide j, so no nontrivial
factor exists.

By (11), E has degree below t. Therefore the integer
R=Res(F,E) is nonzero. The integral resultant identity,
evaluated at tau modulo D_*, together with (8) and (12),
shows that D_* divides R. This works over the composite
modulus as well; no finite-field assumption is made.

Every complex root of F has modulus rho=2^(h/t)>=2.
Writing C_E=||E||_infinity,

```text
|E(root)|<=C_E sum_(j=0)^(t-1)rho^j
          <2 C_E rho^(t-1),
0<D_*<=|R|<(2 C_E)^t 2^[h(t-1)].              (14)
```

Since D_*>2^(h ell-p), substitution of (13) into (14)
gives exactly

```text
log_2 C>(h^2-h)/t-h-2-log_2(p+2).              (15)
```

This proves the lower bound for all the different contact models,
and in particular for (10), after all cancellations. It is not
inferred from the size of any one constructed basis row.

## 5. Unbounded retry delay and its cheap repair

At each sufficiently late actual scale choose the largest power
of two t<=M/(64d). Then

```text
M/(128d)<t<=M/(64d),
h=3M/16+O(1), t<=h, p<=L-1.                   (16)
```

The lower bound (15) is at least
(9/4)Md-O(M+d). It exceeds
(M/4)d log_2 3+cM for every fixed c at all sufficiently
late scales. Thus no affordable row at any valuation can have
renewal denominator degree below p. Since p-r=t-eta,
recovering an affordable renewal row requires more than
M/(128d)-3 extra degrees beyond r.

More generally, every affordable original contact row must share
the period function. At v=0, coprimality of A_s,B means such
rows are its polynomial multiples of degree at most L-p.
Their coefficient span has dimension at most L-p+1. The
monomial multiples z^j(A_s,B), 0<=j<=L-p, have height 2^h
and are independent, so equality holds. The full order-M kernel
has dimension at least 2L-M+2; hence its affordable span can
miss at least p-r=Omega(M/d) directions on actual binary words.
This is a concrete arithmetic loss of span, with a positive
period model still supplying relative escape.

There is an inexpensive successful row at that degree. Take
V=B and U=C_s. Then

```text
P=V-U=(1-2z)A_s, Q=(1-2z)B.
```

Their degrees are at most p+1<=L. Cancelling the displayed
factor gives the primitive, coprime pair A_s,B of height 2^h
and degree p. It has exact contact for the entire periodic
word. For 0<q<=1/4,

```text
B(q)>1/2, N(B)=1+2^(-ell)<2,
B(q)/N(B)>1/4>(2q)^M/(1-2q).
```

This is a complete priced relative repair on the counterfamily.
The shifted windows are disjoint eventually, so assigning these
periodic finite words at those windows gives one infinite choice
word defeating bounded renewal retries. It is a formal choice
word, not a claim that it has a positive Collatz realizer.

The arbitrary-word upper bound (4) and the lower bound (15)
identify the order of degree slack needed for arithmetic price.
They do not place a geometrically successful row among the short
ones. A uniform construction still must select real escape and
affordable height simultaneously within the original degree cap.
