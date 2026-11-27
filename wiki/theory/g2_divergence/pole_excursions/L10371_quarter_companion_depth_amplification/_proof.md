---
name: theory/g2_divergence/pole_excursions/L10371_quarter_companion_depth_amplification/_proof
title: "Quarter companion depth amplification — argument"
desc: "Exact valuations separate the pole at minus one from the cycle center at minus five."
tags: []
sources: []
created: 2026-10-28T12:03:20Z
updated: 2026-10-28T12:03:20Z
---

# Quarter companion depth amplification — argument

***

Use the L10370 construction with

$$
Z=110,\qquad W_0=11001101001000,\qquad
W_r=Z^rW_0,\qquad V_r=Z^r101010101010.
$$

Its ordinary original $n$ follows $W_r$ to a power of two. Since
$W_0$ is the word of $19$, its cylinder gives

$$
T^{3r}(n)\equiv19\pmod {2^{14}}.
$$

The affine identity for one $Z$ block is
$T_Z(x)+5=(9/8)(x+5)$. Therefore

$$
v_2(T^{3r}(n)+5)=v_2(n+5)-3r=3,
\qquad v_2(n+5)=3r+3.                         \tag{1}
$$

Both companions are positive integers by the construction. For
$m_1=(n-3)/4$, equation (1) shows that $m_1$ is even and

$$
T(m_1)+1=\frac{m_1}{2}+1=\frac{n+5}{8},
\qquad v_2(T(m_1)+1)=3r.                      \tag{2}
$$

The term at offset one in its full envelope gives
$D_{m_1}(0)\ge9r-2$. No assertion about the subsequent trajectory of
$m_1$ is needed for this lower bound.

For $m_5=(n-15)/4$, the actual word is $V_r$ and the common endpoint
is the same power of two as for $n$. Every odd run of $V_r$ has
length at most two, including its transition to that endpoint; the
power-of-two tail then enters the $1,2$ cycle. The initial run has
length exactly two. Hence $D_{m_5}(0)=6$. The same argument gives
$D_n(0)=6$, while L10370 pays every division and the full price $1/4$.

For the manageable ordinary representatives retained in the evidence,
the exact full depths of $m_1$ at $r=27,28,32,64$ are respectively
$241,250,286,574$, and both other depths are six. These representatives
converge, but their convergence is not a premise of (2).

The obstruction has a specific repair on this family: the centered
relation is $n+5=4(m_5+5)$, instead of $n+1=4(m_1+1)$.
It does not select the appropriate center for a different original.
In particular, the repaired words owe their exact residual $15$ to
the chosen suffix and are not forced merely by a long $110$ prefix.

The native signed substitution preserves the algebraic gap guards with
the residual's sign reversed, but does not restore a positive completion
cap. For $5x+1$ this specific $W_r,V_r$ pair fails its full modulus-five
guard, already at the base residual, as checked for L10370. No control-map
convergence conclusion is extracted from a bounded initial envelope.
