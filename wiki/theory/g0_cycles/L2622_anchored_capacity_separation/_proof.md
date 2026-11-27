---
name: theory/g0_cycles/L2622_anchored_capacity_separation/_proof
desc: Exact anchored residue counts distinguish a retained rational unit cycle from all-pair dyadic and ternary spacing.
tags: []
sources: []
created: 2026-10-28T04:46:39Z
updated: 2026-10-28T04:46:39Z
---

# theory/g0_cycles/L2622_anchored_capacity_separation/_proof

***

For a nonzero rational $x$ with denominator prime to six, define its
$(2,3)$-free core as

$$
\operatorname{core}_{2,3}(x)
 =|x|/(2^{v_2(x)}3^{v_3(x)}).
$$

Consider the cyclic exponent word

```text
11112211111113111112121122221111215152412
```

It has $K=41$, $E=65$ and $D=2^{65}-3^{41}=420491770248316829$.
Unrolling $2^{e_i}y_{i+1}=3y_i+1$ gives
$y_0=C/D$, where

$$
C=\sum_{j=0}^{K-1}3^{K-1-j}2^{e_0+\cdots+e_{j-1}}.
$$

The exact driver reconstructs the entire cycle, checks its distinctness
and every row, and reduces its fractions. Its minimum and maximum are

$$
\frac{69251220064505965967}{D},\qquad
\frac{37326041885983944079297}{D}.
$$

All pair cores are at least $743267488705703647/D>1$. Thus it satisfies
every spacing inequality obtained by requiring a difference in a common
dyadic and ternary residue class to be at least the class modulus. These
inequalities imply width-only occupancy bounds but do not supply the
placement of a class relative to fixed endpoints.

For a future word $p$ of length $n$ and sum $s$, let $C_p$ be its
literal carry. An odd integer starting that word must satisfy

$$
x\equiv r_p=(2^s-C_p)3^{-n}\pmod {Q_p},\qquad Q_p=2^{s+1}.
$$

Indeed $3^n x+C_p=2^s x_n$, and $x_n$ is odd. The exact number of
integers in this class in $[A,B]$, for integer endpoints, is

$$
\left\lfloor\frac{B-r_p}{Q_p}\right\rfloor
-\left\lfloor\frac{A-1-r_p}{Q_p}\right\rfloor.
$$

Use $A=165=\lceil\min y\rceil$, $B=88767=\lfloor\max y\rfloor$.
The five-letter future at phase $34$ has sum $17$, residue $139637$
and modulus $262144$. Its count in $[165,88767]$ is zero, although the
word has an occurrence of that future. Hence the rational source is
excluded by this necessary anchored integer-occupancy condition.

This is an exact separation between two proposed integrality inputs.
The pair inequalities themselves are not false. Their claimed sufficiency
for all anchored capacities is false, as is any inference that these pair
inequalities classify the whole nonlinear threshold frame.

The evidence retains six explicit words with $(K,E)=(41,65),(94,149)$
or $(306,485)$, two at each pair. All satisfy the pair inequalities and
all are nonintegral positive unit cycles. Their first empty future
classes occur at depths $5,7,10,10,13,19$, respectively. The single
displayed word suffices for the proposition; the others are reusable
tests of a proposed repair.

Actual integer cycles for the multiplier, sign and offset controls obey
their own anchored counts. The offset-five and offset-59 clearings do
not obey the unit residue formula unchanged: their carries are multiplied
by their offsets. Normalization loses the integer-occupancy premise.
