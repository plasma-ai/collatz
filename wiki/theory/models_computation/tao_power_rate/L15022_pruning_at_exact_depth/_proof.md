---
name: theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth/_proof
desc: |
  An order-preserving recurrence handles the whole level.
  At a periodic root remove the level one period earlier and
  check the possible exits from short cycles.
tags: []
sources: []
created: 2026-12-24T17:27:52Z
updated: 2026-12-24T17:27:52Z
---

# theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth/_proof

***

For [[theory/models_computation/tao_power_rate/L15022_pruning_at_exact_depth/_index|L15022]]
put $D_k=2P_k-F_k$. Since a multiple of three has only the
even predecessor, the odd branch reaching one contributes
$-1$ to the difference. Thus $D_0=1$ and
$$
 D_{k+1}(z)=D_k(2z)+
 \begin{cases}
 D_k((2z-1)/3)& z=2,8\bmod9,\\
 -1& z=5\bmod9,\\
 0& z=1\bmod3.
 \end{cases}
$$
At depth $k$ use all invertible residues modulo $3^{k+1}$.
The recurrence uses only the preceding row: divide by three
before reducing the odd child modulo the preceding modulus.
For $k=0,\ldots,11$ the minima and their multiplicities are
$$
\begin{aligned}
 &1,0,0,0,0,0,1,1,1,1,3,4,\\
 &2,1,6,12,12,9,90,81,324,243,1215,4374 .
\end{aligned}
$$
The zeros give the listed classes, including every lift.
Since the recurrence preserves order, $D_6\ge D_0$ gives
$D_{k+6}\ge D_k$. This proves the entire first assertion.
The even child alone propagates a uniform additive difference,
so $D_{k+10}\ge D_k+2$.

A root with no return within $k$ steps has the same two
counts under either convention. At a root with least period
$a\le k$ the first-visit difference is $D_k-D_{k-a}$ at that
root: making an earlier visit is equivalent to reaching the
root at time $k-a$. For $a\ge10$, $D_a\ge2$ by the additive
bound, and comparison with $D_0$ makes this difference positive.

For $a<10$ run through all subsets
$0\le i_1<\cdots<i_s<a$. A fixed point must equal
$$
       \frac{\sum_{j=1}^s2^{i_j}3^{s-j}}{2^a-3^s}.
$$
Keeping integers prime to three and iterating gives just
$(-1),(1,2),(-5,-7,-10)$, of least periods one, two and three.
Following the cycle backwards
permits exits only at $-1,2,-7,-10$, by doubling. These exits
lead to sites prime to three, from which no inverse path can
return to the cycle. For $k\ge a$ count a path by the step $i$
when it leaves, necessarily $1\le i\le a$. An exit to $u$
contributes $D_{k-i}(u)\ge0$. At least one exit occurs within
two steps, so $k\ge8$ gives strict positivity. Through depth
five the only additional zeros $(k,z)$ are $(3,-1),(4,-1)$
and $(5,2)$, and the original zeros persist. In the order
$-1,1,2,-5,-7,-10$ the recurrence gives first-visit differences
$(1,0,1,4,0,2)$ at six and $(1,1,2,2,3,3)$ at seven.
