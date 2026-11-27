---
name: theory/g2_divergence/L4292_short_relation_nonzero_evaluation/_refutation
title: "Refutation by a legal integer zero line"
desc: "An exact convergent positive integer orbit realizes the distinct-window zero-line witness, retaining all original-prefix precision and content."
tags: []
sources: []
created: 2026-10-26T10:10:39Z
updated: 2026-10-26T10:10:39Z
---

# Refutation by a legal integer zero line

Put p=243,q=128,R=115, m=6 and d=12. Take

~~~text
epsilon=111100000010110001,
v_0=389961010600340513669297705657816,
x_0=36v_0-5=14038596381612258492094717403681371.
~~~

The recurrence qv_(j+1)=pv_j-9+epsilon_j produces positive integers
through j=18. Bit zero denotes the depth pair 32 and bit one the pair 23.
Direct shortcut-map iteration verifies all 126 initial steps and these
depths. The complete orbit reaches 1 in 887 shortcut steps.

In increasing degree order take

~~~text
gamma=[-21884509439,-10950369203,-1940841847,12838803096,
        46344884148,8292690286,26805459550,9230180655,
       -39356694626,-23297673840,103093708,36239570644,
       -14015085231].
~~~

The thirteen length-six windows at starts 0,...,12 are distinct. Direct
integer dot products give, for all six columns,

~~~text
sum_i gamma_i epsilon_(j+i)=t=-35848908916,
H=sum_i|gamma_i|=251299856273,
2H=502599712546<128^6=4398046511104,
sum_i gamma_i 243^i 128^(12-i)=1.
~~~

In particular gamma(p/q) is nonzero: no source factor remains. All
hypotheses of the proposed implication hold.

Set C_0=0 and C_(i+1)=pC_i+q^i(epsilon_i-9). Then
q^i v_i=p^i v_0+C_i. Multiplying the proposed evaluated certificate by
q^12 gives A v_0+B, where

~~~text
A=R sum_i gamma_i p^i q^(12-i)=115,
B=R sum_i gamma_i C_i q^(12-i)+(t-9 sum_i gamma_i)q^12
 =-44845516219039159071969236150648840=-115v_0.
~~~

The proposed nonzero quantity is zero. The evidence retains and directly
checks these integers; no discovery algorithm is a premise.

## Primitive precision and the scope of the failure

Constant columns give q^(d+m)=2^126 divisibility after the entire original
prefix. The complete content of (A,B) is the odd integer 115. Removing it
leaves (1,-v_0) with the same precision 126. Its height v_0+1 is strictly
between 2^108 and 2^109, so its primitive surplus is strictly between
17 and 18, while its evaluation is zero.

After changing signs so the last coefficient is positive, let
c=|gamma_12| and theta=sum_(i<12)|gamma_i|(243/128)^(i-12). Then

~~~text
theta/c=
1141610226358424247664317862564336635392 /
594115696267966047205078208140851154431 >1.
~~~

Thus this fixture is outside the strict weighted-dominance condition. It
does not say every other relation on these windows has zero evaluation.
A theorem selecting another useful direction can survive. The finite,
convergent witness does not refute an asymptotic supplier conditioned on
one fixed divergent H2 orbit.
