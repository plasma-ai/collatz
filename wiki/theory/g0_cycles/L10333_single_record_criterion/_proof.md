---
name: theory/g0_cycles/L10333_single_record_criterion/_proof
desc: "A best upper logarithmic gap forces exactly one homogeneous record for every exponent word with those counts."
tags: []
sources: []
created: 2026-10-29T18:27:36Z
updated: 2026-10-29T18:27:36Z
---

# theory/g0_cycles/L10333_single_record_criterion/_proof

***

Let $g_i=3/2^{e_i}$ and $L_j=\log(g_0\cdots g_{j-1})$ for
$0\le j<K$, with $L_0=0$. The full sum is $\log\rho<0$.
Choose a phase at which $L_j$ is minimal. Any nonwrapped proper prefix
from that phase has log gain nonnegative, hence above $\log\rho$.
A wrapped prefix has log gain $L_s-L_r+\log\rho$, strictly above
$\log\rho$ because distinct proper prefix gains cannot be equal:
$3^h$ is not a power of two for $h>0$. Thus a record exists.
For $K=1$ it is unique trivially.

Rotate a record to phase zero. If a second record occurs at phase
$s\in\{1,\ldots,K-1\}$, its prefix gain $v=3^s/2^A$ satisfies
$v>\rho$. Its wrapped gain back to phase zero is $\rho/v$; the
record property there gives $\rho/v>\rho$, so $v<1$.
Therefore

$$
0<A-\alpha s<E-\alpha K=\delta.
$$

Since $A$ is an integer, $A-\alpha s\ge\lceil\alpha s\rceil-\alpha s$,
contradicting the hypothesis. The record is unique.

All comparisons in the finite evidence use powers of integers, for
example $2^E3^j\le2^{\lceil\alpha j\rceil}3^K$ instead of
numerical logarithms. The qualifying nearest-upper pairs through
$K=1000$ are

$$
(1,2),(3,5),(5,8),(17,27),(29,46),(41,65),
$$
$$
(94,149),(147,233),(200,317),(253,401),(306,485),(971,1539).
$$

The checker also tests every positive composition in the cells
$(3,5)$ and $(5,8)$, six and 35 words respectively.
The two offset-five 17-cycles have $\rho=129140163/134217728$ and
also satisfy $\rho^6>3/(2K+3)$. They therefore retain both singleton
records and that numerical near-balance relaxation. An offset-five
cycle is not a counterexample to a theorem restricted to literal unit
ordinary cycles.
