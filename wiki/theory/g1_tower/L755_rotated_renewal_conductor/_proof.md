---
name: theory/g1_tower/L755_rotated_renewal_conductor/_proof
desc: |
  A twisted coefficient rotation enforces the weak cone, while a
  modular conductor survives primitive normalization and all factors.
tags: []
sources: []
created: 2026-10-21T02:28:09Z
updated: 2026-10-21T02:28:09Z
---

# theory/g1_tower/L755_rotated_renewal_conductor/_proof

***

This author-recorded proof by Plasma AI establishes
[[theory/g1_tower/L755_rotated_renewal_conductor/_index|L755]].
It uses only the stated binary words and elementary polynomial
identities. No uniform relative-width premise is assumed.

## 1. Periodic words and their renewal fractions

Use the statement's h,ell,p. They are coprime, at least two,
and satisfy h ell>=p^2/4-4. Also p>=24, M>=2p, and L>=p+1.
Let the unshifted infinite word be 1^h 0^ell, repeated.
Write c_i for its coefficients, and put

```text
B=1-2^h z^p, A_0=sum_(i=0)^(p-1)c_i z^i,
C=1-2^h z^h, J(z)=(1-z)(1-2z).
```

The series is A_0/B and direct summation gives

```text
J A_0=z C+(1-2z)B.                              (1)
```

The polynomials A_0 and B are coprime. A common root rho
would satisfy C(rho)=0 by (1), hence rho^ell=1, while
B(rho)=0 gives |rho|=2^(-h/p)<1, a contradiction.

For a cyclic phase 0<=s<p let c_i^(s)=c_(s+i)/c_s and
A_s=sum_(i<p)c_i^(s)z^i. These coefficients are positive
integers, at most 2^h, and

```text
A_s=c_s^(-1) z^(-s) A_0 mod B.                  (2)
```

Here z is invertible modulo B. This follows by removing the first
s terms of A_0/B and dividing by c_s z^s. In particular A_s
and B are coprime.

Define the renewal numerator C_s=B-(1-2z)A_s. The infinite
renewal series is

```text
S_s=1-(1-2z)A_s/B=C_s/B.
```

Its n-th coefficient for n>=1 is zero when the transition doubles
and is c_(n-1)^(s)=c_n^(s) when it holds. For s=0,

```text
C_0=2^h z^(h+1)(1+z+...+z^(ell-1)).             (3)
```

The polynomials C_s and B are coprime: a common root would be
a common root of A_s,B or would be 1/2, whereas B(1/2)
is 1-2^(-ell), nonzero. Equations (2)-(3) also give

```text
C_s=c_s^(-1) z^(-s) C_0 mod B.                  (4)
```

## 2. The unique small-degree renewal line

For rational U,V with deg U<=L and deg V<p, contact to order
M with S_s is equivalent to

```text
V C_s-U B=kappa z^M                             (5)
```

for a rational scalar kappa. The left side has degree at most
M: deg(V C_s)<=2p-1<M and deg(U B)<=L+p=M.
Contact forces the displayed form. Conversely it implies contact,
because B(0)=1. A nonzero row has kappa nonzero; otherwise
coprimality would force B to divide V, impossible for deg V<p.

For any kappa, inversion of C_s modulo B determines the unique
V of degree below p, and then U=(V C_s-kappa z^M)/B has
degree at most L. Thus the solution space is exactly one-dimensional,
and every nonzero row has deg U=L. In particular, if

```text
V_0=rem_B(z^M C_0^(-1)),
```

then the denominator at phase s is proportional to

```text
rem_B(z^s V_0),                                 (6)
```

by (4). All inversions and remainders in this section are over Q.

## 3. An explicit denominator and a weighted rotation

The construction needs no search for a phase. Put

```text
E=M-h-1,
F=floor((E+ell(p-1)+1)/p),
W=2^(hF) rem_B[z^E(1-z) sum_(i=0)^(p-1)z^(ell i)]. (7)
```

For a monomial z^a, its remainder is
2^(-h floor(a/p)) z^(a mod p). Therefore W is integral.
It is a nonzero scalar multiple of V_0: modulo B,

```text
(1-z^ell) sum_(i=0)^(p-1)z^(ell i)=1-2^(-h ell),
```

and (3) now identifies the inverse in (7). More explicitly,
W's j-th coefficient is the sum of

```text
(-1)^epsilon 2^[h(F-floor((E+ell i+epsilon)/p))]
```

over 0<=i<p, epsilon in {0,1}, with
E+ell i+epsilon=j mod p. This specifies every coefficient.

Choose the least index j maximizing |W_j|2^(-j), and put
s=-j mod p. Rotate W by (6), multiply by 2^h to clear
the possible wrap denominator, and orient its constant term positive.
Call the result V before joint content is removed.

This rotation satisfies

```text
|V_i|<=2^i V(0), 0<=i<p.                        (8)
```

For clarity, extend W's coefficients by W_(a+p)=2^h W_a.
If j>0, the rotated coefficient at i is proportional to W_(j+i).
Before the wrap, maximality gives
|W_(j+i)|<=2^i |W_j|. After the wrap it gives the same
bound with the extra factor 2^(h-p)<=1. For j=0 there is
no wrap among i=0,...,p-1. This proves (8), and also shows
that the selected constant term is nonzero.

Compute U by truncating V S_s below order M. Equation (5)
shows that its degree is L. Remove joint integer content from U,V;
this preserves (8) and gives their primitive integral generator.
Put P=V-U and Q=(1-2z)V. Then

```text
QH_M-P=U-VS_M=0 mod z^M, deg P=L, deg Q<=p.     (9)
```

The joint integer contents of U,V and P,Q are equal. Indeed the
coefficients of V are recovered integrally from those of Q by
V_0=Q_0 and V_i=Q_i+2V_(i-1), and U=V-P.

## 4. Cone and full-interval relative escape

From (8),

```text
a:=sum_(i>=1)|V_i|7^(-i)/V(0)
 <=sum_(i=1)^(p-1)(2/7)^i<2/5.
```

Multiplication by 1-2z gives

```text
sum_(i>=1)|Q_i|7^(-i)/Q(0)
 <=a+(2/7)(1+a)<4/5.                            (10)
```

The stronger coefficient bound (8) also gives, for 0<q<=1/4,

```text
V(q)>=V(0)[1-sum_(i=1)^(p-1)(2q)^i]
     >=2^(-(p-1))V(0),
Q(q)>=(1/2)V(q)>=2^(-p)V(0),
N(Q)<=2N(V)<=2p V(0).
```

Hence Q(q)/N(Q)>=1/(p 2^(p+1)). This exceeds
2^(1-M), since M>=2p and 2^(p-2)>p for p>=24.
Also (2q)^M/(1-2q)<=2^(1-M). This proves strict relative
escape on the entire stated q interval.

## 5. The conductor survives the rotation

For the primitive integral row (9), periodic contact gives

```text
Q A_s-P B=2^h P_L z^M.                          (11)
```

The degree calculation is the same as in (5). Moreover P_L
is nonzero, because deg U=L>deg V. Set

```text
K=2^(h ell)-1, H=(2^h-1)(2^ell-1), D_*=K/H.
```

The factors of H are coprime and divide K. Choose integers u,v
with hu+ell v=1, and work modulo the odd number K at
t=2^(-hu). Then t^ell=1, t^h=2^(-h), and B(t)=C(t)=0.
Multiplying (11) by c_s z^s J, then using (1)-(2), shows

```text
K divides P_L J(t),
```

since c_s, t and 2 are units modulo K. The elementary identity
gcd(2^a-1,2^b-1)=2^gcd(a,b)-1, with negative exponents
cleared by units, gives

```text
gcd(K,1-t)=2^h-1,
gcd(K,1-2t)=2^ell-1,
gcd(K,J(t))=H.
```

Indeed gcd(ell,u)=gcd(h,v)=1. Therefore D_* divides the
nonzero integer P_L. Since h ell>p and H<2^p-1,

```text
max|coeff(P,Q)|>=|P_L|>=D_*>2^(h ell-p).         (12)
```

This applies after joint content is removed, as already done.

There is no remaining polynomial cancellation. Equation (5) implies
that every common polynomial factor of U,V divides z^M; the
constant term of V is nonzero, so U,V are coprime. Thus any
common factor of P,Q must be 1-2z. If that factor divided P,
cancelling it would give an order-M pair of degrees at most L-1
and p-1. Its determinant against A_s,B has degree below M and
must vanish identically. Coprimality of A_s,B would then force
B to divide its denominator of degree below p, a contradiction.
So P,Q are coprime. In particular they have neither a common
monomial nor a common Dz-x factor. The price in (12) is final.

## 6. A cheap replacement and the actual window scales

On the same word, (A_s,B) has joint content one, polynomial gcd
one, degrees at most p<=L, and height exactly 2^h. Its contact
is infinite. For 0<q<=1/4,

```text
B(q)>=1-2^(-p)>1/2, N(B)=1+2^(-ell)<2.
```

Thus B(q)/N(B)>1/4>(2q)^M/(1-2q). This is the cheap
relative replacement. In renewal coordinates it uses (C_s,B),
whose denominator degree is p, one above the rejected cap p-1.
The resulting original pair has the common factor 1-2z;
removing it recovers (A_s,B) with unchanged contact. Its height,
including normalization into the integer window kernel if desired,
is exp(O(M)).

Finally p>=3M/8 and h ell>=p^2/4-4 give

```text
log_2 max|coeff(P,Q)|>9M^2/256-O(M).
```

At k=2^n, d=n+6, M=ceil(16k/d), one has d=O(log M)
and M/d tending to infinity. The last bound exceeds
(M/4)log_2(3^d)+cM for every fixed c at all sufficiently
late scales. The explicit phase choice applies at each of them.
Those shifted windows are disjoint for n>=11; assigning these
finite words there and filling the remaining choices arbitrarily
gives one infinite binary word on which this selector fails at
every sufficiently late window. This is a formal choice word,
not an assertion that a positive Collatz realizer exists.

The cheap replacement succeeds on those same windows. Consequently
the result rejects the stated first-row rule and its unpriced use
of the cone; it leaves the full affordable relative supplier open.
