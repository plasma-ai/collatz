---
name: theory/g0_cycles/L2695_two_pole_reset_exclusion/_proof
desc: "Two same-seam divisor identities, an ordered reset envelope, and a complete logarithmic remainder."
tags: []
sources:
- G. Rhin, Approximants de Padé et mesures effectives d'irrationalité (1987), Proposition, p. 160, display (7).
created: 2026-10-27T19:40:49Z
updated: 2026-10-27T19:40:49Z
---

# theory/g0_cycles/L2695_two_pole_reset_exclusion/_proof

***

## The second expanding return

Write B for the physical exponent word
(1,1,1,1,1,1,1,1,2,2,1,1,3,5). Its affine map is

```text
B(Y)=bY+r/2^22, b=3^14/2^22>1,
r=5106041, q=3^14-2^22=588665, k=r/q,
B(Y)+k=b(Y+k).
```

The paired realization and its full integer-U source are given in
[[theory/g0_cycles/L2697_integer_u_contracting_returns/_index|L2697's compatible expanding return]]. The exclusion below only needs the displayed physical map.

## Statement


Use the original P,A,M,Z in [[theory/g0_cycles/L2694_contracting_tail_ordinary_closure/_index|L2694’s arbitrary-tail seam identity]]. That identity is algebraic for every tail; the narrower envelope in L2694 is not assumed here. Let

~~~
v=P A^n M B^p W Z,          n,p>=0,
L=len(W), s=sum(W), lambda=3^L/2^s, beta=rho(W)/2^s,
t=23+2n+14p+L,             a=40+3n+22p+s,
D=2^a-3^t.
~~~

The empty W is allowed. Suppose W is positive and

~~~
0<lambda<=2,       0<=beta<=160,
beta>=k(lambda-1), 29s>=46L-24.                       (E)
~~~

If D>0, no integer Y satisfies v(Y)=8Y+1. In particular there is no
ordinary positive unit source in this paired language. The theorem retains
the actual order of W, not only its letter counts.

## Two necessary divisors from the same seam

Set

~~~
A0=213629996032, B0=-1219657095, C0=14693280768,
g=rho(v)-2^(a-3).
~~~

The first identity, retaining the initial expanding pole, is

~~~
3^12*g+841921*D=2^(3n+22)*J,
J=A0*2^(22p+s)+B0*3^(14p+L)+C0*rho(B^p W).           (1)
~~~

For integer Y=g/D, (1) implies D|J. In fact this first divisibility is
equivalent to integer Y, since gcd(3,D)=1.

For the second identity put

~~~
K0=268583465849810265,
K1=1853475047260291072,
K2=-160232976986997969,
K3=18472931454731985,
u=44079842304,
K=(K0*9^n+K1*8^n)*2^s+K2*9^n*3^L+K3*9^n*rho(W).
~~~

These constants obey

~~~
u*(K0,K1,K2,K3)
 =(3^23*q*A0, (q*B0+C0*r)*2^40, -3^23*C0*r, 3^23*q*C0).
~~~

Multiplying (1) by q*3^(23+2n) and substituting
3^(23+2n+14p+L)=2^(40+3n+22p+s)-D gives exactly

~~~
D*[3^(23+2n)*q*(3^12*Y+841921)
   +2^(3n+22)*(q*B0+C0*r)]
 =2^(3n+22+22p)*u*K.                                  (2)
~~~

All prime factors of u are two or three. Consequently integer Y also
implies D|K. No division by q modulo D is made, and no converse for K
alone is needed. This avoids a possible hidden cofactor assumption.

## Bounds that retain every reset

Because B^p(Y)=b^p(Y+k)-k,

~~~
J/2^(22p+s)=A0+C0*beta
            +lambda*((B0+C0*k)*b^p-C0*k).
~~~

The expression is positive: its last bracket is at least B0, and
A0+2B0>0. Its upper bound is

~~~
J/2^(22p+s)
 <=(A0+160C0+2B0+2C0*k)*b^p
 <3*2^40*b^p.                                         (3)
~~~

For the second divisor K2=-k*K3, so

~~~
K/(2^s*9^n)=K0+K1*(8/9)^n+K3*(beta-k*lambda).
~~~

The reset inequality in (E) gives a lower bound K0+K2>0. Dropping the
negative lambda term gives the upper bound K0+K1+160K3<2^63. Thus

~~~
0<K<2^(63+s)*9^n.                                     (4)
~~~

If integer closure holds, (1)-(4), with delta=D/2^a, imply simultaneously

~~~
0<delta<3*b^p/8^n,
0<delta<2^23*(9/8)^n/2^(22p).                          (5)
~~~

The two poles control opposite parameter directions. A bound from the
first pole alone does not control arbitrarily large p.

## The two small cases use the integer lattice

For n=0 and p=0 or 1, lambda<=2 and b<6/5 give

~~~
D/2^(22p+s)>2^39,
J/2^(22p+s)<4*2^40,
0<J/D<8.
~~~

But if Y is integral, (1) requires the positive integer j=J/D to satisfy

~~~
j = 841921*2^(-22) mod 3^12 =169390 mod 531441.
~~~

There is no such j between zero and eight. This uses the ordinary
integer seam, not a real affine bound or a changed-forcing analogue.

## Infinite tails and exact finite remainder

In every other case (5) gives delta<1/2. For 1<=n and p<=n, use
b<6/5<4/3. For p>n, the small exceptions have been removed, so p>=2
and the second bound in (5) is less than 2^(22-21p).
Hence Lambda=a log 2-t log 3 satisfies 0<Lambda<log 2 and Lambda<2delta.

The exact comparison 3^41<2^65 gives 41a<65t+41. Substituting a,t,
then using 29s>=46L-24, yields

~~~
41s-65L<7n+8p-104,
L<203n+232p-2032,
t<205n+246p-2009,
a<325n+390p-3184.                                    (6)
~~~

If p<=n, then a<715n. Also b^4<2, since 3^56<2^89, so
Lambda<6*2^(-11n/4). [[../library/rhin_1987_pade_effective_measures/proposition|Rhin’s published all-height logarithmic inequality]] gives Lambda>=a^-13.3, which contradicts
this for n>=80. The base and monotone tail use only

~~~
6^20*(715*80)^266 < 2^(55*80),
81^266 < 2^55*80^266.
~~~

If p>n, then a<715p and Lambda<2^(23-21p). Rhin excludes p>=10 by

~~~
(715*10)^133 < 2^(10*(21*10-23)),
11^133 < 2^210*10^133.
~~~

The remaining cases have t<33620 by (6). For each integer
1<=t<=33620, let a=bit_length(3^t), the unique integer giving
0<a log 2-t log 3<log 2. A complete exact grid verifies

~~~
((2^a-3^t)<<16)>2^a,
~~~

so delta>2^-16 throughout that grid. This already contradicts (5) when
p>n,p>=2, and when p<=n,n>=7. Only 1<=n<=6,0<=p<=n remain.
Equation (6), the tail total inequality and the same unique a leave
117 triples (n,p,L,s). In every one, exact comparison gives

~~~
D>=min(3*2^(40+s)*3^(14p), 2^(63+s)*9^n),
~~~

contradicting one of the strict bounds (3)-(4). No tail words are enumerated
in this finite proof; it covers every W satisfying (E).

## Arbitrarily many interleaved expanding runs

Let C=(1,3), acting as C(Y)=(9Y+5)/16. For j=0,1,2,3,4 the loop B^j C
is a contraction, has mean at least 46/29, and has positive fixed point
at most 76. The largest is j=4, with fixed point

~~~
18242696386993635315575681129 / 241631459895276264674893207
~~~

(approximately 75.498). Thus arbitrary concatenations of these five macros
preserve [0,76]. A terminal run B^r,0<=r<=4, then gives lambda<2 and
beta<160, because b^4*(76+k)-k<160. Each macro has 29s-46L>=0;
the terminal run has defect -6r>=-24.

Finally, in the shifted coordinate z=Y+k, B has zero additive term and C
has positive additive term (1-9/16)*(k+5/7). Composition therefore gives
beta+k*(1-lambda)>=0 in every order. This proves all of (E) for

~~~
W in {C, B C, B^2 C, B^3 C, B^4 C}^* {1,B,B^2,B^3,B^4}.
~~~

Consequently the theorem permits arbitrarily many separated expanding runs,
not merely the two grouped blocks. Arbitrary insertions among the five
macros of the 107 contracting returns described in L2694, or the length-32 return V in [[theory/g0_cycles/L2697_integer_u_contracting_returns/_index|L2697’s second counterexample]], also
preserve the macro interval, total inequality and positive reset cone.
The optional terminal B run remains last.

This is not commutation. The affine intercepts of C B and B C differ by
9671403/16777216, a noninteger. The two orders cannot both take the same
integer input to integer outputs. The envelope bounds the actual resets
without identifying the two words.

## Checks, forcing and exact limit

`util/return_envelope_checks.py` at the shared evidence owner verifies the constants, both infinite tail bases,
the complete logarithm grid and all 117 finite triples. It separately checks
256 actual tails and 2048 full affine identities; 1754 cases have D>0.
Twenty-seven demanding full sources are reconstructed independently,
including long interleavings. Each is positive, full-U, and has f_M=1 but
f_D>1.

At changed forcing f, the identities require D|f*J and D|f*K, not D|J and
D|K. The small-case residue equation also contains f. Thus these ordinary
forcing-f controls do not contradict the exclusion, and they cannot silently
stand in for a unit source. The native missing-U controls are still rejected
by their original f_M condition; none is claimed to belong to this return
language. The 3x-1 and 5x+1 primitive controls still lack the even-even
antecedent; no global sign or multiplier separation is inferred.

Coverage remains open. B^5 C itself expands, and arbitrary repetitions of
it leave this tail envelope. The chosen P,M,Z and the particular crossing
are also hypotheses. The result does not prove a bounded-run reduction for
an arbitrary ordinary source, a compatible half word, or a universal reset
compensation theorem. It repairs the actual interleaving operation at its
stated scope; it does not replace the B win by that scope.



The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|shared evidence entry point]] checks all finite obligations using explicit checks active under Python optimization. The use of the published Rhin bound has the same qualification as L2694: its statement is checked in the library, its original proof is not reverified here.
