---
name: theory/g0_cycles/L2112_seed_macro_minimum_count/_proof
desc: "Exact boundary valuations give an integer minimum; a logarithmic product and adjacent Farey fractions give the count bound."
tags: []
sources: []
created: 2026-10-26T12:05:52Z
updated: 2026-10-26T12:05:52Z
---

# theory/g0_cycles/L2112_seed_macro_minimum_count/_proof

***

Put p=3^12, q=2^17, s=3^10, r=2^16, b=70025, d=r-s=6487, and
K=111031013. In the coordinate Z=dY-b the two maps are

$$A_Z(Z)=(pZ+C)/q,\qquad B_Z(Z)=sZ/r,\qquad C=288K.$$

The identity C=6487·607537+70025·(531441-131072)=31976931744
is exact. Here v_2(C)=5 and v_3(C)=2.

## Integrality at every boundary

A mixed word has composite map (PY+c)/Q, with c>0,
P=3^(12m+10n) and Q=2^(17m+16n). A positive fixed point implies
D=Q-P>0. At every cyclic boundary the corresponding fixed point has
denominator dividing the same odd integer D. Starting from an integer
fixed point, the next boundary also has denominator dividing a power of
two, by its single macro equation. It is therefore an integer. Induction
gives all boundary values, including those between an A and its B-run.

In the Z coordinate each cyclic numerator is positive: it is a sum of
positive multiples of C, one for each A. Thus Z>0 at every boundary.
This positivity uses the complete mixed word and D>0.

Write the cyclic word as AB^(l_0) AB^(l_1) ... AB^(l_(m-1)), allowing
l_i=0. Let Z_i denote the boundary immediately before the i-th A.
Integrality of the next boundary requires q to divide pZ_i+C. Since p
is odd, v_2(C)=5<17 forces v_2(Z_i)=5: a smaller or larger valuation
would make v_2(pZ_i+C)<17.

Immediately after any A the valuation at three is exactly two, because
v_3(pZ_i)>=12 while v_3(C)=2. Each following B adds ten to that
valuation. Consequently

$$v_3(Z_i)=2+10l_{i-1}.$$

It follows that W_i=Z_i/288 is a positive odd ordinary integer and
v_3(W_i)=10l_(i-1). No division of a rational coordinate is being
treated as ordinary integrality.

## The minimum and the slope interval

The complete return from W_i to W_(i+1) is

$$W_{i+1}=\frac{s^{l_i}(pW_i+K)}{q r^{l_i}}. \tag{1}$$

For l<=13 its slope is at least 3^142/2^225>1. The latter inequality
is an exact comparison of two integers. Its positive offset then makes
every such return strictly increase W. If W_i is a global minimum of
the finite closed list, its preceding return must therefore have
l_(i-1)>=14. The proved valuation gives

$$\min_i W_i\ge s^{14}=3^{140}. \tag{2}$$

Let alpha=log(p/q)>0 and beta=log(r/s)>0. Multiplying (1) around
the cycle and taking logarithms yields

$$
n\beta-m\alpha=\sum_{i=0}^{m-1}\log\left(1+\frac{K}{pW_i}\right).
$$

Every summand is positive and strictly smaller than K/(pW_i).
Using (2),

$$0<n\beta-m\alpha<\frac{mK}{3^{152}}. \tag{3}$$

The positive series for 2 atanh gives

$$\beta>\frac{2(r-s)}{r+s}=\frac{12974}{124585}>\frac1{10}.$$

Dividing (3) by m beta and putting theta=alpha/beta proves

$$\theta<\frac nm<\theta+\frac{10K}{3^{152}}. \tag{4}$$

This step does not use a lower bound for a linear form in logarithms.

## Exact Farey certificate

Define the following four positive integers:

```text
a = 279381282087961759783229684351813
b = 20802633308993831700033771569789
c = 432323362437464325445995008654466
d = 32190647535457518947384672429221
```

Here a,b,c,d are local Farey notation, distinct from the macro constants
above. Exact rational arithmetic certifies

$$bc-ad=1,\qquad \frac ab<\theta,\qquad
\theta+\frac{10K}{3^{152}}<\frac cd. \tag{5}$$

For completeness, the logarithms in this finite certificate have the
following rational enclosures. For z=1/3 and z=1/2, respectively, use

$$
L(z)=2\sum_{j=0}^{239}\frac{z^{2j+1}}{2j+1},\qquad
R(z)=\frac{2z^{481}}{481(1-z^2)}.
$$

Integration of the positive geometric series gives
L(z)<log((1+z)/(1-z))<L(z)+R(z). Denote these lower and upper
bounds for log 2 by L2,U2, and for log 3 by L3,U3. They give positive
denominators in

$$
\theta_- =\frac{12L3-17U2}{16U2-10L3},\qquad
\theta_+ =\frac{12U3-17L2}{16L2-10U3}.
$$

The certificate checks a/b<theta_- and
theta_++10K/3^152<c/d. This proves (5) without rounding.

If a reduced fraction h/k lies strictly between a/b and c/d with
bc-ad=1, the positive integers bh-ak and ck-dh satisfy

$$k=d(bh-ak)+b(ck-dh)\ge b+d.$$

Apply this to the reduced form of n/m using (4)--(5). Its denominator
is at most m, so

$$m\ge b+d=52993280844451350647418443999010.$$

All B-run lengths and all cyclic orders were retained in the proof.
Neither this lower bound nor the minimum estimate is an upper bound on
possible integer cycles. The forcing and multiplier constants are essential:
changing the literal forcing scales K and changes (3)--(5), while changing
the multiplier changes the valuation and slope identities.
