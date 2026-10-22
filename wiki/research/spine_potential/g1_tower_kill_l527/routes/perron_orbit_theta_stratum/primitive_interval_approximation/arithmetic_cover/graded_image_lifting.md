---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/graded_image_lifting
title: Graded image lifting and primitive replacements
desc: |
  An affordable binary period has a linear degree delay for division
  of evaluated content. Relative gcd targets always have integer
  preimages, but their constant-span lifts can have a leading-order
  height cost even after saturation. Polynomial-factor extraction
  gives an affordable different pair on a repeated-root family.
tags: []
sources: []
created: 2026-10-21T04:42:25Z
updated: 2026-10-21T04:42:25Z
---

# Graded image lifting and primitive replacements

This author-recorded argument by Plasma AI advances the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/_index|arithmetic
cover]] by deciding between arithmetic division and a selective
polynomial replacement. An unconditional sublinear-degree lift of
divided evaluated content is false. A relative target associated
with two supplied rows has no membership obstruction, but a small
constant-span representative is not automatic. A polynomial-factor
replacement bypasses that height obstruction on the explicit family
below, through all of its evaluation roots.

The remaining theorem is still a cofinal affordable nonzero literal
form for every arbitrary-choice logarithmic-depth word. The examples
here have bounded positive models and already admit a separate exit.
They decide universal auxiliary assertions, not the still-uncovered
part of the arithmetic cover.

## 1. A linear delay in the actual integer image

Write q=x/D with gcd(x,D)=1. For an integer contact-M row r
of degree L and an integer tau dividing both coordinates of
E_L(r), the proposed arithmetic division seeks

```text
u(q)=r(q)/tau,       deg u<=L+s,       contact(u)>=M.
```

The finite degree-seven example in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/arithmetic_cover/image_index_and_root_descent|root-descent
account]] rules out s=0 there but admits s=1. A growing binary
family rules out a uniform s=o(M).

[[theory/g1_tower/L782_binary_graded_image_delay/_index|L782]]
uses bits repeating 1^t 0^t, t=4m and 5 not dividing m, with

```text
A=sum_(i<2t)2^min(i,t)z^i,       B=1-2^t z^(2t),
T=(1-z)(1-2z),
A0=z+(1-2z)(1+z^t),             B0=T(1+z^t).
```

The reduced series modulo five is A0/B0. Every actual integer
contact-K row of degree j with j+t+2<K therefore satisfies
`A0(q)Q(q)-B0(q)P(q)=0 modulo 5`. If q modulo five is 2 or
4, the values A(q),B(q) are divisible by five, whereas

```text
A0(q) B(q)/5-B0(q) A(q)/5
   = ((2^t-1)/5) q^(t+1) != 0 modulo 5.            (1)
```

Thus the divided pair has no integer lift at those degrees,
regardless of height. This uses a necessary condition on the
true image, never an assumed lift from a modular kernel.

Take L=floor(5M/8), t=3M/16+O(1) with the stated congruence
conditions, and r=z^(L-2t)(A,B). Its logarithmic coefficient
height is O(M). Even allowing contact to fall to M-e, a lift
of r(q)/5 must have

```text
s+e>=M-t-2-L=3M/16+O(1).                          (2)
```

An explicit lift exists at degree M; this is a delay, not
nonmembership in the full contact module. At least one of
every three actual plateau depths has the required q residue.
The periodic literal models also pass any finite same-depth
periodic past comparison. They have absolute real value below
two and are excluded by the separate signed-growth interface.

The post-mortem is therefore specific. Neither full evaluated
divisibility, extra degree o(M), nor an additional contact loss
o(M) supplies an unconditional arithmetic division. Adding an
arbitrary height allowance does not address the failure. A
restricted theorem must choose useful targets or use the
already available model exit for this family.

## 2. Relative content has exact membership

Suppose v,w are integer contact-M rows of degree at most L,
with nonzero collinear evaluated pairs. Homogenize both to
the same degree L and write

```text
E_L(v)=m a,       E_L(w)=n a,
a in Z^2 primitive,       g=gcd(|m|,|n|).
```

Bezout gives integers r,s with rm+sn=g. Consequently
`u=rv+sw` has the same degree cap and contact and satisfies
`E_L(u)=g a`. This relative-gcd target belongs to the actual
integer image. In particular, a prime obstruction to dividing
the absolute content of v need not obstruct division relative
to a supplied collinear partner.

Membership is not a height estimate. The elementary Bezout
bound charges a factor of order (|m|+|n|)/g. The accompanying
zero-evaluation row

```text
h=(n/g)v-(m/g)w
```

is divisible by R=Dz-x. The constant change from v,w to u,h
is unimodular up to sign, so replacing h by h/R divides the
determinant by R without adding a scalar factor. That useful
determinant identity still does not bound the new coefficients.

## 3. A saturated binary span with large relative lifts

The following family tests the height issue after constant
coefficient-span saturation, rather than defeating an operation
already supplied by L771. Let M=2p, choose integers

```text
1<=mu<s,       p>mu+1,       d>=6,
D=3^d,       x=2^(floor(d log_2 3)-2),       R=Dz-x,
```

and use the one-jump binary series whose first p coefficients
are one and next p coefficients are two. Two contact-M rows are

```text
a=(1+z+...+z^(p-1), 1-2z^p),
b=(1+z^p, 1-z),                 det(a,b)=2z^M.     (3)
```

Let C_s be the centered integer polynomial representative of
1/D^s at q, of degree s. It has height at most D/2+1, nonzero
leading coefficient c_s, and primitive integer content, since
`D^s C_s(q)=1`. Its constant coefficient is odd. Set

```text
F=1-z^s+R^mu z^(s-mu),       N=D^s-x^s,
v=F a+R^mu b,
w=(F+2C_s)a+R^mu(1+C_s)b.                         (4)
```

Both rows are integral contact-M rows of maximum degree
L=p+s+mu. Their determinant is

```text
det(v,w)=2 C_s R^mu(F-2) z^M,                     (5)
```

so its root multiplicity at q is exactly mu. At that point
v(q)=(N/D^s)a(q) and w(q)=((N+2)/D^s)a(q). Their relative-gcd
target, homogenized to degree L, is `D^mu E_p(a)`, or the rational
pair a(q)/D^s. Here N is prime to six, so the large division
relative to v is not only removal of a common leading 3-power.

Every constant integer combination rv+tw with that value
must satisfy

```text
rN+t(N+2)=1.
```

Writing h=r+t gives `2t=1-Nh`. Since N is odd, h is odd
and nonzero, and |t|>=(N-1)/2. The coefficient of z^L
in the numerator of rv+tw is exactly t D^mu c_s: no other
term reaches that degree. Hence every such lift obeys

```text
height(rv+tw) >= D^mu(D^s-x^s-1)/2.                (6)
```

The constant coefficient span of v,w is already saturated.
Put a'=2a+R^mu b, so w-v=C_s a'. For any odd prime l,

```text
det(v,a')=2 R^mu(F-2) z^M
```

is a nonzero polynomial modulo l. Here R is primitive and
F-2 has constant coefficient -1. Since C_s is primitive,
no nontrivial constant combination of v,w can vanish modulo
l. Modulo two, both rows have constant coefficient vector
(1,1), while their difference is `C_s z^mu b`, a nonzero
polynomial row. They are also independent as coefficient
vectors over F_2. Thus their coefficient matrix has rank
two modulo every prime; the gcd of its two-by-two minors
is one. Its integer span equals its saturation.

For example, put M=8n, p=4n, s=n-mu with 1<=mu<s and
mu=o(M). Then L=5M/8. The input coefficient logarithm is
O((mu+1)log D+log M)=o(Md), but the lower bound (6) has
logarithm `(M/8)log_2 D+O(1)`. Therefore a subleading
constant-span relative-lift bound is false, even after
saturation. This is not a claim that every leading-order
charge defeats the separate strict literal precision margin.

## 4. A different polynomial row pays all the roots

The true integer image is much better than the constant span
in this example. The row C_s a has the relative-gcd value
a(q)/D^s, degree p+s and height at most (s+1)(D+2). It is an
affordable preimage outside the saturated constant span.

It can be reached through a useful different operation. In
(4), compute the row difference and its common polynomial
factor:

```text
w-v=C_s a',       a'=2a+R^mu b.                    (7)
```

The coordinates of a' are coprime over Q[z]. Any common
factor divides `det(a',a)=-2R^mu z^M`; at q the row is
2a(q), not zero, and at zero its two coordinates are
2+(-x)^mu, not zero. Its integer coefficient content is
one: the numerator has leading coefficient D^mu and the
denominator has coefficient -4 at z^p. Thus the full gcd
in (7), including content, is C_s up to sign. Its nonzero
constant coefficient permits division without losing contact.

Having extracted a', a polynomial relation removes all the roots:

```text
2v-Fa'=R^mu b',       b'=(2-F)b.                   (8)
```

Both a' and b' have contact M, degree at most L and
coefficient logarithm O(mu log D+log M). Also

```text
det(a',b')=4(2-F)z^M,
det(a',b')(q)=4(1+q^s)q^M!=0.                     (9)
```

This pays the entire repeated-root branch. The multiplier F
has degree s, which exceeds the current degree gap s-mu.
It uses mu degrees still available under the original cap
L=p+s+mu. The numerator in (8) has degree at most L;
after its first division the remaining mu-1 divisions are
common-row-root divisions. The first relation costs at most
`max(1,(2+||F||_1)/(D-x))`, whose logarithm is
O(mu log D+log M)=o(Md). No large relative-gcd lift or
unpriced later correction is hidden in (8).

Polynomial-factor extraction has an affordable general bound
for a single supplied row, beyond this example. If a nonzero
integer row h has degree at most L, height C and a common
integer polynomial divisor J with J(0)!=0, then h/J retains
contact and has degree at most L. Each nonzero quotient
coordinate has height at most

```text
2^L sqrt(L+1) C.                                  (10)
```

Indeed the Mahler measure of an integer cofactor is at least
one. Multiplicativity of that measure bounds the measure of
the quotient by that of the original coordinate. Each
coefficient of a degree-r polynomial has absolute value at
most binomial(r,i) times its Mahler measure. Finally Jensen's
inequality on the unit circle and the coefficient L2 identity
bound the original measure by sqrt(L+1)C. These observations
give (10), also for an integer content divisor. Its logarithmic
price O(L+log L) is o(Md) on the ordinary windows.

A common monomial is different: removing z^e can lose e
units of contact, which must be charged or independently
restored. Repeated applications of (10) also need their total
price; the one-step bound is not a free saturation theorem
for an entire polynomial module.

## 5. Constant-combination factor extraction is not a uniform supplier

The replacement in (7) succeeds because its row difference has
a useful common factor. That property is not automatic, even
after constant-span saturation. Keep the binary rows a,b in
(3), and take integers 3<=r<=s-2. Put

```text
v=(1+z^s)a+R z^(s-r)b,       w=z^r a+R b.          (11)
```

The determinant is `2Rz^M`, the actual degrees are p+s and
p+r, and the height C is at most D+x+4. Taking p=4s gives
the ordinary cap L=p+s=5M/8. The constant coefficient span
is saturated: modulo any odd prime its polynomial determinant
is nonzero, and modulo two v has constant vector (1,1), while
w has constant vector zero and nonzero denominator
`z^r+z+z^2`. Thus the coefficient vectors are independent
modulo every prime.

For a primitive nonzero integer combination h=m v+n w,
any common polynomial factor of its coordinates divides
R z^M, by taking determinants with v and w. A common factor
with nonzero constant coefficient can therefore only be R.
For that factor to occur, evaluation requires

```text
m(D^s+x^s)+n x^r D^(s-r)=0.
```

The two coefficients are coprime: the first is prime to
both x and D. Hence |n|>=D^s+x^s. Any nonzero two-by-two
coefficient minor of v,w is an integer of absolute value
at least one; Cramer's rule on those coordinates gives
`|n|<=2C height(h)`. Since `height(Rh')<=(D+x)height(h')`,
even the primitive quotient obeys

```text
height(h/R) >= D^s/[2C(D+x)].                      (12)
```

Saturation ensures that a combination with coprime m,n
has primitive integer content, so division by an additional
integer cannot evade (12). The R-divisible combination has
nonzero constant coefficient. For every other combination,
only a monomial common factor can occur. Its order is at
most one: the constant coefficient is m-xn, and if that
vanishes then the denominator's z coefficient is n(D+x),
which is nonzero. Removing that monomial needs its own
contact accounting; it is not a factor with nonzero constant
coefficient as in (10).

For s=M/8, (12) has logarithm `(M/8)log_2 D-O(log D)`.
Thus a nonconstant factor extraction with J(0)!=0 from a
constant combination need not have a subleading height price.
This is again an auxiliary failure on a bounded-model word, not a failure
of the full cover or of every strict literal price.

A polynomial combination resolves this family:

```text
v-z^(s-r)w=a,       (w-z^r a)/R=b.
```

The first numerator stays under degree L and its coefficient
norm costs at most two. The second is a degree-compatible
relation followed by one R-division, and costs at most
`max(1,2/(D-x))=1`. These two operations recover the
independently evaluated rows (3), without the large constant
factor extraction. The lesson is to allow polynomial pair
reduction with actual cancellations and a total price; the
existence of a useful constant combination is not its supplier.

## 6. Descent may use vacant degree under its fixed cap

The algebra of L772 permits a useful extension, without a
change to that theorem's statement. Keep its coprime integers
0<x<D and nonzero determinant, and fix the initial degree
cap L throughout a descent. At a collinear pair v,w, choose
a nonzero evaluated coordinate f of v and the corresponding
coordinate g of w. An integer relation

```text
F(q)f(q)=b g(q),       b!=0,       deg F+deg v<=L   (13)
```

still makes `(b w-Fv)/R` an integer contact-M row of degree
at most L-1. Its determinant is b times the old determinant
divided by R. Thus the root multiplicity drops by exactly
one, even if the current degree sum increases. Common-row
root divisions are unchanged. Termination after the initial
mu divisions follows from root multiplicity alone. The
same coefficient norm argument gives the complete product
of charges `max(1,(|b|+||F||_1)/(D-x))`.

Relations that fit the actual degree gap remain available,
after ordering the rows by degree, so this extension does not
lose existence. It only permits spending vacant degree below
the fixed cap. All literal
height bounds continue to use L and the full product.
The arithmetic relation test also has an exact extension.
For actual degrees delta<=beta, put

```text
t=L-delta,       e=L-beta,
fh=D^delta f(q),       gh=D^beta g(q),
c_L=gcd(|fh|, |gh|D^e).
```

The admissible b are exactly the nonzero multiples of fh/c_L:
the required numerator of F(q) in denominator D^t is
`b gh D^e/fh`, which must be integral. The minimum one-norm
charge is between

```text
kappa_L=(|fh|+|gh|/D^(beta-delta))/c_L
```

and `kappa_L+(D/2)(t+sum_(j=1)^t q^j)`, by the same
centered representation and absolute-value lower bound as
L772. Vacant degree can therefore absorb powers of D in
the scale. It cannot remove an outside-{2,3} conductor by
this gcd change when D=3^d. A cheap first relation still
does not supply a cheap complete descent.

In (8), condition (13) holds because deg a'=p+mu and
deg F=s, although the narrower actual-gap condition does
not. The higher-order vanishing is supplied by the exact
polynomial identity (8), not inferred from a first derivative.

## 7. Supported choice and exact remaining supplier

Absolute evaluated-content division with uniform sublinear
slack is refuted by L782. Relative content is the appropriate
target when a useful collinear pair is already supplied:
membership is exact, but the constant-span height estimate
fails to be uniformly subleading by (6), even after the
available integer saturation. Equations (7)-(9) show that a
different polynomial row can overcome that failure at full
price, including repeated roots.

The resulting selective construction permits affordable polynomial
combinations, with actual cancellations, and removal of a common
polynomial factor with nonzero constant coefficient. Constant
combinations alone fail the factor-extraction test in (11)-(12).
The resulting pair still needs the full product price, allowing
vacant degree under the original cap. A single supplied
normalization is affordable by (10). Division can leave the
transported generated polynomial module, so L771's monotonicity
for integral polynomial combinations does not prohibit it.

The missing supplier is substantial. For every uncovered
binary, externally past-compatible profile, one must find
such a useful combination or a different pair, and prove
that the total normalization and root-descent cost fits its
literal window. Neither Bezout membership, the availability
of a gcd algorithm, nor the success of (4) supplies that
assertion. All of the binary examples here have a bounded
positive model; no new uncovered family is claimed to be
excluded. The full arithmetic cover and L527 remain open.
