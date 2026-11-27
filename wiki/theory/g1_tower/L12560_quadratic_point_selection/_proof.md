---
name: theory/g1_tower/L12560_quadratic_point_selection/_proof
desc: |
  Nonsquare discriminants select rational-source escape; finite-field planes and a conditional adaptive-prime estimate retain all coefficient costs.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:50:29Z
---

# theory/g1_tower/L12560_quadratic_point_selection/_proof

***

## Rational root guard

Here m>=2, rho=2/3, and normal means an integral
A=P0+P1 X+P2 X^2 with deg P0<=m-1, deg P1,P2<=m-2 and
A(z,F)=O(z^(2m-2)) for one fixed integer formal series F. Its full weighted
norm is sum_(j,a)|P_(j,a)|rho^a. Put
Phi_m(A)=3^(m-1)(P0(rho),P1(rho),P2(rho)).

All coordinates of Phi_m are integers by the native degree caps.
If a-bC+cC^2=0, then b^2-4ac=(b-2cC)^2. A rational number whose
square is an integer is an integer: in lowest terms its denominator
must divide its numerator. Hence the discriminant is an integer
square, and cannot be a nonsquare modulo an odd prime.

One may first divide (a,b,c) by its complete integer gcd and record
that factor. This does not divide the polynomial's coefficients or
its norm. The guard is sufficient only; an escaping quadratic may
have a square discriminant. Nor does the guard exclude irrational
2-adic roots; formal-source escape requires its separate jet check.

## Two-dimensional images

Put delta=t^2-su. If s!=0, eliminate a. The restricted discriminant
is b^2+4(t/s)bc+4(u/s)c^2, with matrix determinant -4delta/s^2.
If delta=0 it is (b+2(t/s)c)^2, and all quadratics share the
root x=t/s because (s,t,u)=s(1,x,x^2). If s=0 and delta=0,
then t=0 and c=0; the common projective root is infinity and the
discriminant is b^2. If s=0,t!=0, elimination of b instead leaves
a nondegenerate form in a,c.

Thus delta!=0 is exactly the nondegenerate case. Diagonalize over F_p.
A nonsquare diagonal coefficient already represents a nonsquare.
If both coefficients are squares, rescale to x^2+y^2. The set of
squares including zero has (p+1)/2 elements. For every h its
intersection with h minus that set is nonempty, so x^2+y^2 represents
every h, including a nonsquare. This proves both directions.
A three-dimensional image also contains a nonsquare discriminant,
by prescribing a,c and b=0. A one-dimensional image is checked separately.

Choose at most three of the already priced integral forms spanning
the desired image and lift the selecting coefficients to integers
of absolute value at most (p-1)/2. Their combination remains normal
at the SAME order and the triangle inequality pays 3(p-1)B/2.
There is no rational lifting denominator.

## Elementary prime bound

The cross product of the two integer images has coordinates bounded
by 2H^2. Dividing it by its gcd gives (s,t,u), so |delta|<=8H^4 and
|D|<=96H^6. If p does not divide D, p>=5, independence survives
modulo p, and the reduced normal has delta!=0. The preceding
construction uses the two original priced forms and costs at most
(p-1)B.

Put L=ceil(log2|D|), n=(2L+4)^2. Legendre's formula expresses
v_p(binomial(n,k)) as a sum of at most floor(log_p n) terms, each
zero or one. Every binomial(n,k) therefore divides lcm(1,...,n).
Their largest member is at least 2^n/(n+1). With P(n) the product
of primes at most n,

    2^n/(n+1) <= lcm(1,...,n) <= P(n)^(log2 n).

Since |D|>=6, L>=3. The bounds n-log2(n+1)>=n/2 and
log2 n<=2L+4 give log2 P(n)>=L+2>log2|D|. Not every prime
at most n divides D. This proves the bound without a prime-distribution
input. When B=2^O(m), log|D|=O(m), giving the polynomial price.

**Remaining input.** The pair is assumed already priced. A single
homogeneous minimum or an unpriced image rank does not supply it.
Such a non-tangent pair cannot share any rational root, so one
member already escapes each fixed rational C. The adaptive lemma
constructs a character; it is not a hidden solution of the selection gap.
