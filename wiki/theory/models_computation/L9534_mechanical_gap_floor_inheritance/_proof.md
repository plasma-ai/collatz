---
name: theory/models_computation/L9534_mechanical_gap_floor_inheritance/_proof
desc: "Author-recorded proof of L9534, including its hypotheses, exact scope and limitations."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9534_mechanical_gap_floor_inheritance/_proof

***

**Verification record.** Author-recorded proof, tier 0; no independent examination or formal verification.

## Proof

For a critical word choose normalized phases $t_i$ with
$t_i=t_0 3^i/2^{s_i}$, where $s_i=i+\#B$ in the first $i$ letters.
The mechanical coding gives either $1\le t_i<2$ for all $i$ or
$1<t_i\le2$ for all $i$, according to the boundary convention.
At $A$ the product $d_it_i$ is unchanged. At $B$ write
$3d_i=4d_{i-1}+\delta_i$, $\delta_i\in\{-1,0,1\}$; its increment is
$\delta_i t_{i-1}/4$. Consequently

$$d_j<2d_0+j/2.$$

For the closed upper convention the possible equality in the error bound
is harmless: the initial ratio $t_0/t_j$ is strictly less than two, and
the estimate remains strict. Every survivor of $v$ supplies at position
$j$ a survivor of $w$, proving the first inequality. Every word of length
$N+k-1$ contains $w$ at some $0\le j<N$, proving the second.

The minimum is well-defined: $3^{|w|}$ survives every gap word. The function
$\phi$ is nondecreasing, because a survivor also survives each prefix.
For comparison, the native single-input maps are
$A_+(x)=(2x-1)/3$ on $x\equiv2\pmod3$ and
$B_+(x)=\lfloor4x/3\rfloor$ on $3\nmid x$; the minus maps are
$A_-(x)=(2x+1)/3$ on $x\equiv1\pmod3$ and
$B_-(x)=\lceil4x/3\rceil$ on $3\nmid x$. The normalized corrections
are nonpositive for the plus maps, giving $x_j<2x_0$. For the minus maps
each normalized correction is at most one, giving $x_j<2x_0+j$.
These are separate floor problems. A varying CRT lift cannot equate a
gap floor with a single-input floor at one prescribed endpoint.
