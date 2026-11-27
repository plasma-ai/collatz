---
name: theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_proof
desc: "Every positive shortcut Collatz prefix with at most two even steps satisfies the realizer bit bound."
tags: []
sources: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:26:30Z
---

# theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_proof

***

At $n=0$ the conclusion is immediate. Put $y=x+1$ along an ordinary orbit.
An odd step multiplies $y$ by $3/2$; an even step sends it to $(y+1)/2\le y$.
A run of $r$ odd steps requires $2^r\mid y$ at its start, so $y\ge2^r$.
This divisibility is the integrality input.

Suppose there are $e$ even steps and odd runs $r_0,\ldots,r_e$.
Put $M=m+1$ and let $R$ be the total preceding odd count.
The next run starts at $y\le2^R M$, hence
$r_i\le R+\log_2 M$. Induction yields

$$
o\le(2^{e+1}-1)\log_2(m+1).
$$

For $e\le2$, $(m+1)^7\ge2^{n-e}\ge2^{n-2}$.
The exact integer comparisons
$2^{n-2}\ge(n+1)^7$ for $40\le n\le46$ extend to all $n\ge40$:
the step $n\mapsto n+7$ uses $n+8\le2(n+1)$.
Thus $m\ge n$. Positive carry gives $\theta\ge m$, and
$j\le n$ because $\lambda\le(3/2)^n<2^n$ for $n>0$.
This proves the analytic tail.

For $1\le n\le39$, enumerate all words with at most two even letters.
For a specified word, start $B=0$ and, at position $u$ starting from zero,
update $B\leftarrow3B+2^u$ on an odd letter and leave $B$ unchanged on an
even letter. Then

$$
T^n(m)=\frac{3^o m+B}{2^n},\qquad
m_0=(-B\,3^{-o}\bmod 2^n),
$$

where residue zero is lifted to $2^n$.
The checker verifies each actual parity along $m_0$, the endpoint formula,
and

$$
2^nT^n(m_0)\ge j3^o,\qquad
j=\begin{cases}\operatorname{bit\_length}(3^o)-n,&3^o>2^n,\\
0,&3^o\le2^n.
\end{cases}
$$

There are exactly 10,699 words. Every other positive realization is
$m_0+k2^n$, $k\ge0$, with the same parity word and coefficient.
Its realizer increases by $k2^n$, so the least-source checks prove the
inequality for every positive realization. The finite maximum of $j/\theta$
is $3/4$, at $n=1,m_0=1$. The proof does not use a finite source census
as a substitute for the all-source reduction.
