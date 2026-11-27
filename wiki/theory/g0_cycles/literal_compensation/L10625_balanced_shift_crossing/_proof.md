---
name: theory/g0_cycles/literal_compensation/L10625_balanced_shift_crossing/_proof
desc: "Primitive odd phases, a product identity and a strict sign change prove the balanced-shift height bound."
tags: []
sources: []
created: 2026-10-29T07:07:11Z
updated: 2026-10-29T07:07:11Z
---

# theory/g0_cycles/literal_compensation/L10625_balanced_shift_crossing/_proof

***

Use the [statement's notation](_index.md). If $m_i=0$, equality
$2^{d_i}x_{i+l}=x_i$ between positive odd integers forces $d_i=0$
and $x_{i+l}=x_i$. Determinism then contradicts original primitive
period $K$ with $0<l<K$. Thus every $m_i$ is nonzero.

The balanced choice gives $\sum_i d_i=lA-Ka=0$. Consequently

$$
\prod_i\frac{2^{d_i}x_{i+l}}{x_i}=1.
$$

All ratios are positive and none is 1, so some are above 1 and
some below 1. The $m_i$ have both signs. Cyclically there is a
sign-changing row.

Since $d_{i+1}-d_i=e_{i+l}-e_i$, the two actual source equations give

$$
2^{e_i}m_{i+1}=M m_i+b(2^{d_i}-1). \tag{1}
$$

At a sign change the second term on the right must have the opposite
sign from $m_i$ and strictly larger absolute value than $M m_i$.
In particular $d_i\ne0$ and

$$
M|m_i|<|b|\,|2^{d_i}-1|.
$$

Multiply by $2^{\max(0,-d_i)}$. The right side becomes
$|b|(2^{|d_i|}-1)$. If $d_i>0$, the left gap before multiplication
is an even integer minus an odd integer. If $d_i<0$, the scaled gap
is an odd integer minus an even integer. Hence in both cases
$V_i$ is a positive odd integer, proving the stated inequality.

For $M=3,b=1$, $V_i\ge1$ gives $3<2^{|d_i|}-1$ and therefore
$|d_i|\ge3$. Ordinary integrality is essential to this last step:
a rational or merely 2-adic source supplies no positive integer
lower bound for $V_i$.

The local endpoint is exact: $3\cdot25+1=2^2\cdot19$ and
$3\cdot3+1=2\cdot5$. From height 3 the next height is
$3+1-2=2$, and the aligned differences are
$8\cdot3-25=-1$ and $4\cdot5-19=1$. All four phases are positive
odd integers, but this pair of edges is not a closed source.

The generalized inequality retains its multiplier and forcing.
It does not give cycle exclusion for $3x-1$ or $5x+1$; their known
cycles obey it where a balanced shift exists. The evidence also
checks those cycles directly without using coprime totals as a
substitute for the required source relation.
