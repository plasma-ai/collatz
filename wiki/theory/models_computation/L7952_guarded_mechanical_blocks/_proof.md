---
name: theory/models_computation/L7952_guarded_mechanical_blocks/_proof
desc: |
  Exact height, residue, rounding and class-count calculations for
  the one-odd mechanical block family.
tags: []
sources: []
created: 2026-10-27T13:35:37Z
updated: 2026-10-27T13:35:37Z
---

# theory/models_computation/L7952_guarded_mechanical_blocks/_proof

***

An inverse bit $b$ sends $z$ to $(2z-cb)/a^b$, subject to integrality
and positivity. Begin with two bits 1. Their pure heights are $L-1$ and
$2L-2$. After $i$ subsequent blocks, the inverse length and odd count are

$$
s_i=2+\lfloor iL\rfloor,\qquad K_i=i+2,
$$

so the boundary height is $P_i=2L-2+\{iL\}$.

## The entire word stays suffix-positive

Put $t=\lfloor L\rfloor$. Every block length is $t$ or $t+1$.
Before its unique odd bit, at most $e_i-1\le t$ zeros lower the
height, so it remains at least $2L-2-t>0$. For $a=3$, this is
$2\log_2 3-3>0$; for $a\ge5$, it follows from $t\ge2$ and
$L>t$. After the odd bit the height decreases to the positive final
boundary value. Thus every nonempty prefix has positive height.

The largest height inside a block occurs just after its odd bit. If its
position is $j\in\{0,\ldots,e_i-1\}$, that height is
$P_i+e_i-1-j$. The identity
$\{iL\}+e_i=L+\{(i-1)L\}<L+1$ gives
$P_i+e_i-1-j<3L-2$. The initial two heights obey the same upper bound.
For $a=3$, $3L-2<2L$, so this is already a family within two narrow
lanes.

## Exact native rounding

If the odd bit is in position $j$, direct composition of the $e$ inverse
steps gives

$$
z'=\frac{2^e z-c2^{e-1-j}}a.
$$

Since $e\le t+1$, all $d=2^{e-1-j}$ lie strictly between 0 and
$a$, and are distinct modulo $a$. Consequently integrality can select
at most one position at a prescribed input. For $c=1$ the selected $d$
is exactly the ordinary remainder of $2^e z$ modulo $a$, and $z'$ is
its floor quotient. For $c=-1$ the selected $d$ is the positive
remainder of $-2^e z$ modulo $a$, and $z'$ is the ceiling quotient.
These conditions also ensure the interior native odd step is integral;
the other steps are doublings. For positive integer input the output is
positive. Equivalently, every positive endpoint in the native class gives
a positive native path by the parity argument below.

For $a=3,c=1$, the two operators are

$$
A(z)=(2z-1)/3\quad(z\equiv2\pmod3),\qquad
B(z)=\lfloor4z/3\rfloor\quad(z\not\equiv0\pmod3).
$$

Their order is the fixed mechanical sequence of block lengths, not a new
choice at each stage.

## Counting distinct endpoint classes

For each position word, inverse composition gives

$$
x_s=\frac{2^s y-cR_s}{a^{K_s}},\qquad
R_0=0,\quad R_s=2R_{s-1}+b_s a^{K_{s-1}}.
$$

The final congruence $2^s y\equiv cR_s\pmod{a^{q+2}}$ defines
one endpoint class. It suffices for native integrality: the forward affine
identity reduced successively modulo 2 forces each indicated parity.
Nonpositive integers are forward invariant for either sign, so a positive
endpoint has positive predecessors.

If two position words shared an endpoint class, choose a common positive
endpoint. At their first differing block the incoming integer would be
the same, but two distinct values of $d$ cannot both pass that block's
guard. Therefore their classes are distinct, and the number is exactly
$\prod_{i=1}^q e_i$.

For $c=1$, every suffix has multiplier $a^{K_s}/2^s>1$ and positive
additive correction, hence every predecessor is strictly below the
endpoint. For $c=-1$, strictness instead requires

$$
y>\max_{1\le s\le 2+\lfloor qL\rfloor}
\frac{R_s}{a^{K_s}-2^s}.
$$

Every class contains representatives exceeding this finite threshold, but
its least positive representative need not do so.

When $a=3$, all lengths are 1 or 2, and exactly
$t_q=\lfloor qL\rfloor-q$ of them equal 2. The class density is therefore

$$
\frac{2^{t_q}}{3^{q+2}}
=\frac{2^{-q-\{qL\}}}{9}.
$$

This density calculation does not locate the classes near zero.
