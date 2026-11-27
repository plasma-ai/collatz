---
name: theory/g1_tower/L1460_interleaved_grouping_counterexamples/_proof
desc: |
  Coprime congruences enforce exact reset divisions and a primitive discount
  unavailable to any chronological restart split.
tags: []
sources: []
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1460_interleaved_grouping_counterexamples/_proof

***

This is an author-recorded proof of
[[theory/g1_tower/L1460_interleaved_grouping_counterexamples/_index|L1460]].
Use the primitive budget of
[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459]].

For theta>=1 write `a=3^theta`, `b=2^(theta+1)`,
`I=a^2+b^2`, `J=a+b` and `T=a^2+ab+b^2`. These three odd
integers are prime to 3 and pairwise coprime. For example reduction
modulo J makes I and T congruent to `2b^2` and `b^2`, respectively;
`gcd(I,T)=gcd(I,ab)=1`. All are coprime to `2b^3` and 3.
Thus the five congruences in the statement have a positive odd solution M.

Let `N=a^3 M+T`. The first congruence says `v2(N)=3v2(b)`.
Modulo b it gives `b | aM+1`, defining a positive integer m_1.
The identity

```
N = b(a^2 m_1+a+b)
```

next gives `b | a m_1+1`, defining m_2. Finally
`N=b^2(a m_2+1)=b^3 m_3` defines odd m_3. The relations
`a m_2+1=b m_3` and `a m_1+1=b m_2` then show that m_2 and
m_1 are odd as well. Hence all three resets are exact. At each anchor
`x+1=2^theta m`, the odd run has length exactly theta, since m is
odd, and its exit is `a m-1`. The next reset identity gives
`a m-1=2(2^theta m'-1)`, which has exact 2-valuation 1. This
also verifies the interpretation as actual shortcut orbits.

Modulo I one has `a^2=-b^2`, so
`a^2 M+b=b(1-bM)=0`. Put `u=(a^2 M+b)/I`. It is positive,
odd, and prime to 3: its numerator is odd and is congruent to b modulo 3.
Also `u<M`, since `b<b^2 M`. The interleaved sums are

```
(a^3 M+ab, a^2+b^2) = I(au,1).
```

Their gcd is I, giving primitive budget exponent u and height au.

For the three restart splits, the sums after removing their common
2-powers are

```
(a^3 M,T), (a^2 m_1,J), (a m_2,1).
```

They are primitive: `M=1 mod T` gives the first gcd 1; the
congruence `aM+1=b mod J` gives `m_1=1 mod J`, giving the
second gcd 1; the third is immediate. The original gcds are therefore
`1,b,b^2`. All M,m_1,m_2 are prime to 3, by their defining
congruences and resets. The budget exponents and heights in the
statement follow exactly.

For the first budget comparison, `MT>=M>u`. For the second,
`b m_1 J=(aM+1)J>a^2 M>u`. For the third,
`b^2m_2=a^2M+a+b>a^2M>u`.
The first height exceeds au because `a^3M>au`. For the second,

```
a m_1 > u,
a(aM+1)I-b(a^2M+b)
 = a^2M(I-b)+aI-b^2 > 0.
```

For the third, `m_2=(a^2M+a+b)/b^2>u` because `I>b^2`.
Thus all three normalized heights also exceed au. Both objective
terms improve strictly, so changing the nonnegative weight epsilon
does not restore restart optimality.

The construction does not retain M while theta grows. In fact

```
gcd(I,a^2M+b)=gcd(I,bM-1).
```

For fixed positive M, full divisibility by I would force
`I<=bM-1`. Since `I/b` tends to infinity with theta, that cannot
persist. The counterexamples decide the uniform finite-chain claim;
they do not decide the H1 problem for one fixed integer.
