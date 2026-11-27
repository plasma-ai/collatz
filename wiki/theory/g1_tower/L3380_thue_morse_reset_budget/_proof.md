---
name: theory/g1_tower/L3380_thue_morse_reset_budget/_proof
desc: |
  A concrete polynomial with residual -8z^11, its Mahler iterates,
  complete rational height accounting, and paired reset composition.
tags: []
sources: []
created: 2026-10-26T10:30:00Z
updated: 2026-10-26T10:30:00Z
---

# theory/g1_tower/L3380_thue_morse_reset_budget/_proof

***

All valuations are normalized by v2(2)=1, with v2(0)=infinity.
Set t_j=s_2(j) mod 2. Unique binary expansions give the formal identity

~~~text
F(z)=product_(j>=0)(1-z^(2^j))=sum_(j>=0)(-1)^t_j z^j,
F(z)=(1-z)F(z^2).
~~~

It converges at every 2-adic z with v2(z)>0.

## A fixed auxiliary polynomial

Use the integer polynomial

~~~text
P(z,w)=(z^3-3z-6)w^2
       +(12-8z-16z^2)w
       -6+11z+8z^2-16z^3.
~~~

Its coefficient norm is 87, its degrees in z and w are 3 and 2, and
direct multiplication of the first twelve coefficients of F gives

~~~text
P(z,F(z))=-8z^11+z^12 G(z),    G(z) in Z[[z]].
~~~

Consequently, whenever v2(z)>=7,

~~~text
v2(P(z,F(z)))=11v2(z)+3.                              (1)
~~~

The later terms have valuation at least 12v2(z), strictly greater
than the leading term's valuation. This proves nonvanishing at the
points used below. No assumption that a nonzero polynomial cannot
vanish at a particular integer is made.

## Uniform rational approximation

Fix d>=2 and write

~~~text
A=2d+3, a=2^A, b=3^(2d+1), z=a/b.
~~~

Here 0<a<b. Let r=u/v be reduced, v>0, and H=max(|u|,v).
If V=v2(F(z)-r)>=1 then u and v are odd. The remaining cases
already satisfy the claimed bound.

For h>=0 put

~~~text
D_h=product_(j<h)(b^(2^j)-a^(2^j)),
z_h=z^(2^h),
r_h=r b^(2^h-1)/D_h.
~~~

The empty product is one. Each D_h is positive and odd, and
D_h<=b^(2^h-1). Iterating the functional equation shows that
F(z_h)-r_h has the same valuation V as F(z)-r. Both r_h and F(z_h)
are 2-adic integers. Since P has integer coefficients, if

~~~text
V>11A 2^h+3,
~~~

then (1) forces P(z_h,r_h) to be nonzero with valuation 11A 2^h+3.
Use the common odd denominator b^(3*2^h)(v D_h)^2. Its numerator N_h
is a nonzero integer. Every term in that numerator is bounded in
absolute value by its coefficient times H^2 b^(5*2^h-2), since
a<b and D_h<=b^(2^h-1). Therefore

~~~text
2^(11A 2^h+3) <= |N_h| <= 87 H^2 b^(5*2^h-2),
(11A-5log2 b)2^h <= 2log2 H+log2(87)-2log2 b-3.
~~~

The exact inequality 3^5<2^8 gives log2 b<(8/5)A. Thus the
preceding condition on V implies

~~~text
3A 2^h < 2log2 H+7.                                  (2)
~~~

If V were infinite, (2) for arbitrarily large h would be impossible.
So F(z) is irrational and V is finite.

If V>=11A+4, choose h so that

~~~text
11A 2^h <= V-4 < 22A 2^h.
~~~

Equation (2) then gives

~~~text
V < (44/3)log2 H+166/3.
~~~

If V<11A+4, its integrality gives V<=11A+3. As A>=7 and H>=1,
both cases imply the claimed convenient bound

~~~text
v2(F(z_d)-r) <= 15log2 H(r)+12A.                     (3)
~~~

The argument is a direct construction. It requires no general
transcendence theorem, unspecified arithmetic constant, or asymptotic
estimate on a growing family of auxiliary polynomials.

## The two reset words

Put r=3^d/2^(d+1), s=3^(d+1)/2^(d+2), R=rs, and z=1/R.
Let U_n be the first 2^n Thue-Morse bits and V_n their complement.
They satisfy U_(n+1)=U_n V_n and V_(n+1)=V_n U_n.
The corresponding chronological maps have equal slope R^(2^(n-1))
for n>=1.

For n=1 their intercepts are R+s and R+r. If at level n the
intercepts have sum S_n and difference E_n and the common slope
is R_n, then composition gives

~~~text
S_(n+1)=(R_n+1)S_n,
E_(n+1)=(R_n-1)E_n.
~~~

Writing M=2^(n-1), telescoping the plus factors yields

~~~text
C=(2R+r+s)/(2(R-1)),
B=(s-r)/(2R)=2^d/3^(d+1),
P_(n-1)(z)=product_(j=0)^(n-2)(1-z^(2^j)),

Phi(Y)/R^M=Y+C(1-z^M)+sigma B P_(n-1)(z),             (4)
~~~

where sigma=1 for U_n and sigma=-1 for V_n. The empty product is
one. This is an identity of rational affine functions, before any
assumption on Y.

Set b=3^(2d+1), a=2^(2d+3), h=b-a, and
c=3^d(3^(d+1)+5*2^d). Then C=c/h is a 2-adic unit, and
0<C<=9. The fixed-point offsets of f_d and f_(d+1)
are 3^e/(3^e-2^(e+1)), in (1,9]; the offset of either composition
is a positive weighted mean of them, and C is the mean of the two
composition offsets. This proves the stated bound on C.

Suppose Y is rational and Phi(Y) is 2-adically integral. Define

~~~text
rho=-sigma(Y+C)/B.
~~~

Equation (4) gives

~~~text
sigma B(P_(n-1)(z)-rho)=z^M(Phi(Y)+C).
~~~

The right side has valuation at least AM. The omitted product tail
F(z)-P_(n-1)(z) has valuation exactly AM. Since v2(B)=d,

~~~text
v2(F(z)-rho)>=AM-d=K-d.                              (5)
~~~

If Y=u/v is reduced, its height is max(|u|,v). Before reduction,
rho has numerator -sigma*3^(d+1)(h u+c v) and denominator 2^d h v.
As h<b and c<=9h, both have absolute value at most
10*3^(3d+2)H(Y). Consequently

~~~text
log2 H(rho)<=log2 H(Y)+(3d+2)log2(3)+log2(10).
~~~

Combining (3) and (5), and using 3^5<2^8 and 10^3<2^10, gives

~~~text
K <= 15log2 H(Y)+(45log2(3)+25)d
     +30log2(3)+36+15log2(10)
  < 15log2 H(Y)+97d+134.
~~~

This charges the entire rational starting height. It assumes only
the endpoint integrality, so it applies in particular to an actual
integer block and to a rational backward extension of such a block.

## Controls and scope

For 3x-1 the exit maps have Y-1 in place of Y+1. Their intercepts
change sign. No exclusion of periodic words follows: the 3x-1
depth-2, gap-1 cycle is constant, whereas neither Thue-Morse word
is constant. The actual 3x+1 depth-1 cycle is outside d>=2, and the
5x+1 depth-2, gap-3 cycle is outside gap 1. These cycles survive.

The particular estimate (2) uses 3^5<2^8. Replacing 3 by 5 makes
11(2d+3)-5(2d+1)log2(5) negative for all sufficiently large d.
Thus this polynomial does not give the claimed uniform multiplier-5
bound. Other auxiliary polynomials could exclude those substitution
words without excluding a cycle; no universal sign distinction is claimed.

The original seed-seven affine root 9(s-7)/4096 remains zero at s=7.
Nonvanishing here is supplied by (1) and a strictly higher approximation
valuation, not by evaluating an arbitrary affine certificate at a
chosen seed. A fixed rational Y cannot be replaced by independently
chosen finite realizers when using the bound on an infinite word.
