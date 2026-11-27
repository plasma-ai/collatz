---
name: theory/models_computation/L11228_exact_switch_content_source_price/_proof
title: "Proof of the exact switch-content price"
desc: "Exact boundary-run divisibility pays the full primitive tuple before applying a hypothetical uniform height estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T01:15:45Z
---

# Proof of the exact switch-content price

***

**Verification record.** Author-recorded, tier 0. The uniform height
inequality below is a hypothesis. No external arithmetic theorem is used
to establish that hypothesis.

Write p=243, q=128 and ell=log2(p/q). For a positive chain define
y_i=115t_i-9 and epsilon_i=9-d_i. Then

```text
q y_(i+1)=p y_i+(p-q)epsilon_i.
```

During a run of one letter epsilon, z=y+epsilon satisfies qz'=pz.
Thus a=y_0+epsilon_0 and b=y_B+epsilon_(B-1) obey
q^m0|a and p^ml|b. This uses positive ordinary integer endpoints, not
merely a two-adic word.

## The full primitive content

Telescoping the digit recurrence gives

```text
p^B a-q^B b=sum_switch (d_i-d_(i-1))q^i p^(B-i).
```

The first switch is at m0 and the last at B-ml. The gcd of the switch
monomials is exactly q^m0 p^ml: their two-valuations increase strictly
with i, their three-valuations decrease strictly, and each coefficient
has absolute value one. The preceding boundary divisibilities show that
this same integer divides both endpoint terms. There is no additional
prime or valuation available from the switch terms. Hence the full
integer gcd is exactly

```text
g=q^m0 p^ml.
```

Put U=a/q^m0 and V=b/p^ml, positive integers. The first primitive
endpoint is M0=p^(B-ml)U, and the second is q^(B-m0)V. Their difference
has absolute value |E|, where E is an alternating sum of switch terms.
The switch magnitudes decrease strictly in the real absolute value,
because q/p<1. The first primitive switch magnitude is
p^(B-m0-ml). Consequently

```text
0<|E|<=p^(B-m0-ml)<=M0/p,
q^(B-m0)V=M0+E.
```

The signs assigned to E depend only on which initial letter was used.
The strict nonzero assertion also follows from the unique least
two-valuation among its terms. Every individual switch term is smaller
than M0. Therefore

```text
M0<=M<=c M0,  V<=c M0/q^(B-m0),  c=1+1/p=244/243.
```

The switch terms have non-{2,3} part one. The endpoint non-{2,3} parts
are those of U and V, so their product P satisfies P<=UV. This retains
the complete nonunit endpoint V; it is not declared to be a unit.

## The conditional price

Suppose, for this chain and specified epsilon>0, kappa>=0 and C>=1,

```text
M<=C 2^(kappa r)P^(1+epsilon).
```

The preceding inequalities give

```text
M0<=C 2^(kappa r)(c U M0/q^(B-m0))^(1+epsilon).
```

Let A=log2 a, L=log2 M0 and delta=epsilon/(1+epsilon). Taking
logarithms and rearranging yields

```text
7(B-m0)<=log2 U+delta L
            +(kappa r+log2 C)/(1+epsilon)+log2 c.
```

Since 7m0+log2 U=A and
L=(B-ml)log2 p+log2 U<=B log2 p+A, it follows that

```text
(1+2epsilon)A >= (7-epsilon ell)B-kappa r
                  -log2 C-(1+epsilon)log2 c.
```

This proves the general conditional formula. The exponent 1+2epsilon
comes from the exact content and both endpoint prices.

## Explicit root credit

Assume the hypothesis in the statement with C=C(H(s)),
epsilon=1/100 and kappa=69/10. Set

```text
D(H)=log2(115)+(100log2 C(H)+101log2 c)/102.
```

Since a<=115s, the conditional price implies

```text
log2 s >= ((700-ell)B-690r)/102-D(H).
```

For 0<=r<=B the right-hand linear expression is at least
(2-ell)B-(21/20)r. Indeed the difference is decreasing in r, and at
r=B its coefficient of B is

```text
(1010ell-869)/1020=(5050log2(3)-7939)/1020>0.
```

The strict sign is the exact integer comparison 3^5050>2^7939.
No rounded logarithmic constant is used. If r=0, q^B|a gives
log2 s>=7B-log2(115), which implies the same bound because
D(H)>=log2(115). Length zero is immediate as well. Thus every history
satisfies

```text
(200-100ell)B-105r <= 100log2 s+100D(H).
```

Taking g(H)=100D(H)+12 is exactly the stated root credit. More generally,
as epsilon decreases to zero the sufficient worst-switch condition is
kappa<7+(21/20)-(2-ell)=121/20+ell. Strict inequality leaves room
for positive epsilon. This does not claim that threshold is necessary.

For completeness, the recurrence gives
t_B>=(p/q)^B(s-9/115)>=(106/115)(p/q)^B s. Since
115^25<8*106^25, one has 100log2(115/106)<12, and hence

```text
R_*(t_B)=bitlen(t_B^100)-200B+105r
        >100log2 s-(200-100ell)B+105r-12
        >=-g(H(s)).
```

[[theory/models_computation/L9907_integer_switch_clock/_index|The integer-clock theorem gives a drop of at least two on each forward edge]].
The inverse root and H(s) stay fixed on such an edge. Consequently the
assumed uniform estimate would exclude an infinite path of this partial
map. The proof has not supplied that estimate.

## Native controls and scope

The plus-three chart is x=36t-5. Digits d=9 and d=8 give the literal
words 1110110 and 1101110. Their legal residue classes t=19 and t=88,
respectively, modulo 128 preserve every prefix parity; equivalently,
u=t-1 has residues 18 and 87. Their endpoints again equal 36t'-5.
No new original is selected during a history.

For the 3x-1 control cycles through 5 and 17, the corresponding
constant-run expanding charts have zero homogeneous coordinate: their
fixed points are 5 and 17. Thus positive U and the positive endpoint
dominance used here fail. Their native tolls also differ from the
plus-three tolls. The complete 5x+1 control cycles through 13 and 17
have multiplier 125/128, so the expanding condition p>q fails. The
seven-letter quinary words instead have multiplier 3125/128 and tolls
1187 and 1087; they are not this primitive unit-switch tuple. These
controls do not violate the conditional estimate or imply it.

The conclusion would exclude only this particular native block language.
It supplies neither the other two block exclusions nor arbitrary-source
generation of a useful primitive affine form.
