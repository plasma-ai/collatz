---
name: theory/g1_tower/L3603_cumulative_anchor_price_divergence/_proof
desc: A fixed positive fraction of elapsed time remains outside every fixed tail of pd runs, and each earlier run is charged at least once per remaining anchor.
tags: []
sources: []
created: 2026-10-26T22:35:29Z
updated: 2026-10-26T22:35:29Z
---

# theory/g1_tower/L3603_cumulative_anchor_price_divergence/_proof

***

Fix the original pd anchor c_0 once. Put alpha=log2(3) and
p=(alpha-1)/alpha. Since alpha<8/5, one has p<3/8.

Fix any integer k>=1, independently of j. For j>k, apply L1452 with
initial anchor c_0 and selected anchors c_(j-k+1),...,c_j, taking
epsilon=1/200. Its constant C_k depends on k, the fixed initial bank,
and the fixed initial depth, but not on j. Thus the last k selected
depths have sum H_(j,k) satisfying

```text
H_(j,k) <= (p+1/200)N_j+C_k < (19/50)N_j+C_k.
```

L1453 gives F_j>(2/5)N_j. Therefore the depths preceding those last
k runs have mass

```text
sum_(h=1..j-k)d_h = F_j-H_(j,k) > N_j/50-C_k.
```

For each h<i, the entire run at c_h lies in [e_0,c_i), so it
contributes d_h to a_i. Intervening odd letters only increase that
count. Sum over i to obtain

```text
sum_(i=1..j)a_i
 >= sum_(h=1..j-1)(j-h)d_h
 >= k*sum_(h=1..j-k)d_h
 > (k/50)N_j-k*C_k.
```

First let j tend to infinity with k fixed. The limit inferior of the
left side divided by N_j is at least k/50. Since k can be any fixed
integer, that ratio tends to positive infinity. This order of limits
uses no bound on C_k as k grows.

The complete selected runs are disjoint subsets of [e_0,e_j), so
F_j<=N_j. For any fixed kappa>0 and L_j>=0,

```text
(F_j-kappa*sum_(i=1..j)a_i-L_j)/N_j
 <= 1-kappa*(sum_(i=1..j)a_i)/N_j -> -infinity.
```

The fixed positive integer is essential: it keeps L1452's original
bank and hence each C_k fixed as j grows. Geometrically growing formal
H1 words can have a bounded ratio of cumulative prices to N_j; L1452
excludes their positive-integer realization. Varying finite realizers
do not contradict this argument.

The positive-toll premise is inherited through L1452. For multiplier
five the corresponding p exceeds two fifths, so the mass comparison
does not give a positive coefficient. No cyclic control satisfies H1,
and no conclusion here removes the admissible seed-seven root.
