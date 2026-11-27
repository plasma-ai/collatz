---
name: theory/g1_tower/L3511_prescribed_direction_guard/_proof
title: "A prescribed low-degree part and its integer height obstruction: proof"
desc: Finite real sums certify a positive-bank sign guard, while a bounded digit-series control forces exponential height on cheap prescribed lifts.
tags: []
sources: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:05:55Z
---

# A prescribed low-degree part and its integer height obstruction: proof

***

The constant coefficient $c$ is prescribed to be nonzero; this is an
extra condition on an integer contact-kernel vector. Ordinary homogeneous
counting does not impose it.

At $z=-Z$ the base term is $c(-Z-F_L)$, of sign $-c$ and magnitude
at least $|c|(1+F_L)$ for $1\le Z\le b$. Each correction has
absolute value at most

$$|a_{kj}|q^j\left(b^k+\sum_{i\le L-j}[f^k]_iq^i\right).$$

Summing proves the stated sign criterion. Only finite polynomial sums
have been evaluated over the reals. The image $R(z)=3^LP(q,z)$ is
integral. If an original integer bank satisfies $f(q)=-Z$ dyadically,
formal contact makes $R(-Z)$ divisible by $2^{N+1}$. With full image
content $g$ and any certified order $T$, a nonzero value is at least
$2^Tg_{\rm odd}$ in absolute value, whereas it is bounded by the full
literal norm $W_{L,b}(P)$. Thus a sign-guarded source with
$2^Tg_{\rm odd}/W_{L,b}(P)>1$ excludes the interval.

## An exact lower bound on a prescribed lift

Define integers $a_n,c_n$ as in the statement. Since
$a_n=c_n+(2/3)a_{n+1}$, finite telescoping gives

$$\sum_{n<N}c_n(2/3)^n=-7-(2/3)^Na_N.$$

The dyadic remainder tends to zero because $a_N$ is an integer. Hence
$f(2/3)=-7$ dyadically. But $0\le c_n\le1$, so the real sum is
nonnegative and at most $3$. The coefficients satisfy the critical-height
hypothesis with $E(N)=0$.

For an arbitrary source $P=\sum_{k=1}^DA_kz^k-B$ in the statement,
let $H$ be the largest absolute coefficient among the $A_k$, including
the constant $c$ when the source has the prescribed form. Then
$\sum_i|(A_k)_i|q^i\le3H$. The coefficient norm of its numerator
truncation is bounded by the product of this sum and the real sum of
$f^k$, at most $3^k$. Therefore

$$W_{L,b}(P)\le3^LH\,3\sum_{k=1}^D(b^k+3^k)
=3^LH C_{D,b}. \tag{1}$$

If $R(-7)\ne0$, it is a nonzero ordinary integer divisible by
$2^{N+1}$. For $b\ge7$, (1) proves the stated lower bound on $H$.
In particular a source satisfying the sign guard cannot have
subexponential height when $N/L$ tends to a constant larger than
$\log_2 3$. Real cone feasibility and cheap homogeneous kernel vectors
do not remove this integer lifting cost. This control is a digit series,
not a claim of an H1 positive integer orbit.

## The conditional construction still needed

For a nonnegative critical-growth series, a sufficient further input is
an integer prescribed source at cofinal $L$ with all $A$-coefficients
bounded by $2^{\varepsilon L}$, $J=\theta L+O(1)$, and

$$\varepsilon<\theta\log_2(3/2),\qquad
\liminf N/L>\log_2 3+\varepsilon.$$

Critical growth bounds every truncated real convolution sum by $2^{o(L)}$.
Thus $E_b\le2^{\varepsilon L}q^J2^{o(L)}\to0$, while $|c|\ge1$.
The sign guard follows, and the full norm is at most
$3^L2^{\varepsilon L+o(L)}$, below the contact divisor. This is an
implication conditional on a prescribed-direction height estimate, not
an existence assertion. The digit control proves that its supplier must
use additional structure. Whether the tending pd-depth condition supplies
it is open. Offset reversal changes the bank evaluation from $-Z$ to
$Z$ and removes this particular sign argument; the arithmetic ceiling
itself remains valid. The retained minus-three and plus-five cycles keep
their actual bank roots, as does $\Delta(s)=9(s-7)/4096$ at $s=7$.
