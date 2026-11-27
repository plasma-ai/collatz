---
name: theory/g2_divergence/L4502_fixed_tail_dyadic_prefix_bound/_proof
title: "A fixed dyadic tail map pays only finitely many initial depths \u2014 argument"
desc: "Exact argument and scope of L4502."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# A fixed dyadic tail map pays only finitely many initial depths — argument

***

Write the output length as $L$, its odd count as $B$, and
$a=3^s a_0$ with $3\nmid a_0$. Integrality of an affine function
on a whole parity cylinder forces its slope and offset to be dyadic:
differences of consecutive sources in that cylinder equal a power of two.
The slope of the pullback is

\[
\rho=\frac a{2^m}\frac{3^D}{2^{D+1}}\frac{2^L}{3^B}.
\]

Thus $B\le D+s$. Set $k=D+s-B\ge0$ and $G=L-B\ge0$. Then

\[
\rho=\frac{a_0 2^s}{2^{m+1}}(3/2)^k2^G<1.\tag{1}
\]

This bounds both $G$ and $k$ independently of $D$. If its constant
factor is at least one, there is no candidate at all.

Evaluate the affine input word at the formal argument $n=-1$. Each odd
step fixes $-1$, and the final even step gives $-1/2$. The tail reference
is therefore the fixed dyadic rational
$r=h(-1/2)=(2b-a)/2^{m+1}<-1$. Reverse an output zero by $I_0(z)=2z$
and a one by $I_1(z)=(2z-1)/3$. The final reverse value is dyadic
because both $\rho$ and $\beta$ are. Every intermediate reverse value
must also be dyadic: forward affine branches preserve dyadic rationals.

All reverse values stay below $-1$. For a run of $u$ reverse ones,

\[
I_1^u(z)=-1+(2/3)^u(z+1).
\]

At most $v_3(z+1)$ such ones preserve a dyadic value; $z+1$ is nonzero.
With a bounded number $G$ of zeros, there are finitely many choices
for each run of ones between them. Thus the entire permitted reverse
tree is finite and bounds $B$. Equation (1) now bounds $D=B+k-s$.
The value $-1$ is never reached, so no infinite reverse-one run is hidden.

For the four specified tails, the complete small trees are enumerated by
the executable evidence. Their references, zero bounds, tree sizes and
upper bounds from (1) are:

| tail numerator | reference | maximum $G$ | tree size | maximum $D$ |
| --- | --- | --- | --- | --- |
| $13x-15$ | $-43/32$ | 1 | 5 | 3 |
| $13x-11$ | $-35/32$ | 1 | 6 | 3 |
| $17x-75$ | $-167/64$ | 1 | 5 | 4 |
| $17x-55$ | $-127/64$ | 1 | 7 | 5 |

The trees include every dyadic reverse word, not a bounded-length sample;
the evidence additionally checks the remaining power-of-two cylinder
integrality on retained examples. The general finiteness proof is above.
This is a limitation of the stated pullback model. Odd congruence state,
a later transformed target, and a different tail map escape its premises.
It asserts no absence of H2 integer inputs. The symbolic reference at
$-1$ is an affine evaluation, not a purported negative input realization.
