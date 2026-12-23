---
name: theory/models_computation/tao_power_rate/L14009_variable_inversion_density/interval
title: "A seven-mark comparison on the first 31 positions"
desc: |
  A sumset with a small fraction of holes controls the entropy
  cost of the first window for either output digit.
tags: []
sources: []
created: 2026-12-22T16:10:05Z
updated: 2026-12-22T16:11:01Z
---

# A seven-mark comparison on the first 31 positions

[[theory/models_computation/tao_power_rate/L14009_variable_inversion_density/_index|..]]

***

Take $M=3^7$, $t=31$, $l\ge8$ and any input law $i+3Z$ on
digit $i=1,2$ with $Z$ modulo $3^{l-1}$. Fix the output digit
$y=1,2$. Let $\delta=\log(3^{l-1})-H(Z)$ and $\delta_7=\log M-H(Z\bmod M)$.
Let $L$ be the maximum drop in free-coordinate deficit using
a legal randomized word of length 31 with seven marks ending
at $y+3V$. For an independent uniform $J$ on $[0,2^{26})$ put
$Y=2^{31}Z-J\bmod3^{l-1}$. The [first window](continuation.md)
uses
$$
 P_{26}(2^5Z)=H(Y)-H(Z)\le3L+.000060-\delta_7.
$$

## Legal shifts

Write $Z=v+MX$ with $0\le v<M$. On each slice $v$ take all words
of length $t$ with seven marks whose numerator
$$
 N=\sum_{j=1}^7 3^{7-j}2^{b_j},\qquad 0\le b_1<\cdots<b_7<31
$$
is at most $5\cdot2^{31}$ and satisfies
$$
 N\equiv 2^t(i+3v)-My\pmod{3M}.
$$
The congruence
gives legality by the [inverse word identity](masks.md).
Indeed it gives integrality at each mark by reduction to the prefix
precision. Every intermediate value is a unit by legality of its
next mark or by the prescribed final digit.

The free output coordinate is $V=2^tX+b$ modulo $3^{l-8}$ with
$$
 b=\big(2^t(i+3v)-My-N\big)/(3M).
$$
Write $T_v$ for the set of these integer shifts. Let $S_v\subset T_v$
use only $N\le B$, with $B=6\cdot2^{23}$ for $i=1$ and
$12\cdot2^{23}$ for $i=2$. All lists are nonempty. Put
$Q=1+\lceil(2^{26}+\lceil B/3\rceil)/M\rceil$.
The [sumset check](evidence/util/interval.cpp) uses $Q=38358,46030$
respectively.

## Entropy of the correction

Write $\mathcal C_D(W)$ for the maximal increase of entropy in any
coupling $W\to W'$ with $W'-W\in D$. Shifts can depend on the input
and use fresh randomness. The capacity is unchanged by translation
of the set $D$, increases weakly under enlarging $D$ and satisfies
[capacity subadditivity](near.md).
Use the distribution $X_v$ of $2^t X$ conditional on the slice.

Take $L$ to be the largest achievable drop using the $T_v$.
Conditional entropy maximization and then forgetting the slice gives
$$
 L\ge\delta_7+\mathbb E_v\mathcal C_{T_v}(X_v).
$$
This follows from $H(Z)=H(v)+\mathbb E_v H(X_v)$.
Separately, choose a transport maximizing the $S_v$ capacity
on each slice, with output $U$ and conditional output $U_v$.
For any interval $C$ of at most $Q$ integers,
$$
 \mathcal C_C(U_v)\le
 \mathcal C_{S_v+C}(X_v)-\mathcal C_{S_v}(X_v)
$$
by composing the transports.

Here is the capacity bound used for these cases. Suppose $D,F$
are nonempty shift sets and an auxiliary random translation $A$
satisfies $\Pr(d+A\in F)\ge p>0$ for each $d\in D$. Then
$$
 \mathcal C_D(X)\le\mathcal C_F(X)+\log_2(1/p).
$$
Indeed take an optimal $D$-transport $X\to Y$ and sample a translation
$A'$ from the law of $A$ conditioned on $Y-X+A\in F$ for the realized
pair. At each pair the conditional divergence from the law of $A$
is at most $\log_2(1/p)$. The relative entropy chain rule gives
$I(Y;A')\le I(X,Y;A')\le\log_2(1/p)$. Now $Y+A'$ is an admissible
$F$-output and its entropy is at least $H(Y+A'\mid A')=H(Y\mid A')$.
This proves the capacity comparison.

Apply this to $D=S_v+C$, $F=S_v+T_v+T_v$. Let
$w=Q+\max S_v-\min S_v$, so $D$ lies in a length-$w$ interval.
If an interval of $n\ge w$ consecutive integers has only $a$
entries missing from $F$, choose uniformly among the $n-w+1$
translations placing the length-$w$ interval inside it. Each
point misses with probability at most $a/(n-w+1)$. Use
$p_v=1-a/(n-w+1)$ for any such estimate with positive $p_v$.
These translation bounds survive reduction modulo the output order.

Subadditivity bounds the capacity of $S_v+T_v+T_v$ by that of
$S_v$ plus twice that of $T_v$. After subtraction and averaging,
$$
 \mathcal C_C(U)\le2(L-\delta_7)+\mathbb E_v\log(1/p_v).
$$
Indeed applying a kernel given $U$ cannot increase mutual information
with $v$, so its unconditional gain is at most the average conditional
gain. Compare the slice law with the uniform law to get
$$
 \mathbb E_v\log(1/p_v)\le\delta_7+\log\left(\frac1M\sum_v1/p_v\right).
$$
As $v$ varies, the numerator residues run once over the $M$ classes
congruent to $3-i$ modulo three. The check gives a mean of
$1/p_v-1$ at most $40\cdot10^{-6}$ for digit one and
$2\cdot10^{-6}$ for digit two. The logarithm is below $.000060$.

For the restricted transport,
$$
 Y=MU+(N+My-2^ti)/3-J=M(U+D)+R,\qquad 0\le R<M .
$$
The correction $D$ lies in a common interval $C$ of at most $Q$
integers by $0\le N\le B$. Thus
$$
 H(Y)\le\log M+H(U)+\mathcal C_C(U)
 \le H(Z)+3L-\delta_7+.000060,
$$
since the restricted transport is admissible in defining $L$.
