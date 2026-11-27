---
name: theory/g1_tower/L3508_paid_specialization_deflation/_proof
title: "Literal norm control for specialization deflation: proof"
desc: Removing a common power of px minus two has an explicit binomial cost in the full source norm.
tags: []
sources: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:05:55Z
---

# Literal norm control for specialization deflation: proof

***

The degree $L$ is an ambient degree; equality with the actual degree is
unnecessary. Fix a coefficient of $z^k$ and write

$$a_i=Q_i2^ip^{L-m-i},\qquad c_i=P_i2^ip^{L-i}.$$

Extend $a_i$ by zero for $i<0$. Multiplication by $(px-2)^m$ says
that $c$ is $(2p)^m$ times the signed $m$th finite difference of
$a$. For $m\ge1$, repeated summation gives

$$
|a_i|\le(2p)^{-m}\sum_{j=0}^i
\binom{i-j+m-1}{m-1}|c_j|.
$$

Sum over $0\le i\le L-m$. The hockey-stick identity bounds the
coefficient of every $|c_j|$ by $\binom{L}{m}$. Multiplying each
component by $b^k$ and summing proves the displayed norm inequality.
The case $m=0$ is equality.

Since $p$ is odd, $px-2$ is primitive. A rational polynomial vanishing
at $2/p$ is divisible by $px-2$ over $\mathbb Q[x]$; Gauss's lemma
makes the quotient integral when the polynomial is integral. Remove
the largest common power from all components. If the resulting image
were zero, another common factor would remain, contradicting maximality.
The leading coefficient of a nonzero component divisible by $(px-2)^m$
is a nonzero integer multiple of $p^m$, proving $p^m\le H$.

Finally $(px-2)^m$ is a unit in $\mathbb Q\llbracket x\rrbracket$, so multiplication
by it preserves the least nonzero $x$-degree, including the possibility
of an identically zero series. No valuation of a zero evaluated polynomial
is used. The result concerns coefficient presentations, so it holds for
both signs of the orbit offset and for multiplier five. It removes a
factor vanishing in the parameter $x$, never a root in the integer bank.
