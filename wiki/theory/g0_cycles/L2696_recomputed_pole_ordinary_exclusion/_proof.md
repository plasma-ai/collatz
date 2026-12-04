---
name: theory/g0_cycles/L2696_recomputed_pole_ordinary_exclusion/_proof
desc: "A recomputed expanding center, positivity from the actual ordinary seam, and a complete finite exclusion."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:40:49Z
---

# theory/g0_cycles/L2696_recomputed_pole_ordinary_exclusion/_proof

***

## Recomputed center


[[theory/g0_cycles/L2695_two_pole_reset_exclusion/_index|L2695’s interleaved-return language]] does not absorb E=B^5 C as a contracting macro:
its length and total are 72 and 114, and its slope exceeds one. This is an
exact failed coverage test, not a failure of the preceding exclusion.
Recompute the second center for E, retaining the same ordered seam.

Write

~~~
r_E=100565524670168865801808281883874465,
q_E=1759212110799863897718162557892257,
b_E=3^72/2^114, k_E=r_E/q_E,
E(Y)+k_E=b_E*(Y+k_E).
~~~

Use the original P,A,M,Z of L2694 and the B,C of L2695. The theorem excludes every positive integer seam for

~~~
v=P A^n M E^p W Z, n,p>=0,
L=len(W), s=sum(W), lambda=3^L/2^s, beta=rho(W)/2^s,
t=23+2n+72p+L, a=40+3n+114p+s, D=2^a-3^t,
5s>=9L, 0<=beta<=4, D>0.
~~~

Here W is arbitrary under these bounds, not restricted to a power of C.
Put A0=213629996032, B0=-1219657095, C0=14693280768 and
g=rho(v)-2^(a-3). [[theory/g0_cycles/L2694_contracting_tail_ordinary_closure/_index|L2694 supplies the arbitrary-tail affine identity]], now with tail E^p W:

```text
3^12*g+841921*D=2^(3n+22)*J,
J=A0*2^(114p+s)+B0*3^(72p+L)+C0*rho(E^p W).
```

The second identity is recomputed from r=r_E, q=q_E. Define u and K_j by removing only common powers of two and three from

```text
u*(K0,K1,K2,K3)
 =(3^23*q*A0, (q*B0+C0*r)*2^40, -3^23*C0*r, 3^23*q*C0).
u=132239526912,
K0=267551882017552641568968991483990668357499179,
K1=12268044873387704287766719247519476346613923840,
K2=-1051950908094976413940822424595913134012661395,
K3=18401980037961747214460246103722943438849171,
K=(K0*9^n+K1*8^n)*2^s+K2*9^n*3^L+K3*9^n*rho(W).
```

Elimination of 3^(23+2n+72p+L) by D gives

```text
D*[3^(23+2n)*q*(3^12*Y+841921)
   +2^(3n+22)*(q*B0+C0*r)]
 =2^(3n+22+114p)*u*K.                              (2)
```

Since gcd(D,6)=1, integer Y implies D|J and D|K. There is no division by q modulo D.

In this repair the uniform lower bound for the second coefficient polynomial
is false: K0+K2<0. It is unnecessary for a positive ordinary source.
In (2), q>0, q*B0+C0*r>0 and Y>0 make the entire left bracket positive.
Thus an admitted positive integer seam still forces K>0 and D|K.
Put delta=D/2^a and Lambda=a log 2-t log 3=-log(1-delta).
Direct comparison gives A0+4C0+B0+C0*k_E<2^41 and
K0+K1+4K3<2^154. Since lambda<=1 and beta<=4, these bounds give

~~~
0<delta<2*b_E^p/8^n,
0<delta<2^114*(9/8)^n/2^(114p).
~~~

For n=0,p=0 or 1, b_E<6/5 and lambda<=1 give
D/2^(114p+s)>2^39 and J/2^(114p+s)<2^41*b_E^p, hence 0<J/D<6.
But integer Y would make j=J/D an integer satisfying

```text
j = 841921*2^(-22) mod 3^12 = 169390 mod 531441.
```

This excludes both small cases. In every other case the two delta bounds
give delta<1/2, hence 0<Lambda<log 2 and Lambda<2delta.
Using 3^5<2^8 and 5s>=9L then yields

~~~
L<n+6p-11, t<3n+78p+12,
a<(24/5)n+(624/5)p+101/5 <151*max(n,p).
~~~

For p<=n, b_E^4<2 gives Lambda<4*2^(-11n/4). The published
Rhin bound excludes n>=72;
the exact base checks are

~~~
4^20*(151*72)^266<2^(55*72),
73^266<2^55*72^266.
~~~

When p>n, p>=2 and Lambda<2^(114-113p); Rhin excludes p>=3
using

~~~
(151*3)^133<2^(10*(113*3-114)),
4^133<2^1130*3^133.
~~~

The finite remainder has t<5763. The complete grid contained in [[theory/g0_cycles/L2695_two_pole_reset_exclusion/_index|L2695’s exact 33620-length remainder]] gives
delta>2^-16. This excludes p>n,p=2 and p<=n,n>=7. For
1<=n<=6,p<=n, the length bound and unique a=bit_length(3^t) leave
zero triples meeting the tail hypotheses. The positive-integer exclusion
is therefore complete. It is deliberately not stated for negative Y.

`util/recomputed_pole_checks.py` independently composes 100 actual paired words and reconstructs
eight positive full-U sources for E and E^2, each with ordinary S missing.
This tests and repairs the actual new pole. It does not supply a universal
bound on the number, order or type of poles in an arbitrary source.
The unrestricted link is to obtain an ordinary-S
sensitive reduction or a uniform, source-dependent multi-pole certificate.


All coefficient derivations, exact Rhin base/ratio inequalities, and finite-set emptiness run under the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence entry point]]. The source qualification is unchanged: [[../library/rhin_1987_pade_effective_measures/proposition|Rhin’s published all-height logarithmic inequality]] is used as published; its original proof is not reverified here.
