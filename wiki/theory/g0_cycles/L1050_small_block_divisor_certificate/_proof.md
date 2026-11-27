---
name: theory/g0_cycles/L1050_small_block_divisor_certificate/_proof
desc: "Argument and exact scope for L1050."
tags: []
sources: []
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1050_small_block_divisor_certificate/_proof

***

For $w=(e_0,\ldots,e_{K-1})$, write
$E_j=\sum_{i<j}e_i$, $A=E_K$ and

$$
\rho(w)=\sum_{j<K}3^{K-1-j}2^{E_j},\qquad
\Delta=2^A-3^K.
$$

The rotation identity $2^{e_0}\rho(\sigma w)=3\rho(w)+\Delta$
and $\gcd(\Delta,6)=1$ show that $\Delta\mid\rho$ gives an odd
integer at every rotation. These integers follow the prescribed exponents
exactly, since the next numerator is odd. If $\Delta>0$, all are positive.

For blocks $(1^{k_i-1},\ell_i+1)$, let $x_i$ be the first odd value
of block $i$. Iterating the $k_i$ odd steps and using the final even step
gives

$$
x_i+1=2^{k_i}a_i,\qquad
3^{k_i}a_i-1=2^{\ell_i}x_{i+1},
$$

where $a_i$ is a positive odd integer. Put
$A_i=\sum_{j\le i}(k_j+\ell_j)$ and $K_i=\sum_{j\le i}k_j$,
with $A_0=K_0=0$. Summing each block and telescoping gives

$$
\rho+\Delta=\sum_{i=1}^m
  2^{A_i-\ell_i}3^{K-K_i}(2^{\ell_i}-1).
$$

After division by $2^{k_1}$, the left side is $\Delta a_1$.
The identity also holds for rational candidates, for which $a_1$ need
not be integral or at least one.

Set $\varepsilon=\Delta/2^A$ and $\delta=\log_2 3$. [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's effective two-logarithm measure]] gives
$\Lambda=A\log2-K\log3>\log2/(360K^{133/10})$.
Using $1-e^{-\Lambda}>\Lambda/2$ for $0<\Lambda<1$, and treating
$\Lambda\ge1$ directly, yields

$$
\varepsilon>\frac1{1080K^{133/10}}. \tag{1}
$$

Here $\log2>2/3$ weakens the constant rationally.

For one block, $\Delta a=2^\ell-1$ and $a\ge1$ imply
$\varepsilon<2^{-K}$. Thus $2^{10K}<1080^{10}K^{133}$.
The exact inequalities

$$
2^{1000}>1080^{10}100^{133},\qquad
2^{10}100^{133}>101^{133}
$$

and the increasing ratio thereafter prove $K<100$.

For two blocks put $u_i=3^{k_i}/2^{k_i+\ell_i}$. The two rotated
identities give $\varepsilon<2^{-k_0}(1+u_1)$ and
$\varepsilon<2^{-k_1}(1+u_0)$, with $u_0u_1<1$.
Choose $u_1<1$; since $1+u_0<2(3/2)^{k_0}$,

$$
\varepsilon<2\min(2^{-k_0},2^{-K+\delta k_0})
 \le 2^{1-K/(1+\delta)}<2^{1-5K/13}.
$$

The middle bound separates at $k_0=K/(1+\delta)$, and the last uses
$\delta<8/5$. Combining with (1) requires
$2^{50K}<2160^{130}K^{1729}$. The exact inequalities

$$
2^{16000}>2160^{130}320^{1729},\qquad
2^{50}320^{1729}>321^{1729}
$$

and the increasing ratio give $K<320$.

It remains to check finitely many words. The block equations imply

$$
\frac{2^A}{3^K}=
\prod_i\left(1+\frac{2^{\ell_i}-1}{3^{k_i}a_i}\right)<2^m,
$$

since each fraction is less than $1/x_{i+1}\le1$.
For $b=\operatorname{bitlength}(3^K)$, only $b\le A\le b+m-1$
are possible. Before splitting $K$ and $A-K$, apply the necessary filters

$$
m=1:\quad \Delta 2^K<2^A;\qquad
m=2:\quad \Delta^{13}2^{5K}<2^{13(A+1)}.
$$

The one-block filter leaves $(K,A)=(1,2)$. The two-block filter leaves
$(2,4),(2,5),(3,5),(3,6),(4,7),(4,8),(5,8),(5,9),(6,10),(8,13),(10,16)$.
There are exactly 132 positive two-block splits in those cells. The
evidence checks every split by integer arithmetic. Full divisibility holds
only for $(k,\ell)=(1,1)$ and its twofold repetition, both with $x=1$.
These are the trivial shortcut cycle $1,2$, possibly repeated.

The sign and multiplier controls are not subject to the hypotheses:
the 3x−1 and negative 3x+1 examples have $\Delta<0$; the 5x+1 examples
use a different numerator and block coordinate $(3x+1)/2^k$.
