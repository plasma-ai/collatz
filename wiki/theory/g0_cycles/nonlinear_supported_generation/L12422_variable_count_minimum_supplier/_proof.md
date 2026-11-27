---
name: theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier/_proof
desc: "Literal identities, all-count closure, and the minimum selector for L12422."
tags: []
sources: []
created: 2026-10-29T11:16:16Z
updated: 2026-10-29T11:16:16Z
---

# theory/g0_cycles/nonlinear_supported_generation/L12422_variable_count_minimum_supplier/_proof

***

Write $T_a(x)=(3x+1)/2^a$; word letters act from left to right.
Let $P=1^4 2^4$, $Q=1^3 2^6$, and $R_r=P^rQ$ for $r\ge1$.
Here powers repeat letters or words. Set

$$
H_0(x)=\frac{8x-17}{9},\qquad
H_1(x)=8x-13,\qquad
H_2(x)=\frac{16x-67}{3}.
$$

## Literal closure

The following are exact affine identities $T_vH_s=H_tT_u$.
Every digit in a displayed word is one positive exponent.

| Source $u$ | Boundary maps | Target $v$ |
|---|---|---|
| $P$ | $H_0\longrightarrow H_0$ | 11121411 |
| $Q$ | $H_0\longrightarrow H_1$ | 11121121212 |
| $P$ | $H_1\longrightarrow H_2$ | 1221122 |
| $Q$ | $H_2\longrightarrow H_0$ | 11142511 |

These identities can be checked by substituting

$$
T_w(x)=\frac{3^nx+C_w}{2^A},\qquad
C_w=\sum_{i=1}^n3^{n-i}2^{a_1+\cdots+a_{i-1}},\qquad
A=\sum_{i=1}^n a_i.
$$

Starting at $H_0$, the first row reads $P$ any positive number $r$
of times, and the second row reads $Q$ to reach $H_1$.
The third and fourth rows then read $R_1=PQ$ and return to $H_0$.
Consequently any concatenation

$$
R_{r_1}R_1\,R_{r_2}R_1\,\cdots\,R_{r_s}R_1,\qquad r_j\ge1,
$$

closes in the same affine state and at the same source phase.
The source parse may use a positive repetition of its primitive period.
This construction proves closure for all counts; the finite samples in
the evidence are checks of the formulas, not the all-count argument.

## Locating a minimum at an $H_0$ boundary

Direct evaluation gives

$$
T_P(x)=\frac{6561x+8065}{4096}>x\quad(x>0).
$$

The map $T_{R_1}$ has slope and fixed point

$$
\sigma=\frac{129140163}{134217728}<1,\qquad
q=\frac{325806947}{5077565}>33.
$$

For $r>1$ and $x>0$,

$$
T_{R_r}(x)>T_{R_1}(x),
$$

because $T_P(x)>x$ and $T_Q$ is increasing. Every $T_{R_r}$ is increasing.

In a nontrivial ordinary positive source all phases exceed 1.
Along a 1-run the states strictly increase, and along a 2-run they strictly
decrease. The minimum within $P$ is therefore at one of its endpoints;
since $T_P(x)>x$, it is at the initial endpoint. Within $Q$ the minimum
is also at an endpoint. Its initial endpoint follows one or more
increasing $P$ blocks. Thus the global source minimum $m$ occurs at an
$R_r$ boundary.

Suppose $m<q$. The macro preceding a minimum boundary has an input
$x\ge m$. Its output is at least
$T_{R_1}(x)\ge T_{R_1}(m)>m$, a contradiction. If $m=q$, equality
forces that preceding macro to be $R_1$ and its input to equal $m$.
Propagating around the finite cyclic parse forces every macro to be
$R_1$ and every macro boundary to equal $q$. There is then an $H_0$
boundary attaining the minimum. In particular this equality case cannot
itself give an ordinary source, since $q$ is nonintegral.

If some $r_j>1$, it follows that $m>q$. A boundary labeled $H_1$
is followed by the forced macro $R_1$. If such a boundary attained $m$,
its next boundary would be $T_{R_1}(m)<m$, again a contradiction.
The minimum must instead be attained at an $H_0$ boundary.
All cases therefore provide a target boundary

$$
0<H_0(m)=\frac{8m-17}{9}<m,
$$

where positivity follows from $m\ge q>33$.

## Ordinary integrality and the consumer

The [[theory/g0_cycles/nonlinear_supported_generation/L9130_free_minimum_run_supplier/_proof|free closed-transfer argument]]
applies to the literal state path above. For completeness, a nontrivial
ordinary source has

$$
3^n<2^A=\prod_i(3+1/x_i)\le(10/3)^n<4^n.
$$

Multiplying nonzero affine slopes around the closed state path gives
$3^{n'-n}=2^{A'-A}$, with source clocks taken over the chosen repeated
parse. Unique factorization gives $n'=n$ and $A'=A$.

Every target phase is in $\mathbb Z[1/6]$, since the starting state is
an affine map over that ring evaluated at an actual integer source phase,
and each target letter preserves the ring. Closed literal evaluation at
each rotated target phase gives $C_{\mathrm{rot}}/(2^{A'}-3^{n'})$.
The numerator and denominator are positive and odd; the denominator is
coprime to 6. The two denominator restrictions force every target phase
to be a positive odd integer. The displayed exponents are consequently
exact. Its clock ratio is below 2, so it is not the unit cycle.

This gives a nontrivial ordinary cycle below the source minimum.
If the source had globally least minimum among all nontrivial ordinary
cycles, that would contradict its choice. No claim that the target stays
in the parsed language is needed or made.

## Scope and controls

The positive native word $R_2R_1^{13}$ has clocks $(246,390)$ and
normalized minimum greater than $q$; the evidence constructs its strict
literal target dip. Thus the grammar includes variable counts and positive
rational examples above the elementary small-minimum exclusion.
This is not an example of an ordinary nontrivial source.

The proof uses a positive ordinary integer source at the integrality step
and the well-ordering consumer. Native-offset and rational controls cannot
replace it. Scaling $H_0$ to offset $-1$ gives $(8x+17)/9$, which does
not dip at the positive $3x-1$ minima 5 or 17. Negative $3x+1$ cycles
lack the positive least-minimum argument. The multiplier-five controls
do not satisfy these multiplier-three identities. The unit cycle has
clock ratio 2 and is outside the source language; $H_0(1)=-1$ is not
a positive target. No fixed-support or primitive-rank conclusion follows
from free closure.
