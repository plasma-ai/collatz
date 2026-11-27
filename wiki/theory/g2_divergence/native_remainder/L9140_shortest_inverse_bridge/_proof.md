---
name: theory/g2_divergence/native_remainder/L9140_shortest_inverse_bridge/_proof
title: Proof of shortest-bridge termination and the original-price bound
desc: Strict ternary valuations certify eight complete inverse paths, and a homogeneous growth bound rules out late payment by this selector.
tags: []
sources: []
created: 2026-10-28T06:43:00Z
updated: 2026-10-28T06:43:00Z
---

# Proof of shortest-bridge termination and the original-price bound

Inverse ones send $z$ to $2z/3$ only when $3\mid z$; inverse zeros send
$z$ to $2z-1$. These are literal positive ordinary predecessors. At a
state congruent to 1 modulo 3 every subsequent inverse zero preserves
that residue, so no further inverse one is available on this branch.

Express $W_N=Av+B$ by composing the last three canonical source digits,
starting with $v=v_{N-3}$. The initial coefficient has $v_3(A)=15$.
The complete terminal forward words are:

| Last three symbols | Forward word from the terminal leaf |
| --- | --- |
| 000 | 1111101111 |
| 001 | 11111011110111110 |
| 010 | 101111 |
| 011 | 111101111110 |
| 100 | 1111101111 |
| 101 | 1011110111110 |
| 110 | 101111 |
| 111 | 1111101111110 |

For completeness, each path is certified without sampling $v$ as follows.
At every step $v_3(B)<v_3(A)$, so for every integral $v$ the valuation
of $Av+B$ is exactly $v_3(B)$. A positive valuation forces the inverse
one and updates $(A,B)$ to $(2A/3,2B/3)$. Otherwise the ternary unit
of $B$ is 2, forcing the inverse zero and the update $(2A,2B-1)$, or
is 1, terminating the path. Each terminal row has $A\equiv0$ and
$B\equiv1$ modulo 3. The full rational coefficient paths are retained in
`assets/greedy_inverse_paths.json`; `util/recoding_inverse.py` regenerates
them and checks each strict valuation in the
[[research/g2_native_remainder/evidence/_index|evidence]]. Thus the table
applies to every integral history satisfying the guards, not merely its
finite test representatives. It has at most 17 letters and 14 ones.

Each inverse zero increases a state at least two. Therefore every visited
value is at least $(2/3)^{14}W_N$. The recoded native words have positive
deposits and multiplier $\lambda=243/128$, giving $W_N\ge\lambda^NW_0$.
For $v_0\ge1$,

$$
\frac{W_0}{z_0}=\frac{17v_0-4}{36v_0-4}\ge\frac{13}{32},
\qquad
\left(\frac23\right)^{14}\lambda^{11}\frac{13}{32}
=\frac{474148952903220223239}{295147905179352825856}>1.
$$

This proves the original-price obstruction for $N\ge11$.

**Verification record.** Author proof with a complete eight-case symbolic
certificate, without independent review or formal verification. The input
uses the plus-three canonical digits 8 and 9. Termination is a barrier for
this inverse choice; no premise about divergent integer trajectories or
an arithmetic separation of the control maps is inferred from it. Other
inverse choices can be longer and can use arbitrarily many inverse ones.
